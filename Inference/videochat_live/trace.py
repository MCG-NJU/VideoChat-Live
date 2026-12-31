from __future__ import annotations
from dataclasses import asdict, dataclass, field
from pathlib import Path
import json
from typing import Any

@dataclass
class Step:
    index: int
    start_time: float
    end_time: float
    frame_ids: list[str] = field(default_factory=list)
    question: str | None = None
    raw_output: str = ""
    action: str = "silence"
    response: str = ""
    latency_seconds: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)

@dataclass
class Trace:
    schema_version: int = 1
    model_id: str = "unknown"
    benchmark: str = "unknown"
    fps: float = 4.0
    memory_seconds: float = 128.0
    steps: list[Step] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def write_jsonl(self, path: str | Path) -> None:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as handle:
            handle.write(json.dumps({"type": "trace", **{k: v for k, v in asdict(self).items() if k != "steps"}}, ensure_ascii=False) + "\n")
            for step in self.steps:
                handle.write(json.dumps({"type": "step", **asdict(step)}, ensure_ascii=False) + "\n")

def load_jsonl(path: str | Path) -> Trace:
    header: dict[str, Any] | None = None
    steps: list[Step] = []
    with Path(path).open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            if row.get("type") == "trace":
                header = row
            elif row.get("type") == "step":
                row.pop("type", None)
                steps.append(Step(**row))
    if header is None:
        raise ValueError(f"Missing trace header in {path}")
    header.pop("type", None)
    header["steps"] = steps
    return Trace(**header)
