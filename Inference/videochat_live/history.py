"""History policies for the public streaming inference adapter.

The dynamic profiles use one-second observation turns.  Ordinary turns have a
high watermark and are compacted to a lower watermark when the high watermark
is reached.  Explicit question turns are pinned in their original order and
do not consume the ordinary-turn budget.

The public Hugging Face adapter rebuilds the retained prompt on every call.
The internal vLLM deployment can add cross-request prefix KV reuse behind the
same policy interface.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class HistoryProfile:
    """A user-facing inference history profile."""

    name: str
    high_seconds: int | None
    low_seconds: int | None
    legacy_max_frames: int | None = None

    @property
    def dynamic(self) -> bool:
        return self.high_seconds is not None and self.low_seconds is not None


PROFILES: dict[str, HistoryProfile] = {
    "high": HistoryProfile("high", 128, 64),
    "balanced": HistoryProfile("balanced", 32, 16),
    "lite": HistoryProfile("lite", 8, 4),
    # Preserve the original public HF behavior for users who want it.
    "basic": HistoryProfile("basic", None, None, legacy_max_frames=128),
}


def resolve_profile(name: str) -> HistoryProfile:
    key = (name or "high").strip().lower()
    try:
        return PROFILES[key]
    except KeyError as exc:
        choices = ", ".join(PROFILES)
        raise ValueError(f"unknown inference profile {name!r}. Choose one of: {choices}") from exc


class HistoryManager:
    """Retain complete conversation turns according to a profile."""

    def __init__(self, profile: HistoryProfile, fps: float) -> None:
        if fps <= 0:
            raise ValueError("fps must be positive")
        self.profile = profile
        self.fps = float(fps)
        self.turns: list[dict[str, Any]] = []
        self._ordinary_rounds = 0
        self._total_frames = 0
        self._epoch = 0

    @property
    def epoch(self) -> int:
        return self._epoch

    @property
    def ordinary_rounds(self) -> int:
        return self._ordinary_rounds

    @property
    def total_frames(self) -> int:
        return self._total_frames

    @property
    def retained_seconds(self) -> float:
        return self._total_frames / self.fps

    @property
    def pinned_rounds(self) -> int:
        return sum(bool(turn.get("pinned")) for turn in self.turns)

    def reset(self) -> None:
        self.turns.clear()
        self._ordinary_rounds = 0
        self._total_frames = 0
        self._epoch = 0

    def append(self, turn: dict[str, Any], *, pinned: bool) -> dict[str, Any]:
        """Append a turn and return a retention event for trace metadata."""

        frame_count = int(turn.get("frames", 0))
        if frame_count < 0:
            raise ValueError("turn frame count must be non-negative")
        turn["pinned"] = bool(pinned)
        turn["frames"] = frame_count

        cut = False
        evicted: list[int] = []
        if self.profile.dynamic:
            assert self.profile.high_seconds is not None
            assert self.profile.low_seconds is not None
            # A compaction happens at the next decision after the ordinary
            # history reaches its high watermark.  The new turn is included
            # before the oldest ordinary turns are removed.
            cut = self._ordinary_rounds >= self.profile.high_seconds

        self.turns.append(turn)
        self._total_frames += frame_count
        if not pinned:
            self._ordinary_rounds += 1

        if self.profile.dynamic:
            assert self.profile.low_seconds is not None
            target = self.profile.low_seconds if cut else self.profile.high_seconds
            assert target is not None
            while self._ordinary_rounds > target:
                for index, candidate in enumerate(self.turns):
                    if not candidate.get("pinned"):
                        removed = self.turns.pop(index)
                        self._ordinary_rounds -= 1
                        self._total_frames -= int(removed.get("frames", 0))
                        evicted.append(int(removed.get("index", -1)))
                        break
                else:
                    # All retained turns are pinned.  They are intentionally
                    # kept even if they make the context larger than the
                    # ordinary-turn budget.
                    break
        else:
            assert self.profile.legacy_max_frames is not None
            while self._total_frames > self.profile.legacy_max_frames and self.turns:
                removed = self.turns.pop(0)
                self._total_frames -= int(removed.get("frames", 0))
                if not removed.get("pinned"):
                    self._ordinary_rounds -= 1
                evicted.append(int(removed.get("index", -1)))

        if cut:
            self._epoch += 1
        return {
            "profile": self.profile.name,
            "cut": cut,
            "epoch": self._epoch,
            "evicted_indices": evicted,
            "ordinary_rounds": self._ordinary_rounds,
            "pinned_rounds": self.pinned_rounds,
            "retained_rounds": len(self.turns),
            "retained_frames": self._total_frames,
            "retained_seconds": self.retained_seconds,
        }

