"""Hugging Face adapter for the released VideoChat-Live checkpoints.

The adapter uses standard Transformers and the checkpoint's own processor and chat
template. It keeps model-specific details inside Inference and writes a stable
JSONL trace.
"""
from __future__ import annotations

import re
from collections import deque
from typing import Any

from .backend import Decision, Observation
from .history import HistoryManager, HistoryProfile, resolve_profile
from .eos import collect_stop_token_ids

SYSTEM_PROMPT = """You are a helpful assistant specializing in real-time streaming video analysis.
You will observe the video incrementally while responding to the user's current monitoring request or question. A user may give a new monitoring request or refine the current request at any point in the stream. At each update, respond based only on the visual evidence available so far.

1. Use </Silence> when the available information is not yet sufficient to provide a new answer or alert, including while a relevant event is still developing or when nothing new should be reported.

2. Use </Response> as soon as the requested event occurs, the requested state changes, or the available visual information is sufficient to answer the user's latest request or provide a new, complete answer. Follow it with only the grounded answer or alert.

Treat each user instruction as applying from the moment it is issued. Do not use unseen future content, and do not repeat an unchanged answer unless the instruction explicitly asks for repeated updates.

Do not speculate beyond the available visual information. Do not invent events, states, counts, or options. Whenever you deliver an answer or alert, begin with </Response>."""

_STATE_RE = re.compile(r"^\s*</(Response|Standby|Silence|Observe|Summary)>\s*[:\s]*(.*)", re.S)


class HuggingFaceBackend:
    "model_id = 'VideoChat-Live'"

    def __init__(
        self,
        model_path: str | None,
        *,
        inference_profile: str = "high",
        fps: float = 4.0,
        max_new_tokens: int = 12,
    ) -> None:
        if not model_path:
            raise ValueError("model_path is required")
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor

        self.model_path = model_path
        self.fps = float(fps)
        self.history_profile: HistoryProfile = resolve_profile(inference_profile)
        self.history = HistoryManager(self.history_profile, self.fps)
        self.max_new_tokens = max_new_tokens
        self.processor = AutoProcessor.from_pretrained(model_path, local_files_only=True)
        self.model = AutoModelForImageTextToText.from_pretrained(
            model_path,
            dtype=torch.bfloat16,
            device_map="auto",
            low_cpu_mem_usage=True,
            local_files_only=True,
        )
        self.model.eval()
        self.model_id = model_path.split("/")[-1] or "VideoChat-Live"
        self._question = ""
        self._turn_index = 0

    def begin(self, question: str) -> None:
        if not question.strip():
            raise ValueError("question must not be empty")
        self._question = question.strip()
        self.history.reset()
        self._turn_index = 0

    def _content(self, observation: Observation) -> list[dict[str, Any]]:
        frames = observation.image if isinstance(observation.image, list) else [observation.image]
        content: list[dict[str, Any]] = [{"type": "text", "text": f"<{observation.start_time:g}s-{observation.end_time:g}s>"}]
        for frame in frames:
            if frame is not None:
                content.append({"type": "image", "image": frame})
        return content

    def _messages(self, observation: Observation) -> list[dict[str, Any]]:
        messages: list[dict[str, Any]] = [{"role": "system", "content": SYSTEM_PROMPT}]
        for turn in self.history.turns:
            messages.append({"role": "user", "content": turn["content"]})
            if turn.get("answer") is not None:
                messages.append({"role": "assistant", "content": turn["answer"]})
        content = self._content(observation)
        if not self.history.turns:
            content.insert(0, {"type": "text", "text": self._question})
        messages.append({"role": "user", "content": content})
        return messages

    def step(self, observation: Observation, question: str | None = None) -> Decision:
        import torch
        if question and question.strip() and not self.history.turns:
            self._question = question.strip()
        frames = observation.image if isinstance(observation.image, list) else [observation.image]
        current_content = self._content(observation)
        current_frames = len([frame for frame in frames if frame is not None])

        first_turn = not self.history.turns
        # A question supplied for this tick is an explicit query turn.  The
        # initial question is also pinned when callers provide it through
        # begin() and call step(question=None).
        pinned = bool(question and question.strip()) or (first_turn and bool(self._question))
        if first_turn:
            current_content.insert(0, {"type": "text", "text": self._question})
        elif question and question.strip():
            current_content.insert(0, {"type": "text", "text": question.strip()})
        current_turn = {
            "index": self._turn_index,
            "content": current_content,
            "answer": None,
            "frames": current_frames,
        }
        self._turn_index += 1
        retention = self.history.append(current_turn, pinned=pinned)

        messages: list[dict[str, Any]] = [{"role": "system", "content": SYSTEM_PROMPT}]
        for turn in self.history.turns:
            messages.append({"role": "user", "content": turn["content"]})
            if turn.get("answer") is not None:
                messages.append({"role": "assistant", "content": turn["answer"]})
        inputs = self.processor.apply_chat_template(
            messages,
            add_generation_prompt=True,
            tokenize=True,
            return_dict=True,
            return_tensors="pt",
        )
        device = next(self.model.parameters()).device
        inputs = {key: value.to(device) if hasattr(value, "to") else value for key, value in inputs.items()}
        stop_ids = collect_stop_token_ids(self.model, self.processor.tokenizer)
        generation = {
            "max_new_tokens": self.max_new_tokens,
            "do_sample": False,
            "use_cache": True,
            "pad_token_id": self.processor.tokenizer.pad_token_id,
        }
        if stop_ids:
            generation["eos_token_id"] = stop_ids
        with torch.inference_mode():
            output = self.model.generate(**inputs, **generation)
        prompt_len = inputs["input_ids"].shape[1]
        raw = self.processor.batch_decode(output[:, prompt_len:], skip_special_tokens=False)[0].strip()
        for suffix in ("<|im_end|>", "<|endoftext|>"):
            while raw.endswith(suffix):
                raw = raw[:-len(suffix)].rstrip()
        match = _STATE_RE.match(raw)
        if match:
            state, body = match.group(1).lower(), match.group(2).strip()
            action = {"response": "response", "standby": "standby", "silence": "silence"}.get(state, state)
        else:
            state, body, action = "invalid", raw, "invalid"
        current_turn["answer"] = raw
        return Decision(
            action=action,
            response=body if action == "response" else "",
            raw_output=raw,
            metadata={
                "state": state,
                "inference_profile": self.history_profile.name,
                "history_policy": (
                    f"{self.history_profile.high_seconds}->{self.history_profile.low_seconds}s"
                    if self.history_profile.dynamic
                    else "legacy_rolling_frames"
                ),
                "history_cut": retention["cut"],
                "history_epoch": retention["epoch"],
                "history_evicted_indices": retention["evicted_indices"],
                "ordinary_rounds": retention["ordinary_rounds"],
                "pinned_rounds": retention["pinned_rounds"],
                "retained_rounds": retention["retained_rounds"],
                "retained_frames": retention["retained_frames"],
                "retained_seconds": retention["retained_seconds"],
                "cache_scope": "single_generate_call",
            },
        )

    def close(self) -> None:
        self.history.reset()
        self._turn_index = 0


def make_backend(
    model_path: str | None,
    *,
    inference_profile: str = "high",
    fps: float = 4.0,
    max_new_tokens: int = 12,
) -> HuggingFaceBackend:
    return HuggingFaceBackend(
        model_path,
        inference_profile=inference_profile,
        fps=fps,
        max_new_tokens=max_new_tokens,
    )
