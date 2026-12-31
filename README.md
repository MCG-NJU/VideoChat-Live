<h1 align="center">
  <img src="assets/logo.png" width="140" alt="VideoChat-Live logo"><br>
  VideoChat-Live
</h1>
<h3 align="center">Proactive Intelligence in Full-Duplex Streaming Video Interaction</h3>

<p align="center">
  Yuandong&nbsp;Yang<sup>1,*</sup>, Xiangyu&nbsp;Zeng<sup>1,*</sup>, Yuhan&nbsp;Zhu<sup>1,*</sup>, Xinlei&nbsp;Yu<sup>2,*</sup>, Enzhi&nbsp;Zhou<sup>3,*</sup>, Zhiqiu&nbsp;Zhang<sup>4</sup>, Jun&nbsp;Zhang<sup>5</sup><br>
  Wuxuan&nbsp;Shi<sup>3</sup>, Junan&nbsp;Lin<sup>3</sup>, Yin&nbsp;Xie<sup>6</sup>, Weisong&nbsp;Liu<sup>7</sup>, Guowei&nbsp;Tang<sup>1</sup>, Yiheng&nbsp;Yang<sup>1</sup>, Jiangkai&nbsp;Wu<sup>3</sup><br>
  Yuge&nbsp;Huang<sup>3</sup>, Qingyi&nbsp;Si<sup>5</sup>, Jiaqi&nbsp;Wang<sup>5</sup>, Jian&nbsp;Liu<sup>3</sup>, Limin&nbsp;Wang<sup>1,†</sup>
</p>

<p align="center">
  <sup>1</sup>NJU · <sup>2</sup>CUHK MMLab · <sup>3</sup>Ant Group · <sup>4</sup>SJTU<br>
  <sup>5</sup>JD · <sup>6</sup>Glint Lab · <sup>7</sup>CASIS<br>
  <sub>* Equal contribution. † Corresponding author.</sub>
</p>

<p align="center">
  <a href="https://mcg-nju.github.io/VideoChat-Live/"><img src="https://img.shields.io/badge/Project%20Page-VideoChat--Live-0C2B56?style=flat-square&labelColor=555555" alt="Project Page"></a>
  &nbsp;
  <a href="https://huggingface.co/yyd7/VideoChat-Live-Pro"><img src="https://img.shields.io/badge/Model-VideoChat--Live--Pro-4F9A63?style=flat-square&labelColor=555555" alt="VideoChat-Live-Pro"></a>
  &nbsp;
  <a href="https://huggingface.co/yyd7/VideoChat-Live-4B"><img src="https://img.shields.io/badge/Model-VideoChat--Live--4B-3B82B5?style=flat-square&labelColor=555555" alt="VideoChat-Live-4B"></a>
</p>

<p align="center"><strong>Ask once. It keeps watching, decides when to speak, and continues observing while it answers.</strong></p>

## 🔥 Updates

- **2026-12-31** — Released the project homepage, model checkpoints, and inference code.

## Overview

VideoChat-Live is a full-duplex streaming video LLM for proactive interaction. It receives a live stream, maintains visual history, decides when to remain silent or respond, and keeps observing while a response is being produced.

## Main Results

