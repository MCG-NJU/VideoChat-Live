# Inference runtime

This directory contains the VideoChat-Live streaming runtime, model adapters, history policies, and trace writer.

## Install

Install a CUDA-matched PyTorch wheel first, then install the scoped dependencies.

```bash
pip install -r Inference/requirements.txt
pip install -r Inference/vllm-requirements.txt  # recommended for high
```

The released Qwen3.5 checkpoints require a Transformers version that recognizes `qwen3_5` and `qwen3_5_moe`.

## Run a checkpoint

The adapter uses the checkpoint's processor, tokenizer, chat template, and special tokens. It keeps complete conversation turns, supports dynamic visual history, and writes a replayable JSONL trace.

### Generation length

For the released checkpoints, we recommend setting `--max-new-tokens` to **12 or higher** for better response quality.

### Hugging Face adapter

```bash
python -m Inference.videochat_live.cli \
  --model-path /path/to/VideoChat-Live-Pro \
  --backend-module Inference.videochat_live.hf_backend \
  --video demo.mp4 \
  --question "Tell me when the person picks up the cup." \
  --output runs/example/trace.jsonl \
  --fps 4 \
  --inference-profile high \
  --max-new-tokens 12
```

### vLLM adapter

The recommended high-context path uses vLLM. Install the optional dependencies and select the vLLM backend.

```bash
pip install -r Inference/vllm-requirements.txt
python -m Inference.videochat_live.cli \
  --model-path /path/to/VideoChat-Live-Pro \
  --backend-module Inference.videochat_live.vllm_backend \
  --video demo.mp4 \
  --question "Tell me when the person picks up the cup." \
  --output runs/vllm/trace.jsonl \
  --fps 4 \
  --inference-profile high \
  --max-new-tokens 12
```

### Dry run

Use this path to validate command wiring and the trace schema without loading a checkpoint or decoding a video.

```bash
python -m Inference.videochat_live.cli \
  --dry-run \
  --output runs/smoke/trace.jsonl \
  --max-steps 2
```

## History profiles

| Profile | Ordinary history | Use case |
| --- | --- | --- |
| `high` | 128→64 seconds | Default high-context setting |
| `balanced` | 32→16 seconds | Lower memory and latency |
| `lite` | 8→4 seconds | Minimal context and low compute |
| `basic` | Legacy rolling 128 frames | Backward-compatible Hugging Face behavior |

```bash
python -m Inference.videochat_live.cli --inference-profile high ...
python -m Inference.videochat_live.cli --inference-profile balanced ...
python -m Inference.videochat_live.cli --inference-profile lite ...
python -m Inference.videochat_live.cli --inference-profile basic ...
```

Dynamic profiles use one-second observation turns. Ordinary turns are compacted from the high watermark to the low watermark. Explicit question turns remain pinned and do not consume the ordinary-turn budget. Trace metadata records the selected profile, cut events, retained rounds, and retained seconds.

## Backend interface

A backend module exposes `make_backend(model_path=...)` and returns an object implementing `begin(question)`, `step(observation, question=None)`, and `close()`.

`step` returns a `Decision` with `action`, `response`, `raw_output`, and optional metadata. The CLI selects a backend with `--backend-module`. The Hugging Face and vLLM adapters implement the same interface.

## Trace format

The first JSONL record has `type: "trace"`. Each following record has `type: "step"` and includes the interval, frame ID, raw output, parsed action, response, latency, and adapter metadata.

## State protocol

The adapter recognizes `</Silence>`, `</Standby>`, and `</Response>`. A response body is retained in the trace and returned separately as `response`.
