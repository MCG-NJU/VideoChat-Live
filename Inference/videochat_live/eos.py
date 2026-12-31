"""Conservative EOS discovery for heterogeneous Hugging Face checkpoints."""
from __future__ import annotations
from typing import Any


def _add(value: Any, out: set[int]) -> None:
    if isinstance(value, int) and value >= 0:
        out.add(value)
    elif isinstance(value, (list, tuple, set)):
        for item in value:
            _add(item, out)


def _encode_one(tokenizer: Any, text: str) -> int | None:
    try:
        ids = tokenizer.encode(text, add_special_tokens=False)
    except Exception:
        return None
    if len(ids) == 1 and isinstance(ids[0], int):
        return int(ids[0])
    return None


def collect_stop_token_ids(model: Any, tokenizer: Any) -> list[int]:
    """Return safe assistant-generation stop IDs.

    Checkpoint metadata wins for ordinary models. We also inspect tokenizer EOS
    metadata because several multimodal checkpoints ship a generation_config EOS
    that differs from the assistant-turn `<|im_end|>` token. A marker is added
    only when it is the tokenizer's declared EOS or appears as an assistant
    turn terminator in the chat template. This avoids globally treating arbitrary
    text tokens as stop conditions.
    """
    stop: set[int] = set()
    for source in (
        getattr(model, "generation_config", None),
        getattr(model, "config", None),
        getattr(tokenizer, "generation_config", None),
    ):
        _add(getattr(source, "eos_token_id", None), stop)
    _add(getattr(tokenizer, "eos_token_id", None), stop)

    declared_eos = getattr(tokenizer, "eos_token", None)
    chat_template = str(getattr(tokenizer, "chat_template", "") or "")
    for marker in ("<|im_end|>", "<|endoftext|>"):
        token_id = _encode_one(tokenizer, marker)
        if token_id is None:
            continue
        if marker == declared_eos or (marker in chat_template and "assistant" in chat_template):
            stop.add(token_id)
    return sorted(stop)
