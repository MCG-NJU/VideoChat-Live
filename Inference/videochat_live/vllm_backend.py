"""Portable vLLM backend for the public streaming interface.

This backend keeps the public history policy and uses vLLM prefix caching across
successive full-prompt requests.
"""
from __future__ import annotations

import hashlib
import os
import re
from typing import Any

from .backend import Decision, Observation
from .history import HistoryManager, HistoryProfile, resolve_profile
from .hf_backend import SYSTEM_PROMPT

_STATE_RE = re.compile(r"^\s*</(Response|Standby|Silence|Observe|Summary)>\s*[:\s]*(.*)", re.S)


def _image_uid(image: Any) -> str:
    """Create a stable multimodal cache identity for a PIL-like image."""
    h = hashlib.sha256()
    if hasattr(image, "convert"):
        image = image.convert("RGB")
    if hasattr(image, "size"):
        h.update(repr(image.size).encode())
    if hasattr(image, "tobytes"):
        h.update(image.tobytes())
    else:
        h.update(repr(image).encode())
    return h.hexdigest()


class VLLMBackend:
    """One-stream vLLM backend with prefix caching and dynamic history."""

    def __init__(
        self,
        model_path: str | None,
        *,
        inference_profile: str = "high",
        fps: float = 4.0,
        max_new_tokens: int = 12,
        temperature: float = 0.0,
        top_p: float = 1.0,
        tensor_parallel_size: int = 1,
    ) -> None:
        if not model_path:
            raise ValueError("model_path is required")
        # vLLM launches an engine process. CUDA must be initialized from a
        # spawned child when callers import this backend from a normal Python
        # process.
        os.environ.setdefault("VLLM_WORKER_MULTIPROC_METHOD", "spawn")
        try:
            from transformers import AutoProcessor
            from vllm import LLM, SamplingParams
        except ImportError as exc:  # pragma: no cover - optional dependency
            raise RuntimeError(
                "The vLLM backend needs the optional vllm and transformers packages. "
                "Install Inference/vllm-requirements.txt."
            ) from exc

        self.model_path = model_path
        self.fps = float(fps)
        self.history_profile: HistoryProfile = resolve_profile(inference_profile)
        self.history = HistoryManager(self.history_profile, self.fps)
        self.max_new_tokens = int(max_new_tokens)
        self.temperature = float(temperature)
        self.top_p = float(top_p)
        self.processor = AutoProcessor.from_pretrained(model_path, local_files_only=True)
        tokenizer = self.processor.tokenizer
        stop_ids = []
        for token in ("<|im_end|>", "<|endoftext|>"):
            value = tokenizer.convert_tokens_to_ids(token)
            if isinstance(value, int) and value >= 0 and value not in stop_ids:
                stop_ids.append(value)
        self.stop_ids = stop_ids
        self._SamplingParams = SamplingParams
        self.llm = LLM(
            model=model_path,
            dtype="bfloat16",
            trust_remote_code=True,
            tensor_parallel_size=int(tensor_parallel_size),
            max_model_len=65536,
            max_num_seqs=1,
            max_num_batched_tokens=4096,
            gpu_memory_utilization=0.9,
            enable_prefix_caching=True,
            enforce_eager=False,
            mm_processor_cache_gb=0,
            limit_mm_per_prompt={"image": 2048},
        )
        self.model_id = model_path.rstrip("/").split("/")[-1] or "VideoChat-Live"
        self._question = ""
        self._turn_index = 0

    def begin(self, question: str) -> None:
        if not question.strip():
            raise ValueError("question must not be empty")
        self._question = question.strip()
        self.history.reset()
        self._turn_index = 0

    @staticmethod
    def _content(observation: Observation) -> list[dict[str, Any]]:
        frames = observation.image if isinstance(observation.image, list) else [observation.image]
        content: list[dict[str, Any]] = [
            {"type": "text", "text": f"<{observation.start_time:g}s-{observation.end_time:g}s>"}
        ]
        for frame in frames:
            if frame is not None:
                content.append({"type": "image", "image": frame})
        return content

    def _messages(self) -> list[dict[str, Any]]:
        messages: list[dict[str, Any]] = [{"role": "system", "content": SYSTEM_PROMPT}]
        for turn in self.history.turns:
            messages.append({"role": "user", "content": turn["content"]})
            if turn.get("answer") is not None:
                messages.append({"role": "assistant", "content": turn["answer"]})
        return messages

    def _render_request(self) -> dict[str, Any]:
        messages = self._messages()
        prompt = self.processor.apply_chat_template(
            messages,
            add_generation_prompt=True,
            tokenize=False,
            enable_thinking=False,
        )
        images: list[Any] = []
        image_ids: list[str] = []
        for turn in self.history.turns:
            for part_index, part in enumerate(turn["content"]):
                if isinstance(part, dict) and part.get("type") == "image":
                    image = part.get("image")
                    if image is not None:
                        images.append(image)
                        # UUIDs must be unique per multimodal item even when
                        # two sampled frames happen to be pixel-identical.
                        image_ids.append(f"{turn['index']}:{part_index}:{_image_uid(image)}")
        request: dict[str, Any] = {
            "prompt": prompt,
            "multi_modal_data": {"image": images},
            "multi_modal_uuids": {"image": image_ids},
            "cache_salt": f"{self.model_id}:history:{self.history.epoch}",
        }
        return request

    def step(self, observation: Observation, question: str | None = None) -> Decision:
        if question and question.strip() and not self.history.turns:
            self._question = question.strip()
        frames = observation.image if isinstance(observation.image, list) else [observation.image]
        current_content = self._content(observation)
        first_turn = not self.history.turns
        pinned = bool(question and question.strip()) or (first_turn and bool(self._question))
        if first_turn:
            current_content.insert(0, {"type": "text", "text": self._question})
        elif question and question.strip():
            current_content.insert(0, {"type": "text", "text": question.strip()})
        current_turn = {
            "index": self._turn_index,
            "content": current_content,
            "answer": None,
            "frames": len([frame for frame in frames if frame is not None]),
        }
        self._turn_index += 1
        retention = self.history.append(current_turn, pinned=pinned)
        sampling = self._SamplingParams(
            temperature=self.temperature,
            top_p=self.top_p,
            max_tokens=self.max_new_tokens,
            stop_token_ids=self.stop_ids,
            skip_special_tokens=False,
        )
        output = self.llm.generate([self._render_request()], sampling, use_tqdm=False)[0]
        raw = output.outputs[0].text.strip()
        for suffix in ("<|im_end|>", "<|endoftext|>"):
            while raw.endswith(suffix):
                raw = raw[: -len(suffix)].rstrip()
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
                "backend": "vllm",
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
                "cache_scope": "vllm_prefix_cache",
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
) -> VLLMBackend:
    return VLLMBackend(
        model_path,
        inference_profile=inference_profile,
        fps=fps,
        max_new_tokens=max_new_tokens,
    )
