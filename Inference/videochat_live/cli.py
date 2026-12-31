from __future__ import annotations
import argparse
import time
from pathlib import Path
from .backend import DryRunBackend, Observation
from .trace import Step, Trace
from .history import resolve_profile

def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Run VideoChat-Live streaming inference")
    p.add_argument("--model-path")
    p.add_argument("--video")
    p.add_argument("--question", default="")
    p.add_argument("--output", required=True)
    p.add_argument("--fps", type=float, default=4.0)
    p.add_argument("--memory-seconds", type=float, default=128.0)
    p.add_argument(
        "--inference-profile",
        choices=("high", "balanced", "lite", "basic"),
        default="high",
        help="history policy: high=128->64s, balanced=32->16s, lite=8->4s, basic=legacy rolling frames",
    )
    p.add_argument("--benchmark", default="unknown")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument(
        "--backend-module",
        default="Inference.videochat_live.vllm_backend",
        help="Python module exposing make_backend(model_path=...). Defaults to the vLLM backend.",
    )
    p.add_argument("--max-steps", type=int, default=4)
    p.add_argument("--max-new-tokens", type=int, default=12)
    return p.parse_args()

def main() -> int:
    a = parse_args()
    if not a.dry_run and not a.model_path:
        raise SystemExit("--model-path is required unless --dry-run is used")
    if a.dry_run:
        backend = DryRunBackend(model_id="dry-run")
    else:
        from .backend import load_backend
        backend = load_backend(
            a.model_path,
            a.backend_module or "Inference.videochat_live.hf_backend",
            dry_run=False,
            inference_profile=a.inference_profile,
            fps=a.fps,
            max_new_tokens=a.max_new_tokens,
        )
    if not a.dry_run and not a.video:
        raise SystemExit('--video is required for non-dry-run inference')
    backend.begin(a.question)
    profile = resolve_profile(a.inference_profile)
    trace_memory = (
        profile.high_seconds
        if profile.dynamic
        else (profile.legacy_max_frames / a.fps if profile.legacy_max_frames is not None else a.memory_seconds)
    )
    trace = Trace(
        model_id=backend.model_id,
        benchmark=a.benchmark,
        fps=a.fps,
        memory_seconds=float(trace_memory),
        metadata={
            "max_new_tokens": a.max_new_tokens,
            "inference_profile": profile.name,
            "history_policy": (
                f"{profile.high_seconds}->{profile.low_seconds}s"
                if profile.dynamic
                else "legacy_rolling_frames"
            ),
            "reference_protocol": "videochat_live_4fps_dynamic_history_v2",
        },
    )
    frames = []
    if not a.dry_run:
        import cv2
        from PIL import Image
        cap = cv2.VideoCapture(str(Path(a.video)))
        if not cap.isOpened():
            raise SystemExit(f'Cannot open video: {a.video}')
        source_fps = float(cap.get(cv2.CAP_PROP_FPS) or 0)
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        if source_fps <= 0 or frame_count <= 0:
            raise SystemExit('Video must report a positive FPS and frame count')
        duration = frame_count / source_fps
        for i in range(max(0, a.max_steps)):
            start = float(i)
            if start >= duration:
                break
            bucket = []
            for j in range(max(1, int(a.fps))):
                t = start + j / a.fps
                if t >= duration:
                    break
                cap.set(cv2.CAP_PROP_POS_FRAMES, min(int(t * source_fps), frame_count - 1))
                ok, frame = cap.read()
                if ok:
                    bucket.append(Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)))
            frames.append(bucket)
        cap.release()
    for i in range(max(0, a.max_steps)):
        now = float(i)
        if not a.dry_run and i >= len(frames):
            break
        t0 = time.perf_counter()
        # The CLI question is the initial query.  Later ticks can provide a
        # different question through a benchmark-specific caller of the
        # backend API, which will be retained as a pinned query turn.
        tick_question = a.question if i == 0 else None
        decision = backend.step(
            Observation(
                image=None if a.dry_run else frames[i],
                start_time=now,
                end_time=now + 1,
                frame_id=f"frame-{i:06d}",
            ),
            tick_question,
        )
        trace.steps.append(Step(index=i, start_time=now, end_time=now + 1, frame_ids=[f"frame-{i:06d}"], question=a.question or None, raw_output=decision.raw_output, action=decision.action, response=decision.response, latency_seconds=time.perf_counter() - t0, metadata=decision.metadata or {}))
    backend.close()
    trace.write_jsonl(a.output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
