from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Protocol

@dataclass
class Observation:
    image: Any
    start_time: float
    end_time: float
    frame_id: str

@dataclass
class Decision:
    action: str
    response: str = ""
    raw_output: str = ""
    metadata: dict[str, Any] | None = None

class StreamingBackend(Protocol):
    def begin(self, question: str) -> None: ...
    def step(self, observation: Observation, question: str | None = None) -> Decision: ...
    def close(self) -> None: ...

class DryRunBackend:
    def __init__(self, model_id: str = "dry-run") -> None:
        self.model_id = model_id
        self._opened = False
    def begin(self, question: str) -> None:
        self._opened = True
    def step(self, observation: Observation, question: str | None = None) -> Decision:
        if not self._opened:
            raise RuntimeError("begin() must be called before step()")
        return Decision(action="silence", raw_output="<|silent|>", metadata={"dry_run": True})
    def close(self) -> None:
        self._opened = False


def load_backend(
    model_path: str | None,
    module_name: str | None = None,
    dry_run: bool = False,
    *,
    inference_profile: str = "high",
    fps: float = 4.0,
    max_new_tokens: int = 12,
) -> StreamingBackend:
    """Load a public model adapter without embedding a machine-specific path.

    A published adapter module must expose ``make_backend(model_path=...)``.
    """
    if dry_run:
        return DryRunBackend()
    if not module_name:
        module_name = "Inference.videochat_live.vllm_backend"
    import importlib
    module = importlib.import_module(module_name)
    factory = getattr(module, "make_backend", None)
    if factory is None:
        raise RuntimeError(f"Backend module {module_name!r} must expose make_backend(model_path=...)")
    return factory(
        model_path=model_path,
        inference_profile=inference_profile,
        fps=fps,
        max_new_tokens=max_new_tokens,
    )