The compact tables below report our two released checkpoints. The complete benchmark breakdown, comparison models, ranking tables, and interactive charts are available on the [project homepage](https://mcg-nju.github.io/VideoChat-Live/).

### Proactive response

ProactiveVQA is shown as **PAUC-F / PAUC**. OmniMMI-PA is shown as **F1 / First-hit accuracy**.

| Model | Size | Scores |
| --- | ---: | --- |
| **VideoChat-Live-Pro** | 35B-A3B | **ProactiveVQA** 59.0 / 54.4 · **OmniMMI-PA** 75.8 / 76.5 · **InteractionBench** 56.0 · **OVO-Timing** 55.7 · **ViSpeak** 75.7 · **IPIBench** 24.063 |
| **VideoChat-Live-4B** | 4B | **ProactiveVQA** 55.2 / 53.5 · **OmniMMI-PA** 70.0 / 62.0 · **InteractionBench** 54.7 · **OVO-Timing** 53.0 · **ViSpeak** 71.1 · **IPIBench** 22.000 |

### Perception & memory

| Model | Size | Scores |
| --- | ---: | --- |
| **VideoChat-Live-Pro** | 35B-A3B | **OVO-Bench (w/o HLD)** 75.3 · **StreamingBench** 89.9 · **OVBench** 73.0 · **ODVBench** 78.3 |
| **VideoChat-Live-4B** | 4B | **OVO-Bench (w/o HLD)** 71.3 · **StreamingBench** 87.1 · **OVBench** 69.0 · **ODVBench** 76.2 |

## Models

| Model | Size | Link |
| --- | ---: | --- |
| VideoChat-Live-Pro | 35B-A3B | [Hugging Face](https://huggingface.co/yyd7/VideoChat-Live-Pro) |
| VideoChat-Live-4B | 4B | [Hugging Face](https://huggingface.co/yyd7/VideoChat-Live-4B) |

## Installation

Use Python 3.10 or 3.11 on Linux with a CUDA-matched PyTorch build.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install torch torchvision
pip install -r Inference/requirements.txt
# Recommended serving backend for high
pip install -r Inference/vllm-requirements.txt
```

## Quick start

Set the local path to a downloaded checkpoint and run the included demo video. The CLI defaults to the vLLM backend and the `high` profile.

```bash
export VCL_MODEL_PATH=/path/to/VideoChat-Live-Pro
python -m Inference.videochat_live.cli \
  --model-path "$VCL_MODEL_PATH" \
  --backend-module Inference.videochat_live.vllm_backend \
  --video demo.mp4 \
  --question "Keep a running count of how many colored toy blocks the prosthetic hand has placed into the wooden boat. Update the count each time a block is released inside it." \
  --output runs/demo/trace.jsonl \
  --fps 4 \
  --inference-profile high \
  --max-steps 40 \
  --max-new-tokens 12
```

Use `--dry-run` to validate command wiring without a checkpoint or video.

The Hugging Face fallback is available when vLLM is not installed.

```bash
python -m Inference.videochat_live.cli \
  --model-path "$VCL_MODEL_PATH" \
  --backend-module Inference.videochat_live.hf_backend \
  --video demo.mp4 \
  --question "Keep a running count of how many colored toy blocks the prosthetic hand has placed into the wooden boat. Update the count each time a block is released inside it." \
  --output runs/demo-hf/trace.jsonl \
  --fps 4 \
  --inference-profile high \
  --max-steps 4 \
  --max-new-tokens 12
```

```bash
python -m Inference.videochat_live.cli \
  --dry-run \
  --output runs/smoke/trace.jsonl \
  --max-steps 2
```

## Inference documentation

Detailed runtime information is in [`Inference/README.md`](Inference/README.md). It covers the Hugging Face and vLLM adapters, history profiles, backend interface, trace format, and state protocol.

## License

The source code is released under the Apache License 2.0. Model checkpoints, demo media, and upstream model implementations may have separate terms. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

## Citation

Use this provisional citation for now. It will be replaced with the paper citation when the technical report is available.

```bibtex
@misc{yang2026videochatlive,
  title = {VideoChat-Live: Proactive Intelligence in Full-Duplex Streaming Video Interaction},
  author = {Yuandong Yang and Xiangyu Zeng and Yuhan Zhu and Xinlei Yu and Enzhi Zhou and Zhiqiu Zhang and Jun Zhang and Wuxuan Shi and Junan Lin and Yin Xie and Weisong Liu and Guowei Tang and Yiheng Yang and Jiangkai Wu and Yuge Huang and Qingyi Si and Jiaqi Wang and Jian Liu and Limin Wang},
  year = {2026},
  url = {https://mcg-nju.github.io/VideoChat-Live/},
  note = {Project homepage; paper forthcoming}
}
```
