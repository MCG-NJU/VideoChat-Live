<h1 align="center">VideoChat-Live</h1>
<h3 align="center">Proactive Intelligence in Full-Duplex Streaming Video Interaction</h3>

<p align="center">
  Yuandong Yang<sup>1,*</sup>, Xiangyu Zeng<sup>1,*</sup>, Yuhan Zhu<sup>1,*</sup>, Xinlei Yu<sup>2,*</sup>, Enzhi Zhou<sup>3,*</sup>, Zhiqiu Zhang<sup>4</sup>, Jun Zhang<sup>5</sup>, Wuxuan Shi<sup>3</sup>, Junan Lin<sup>3</sup>, Yin Xie<sup>6</sup>, Weisong Liu<sup>7</sup>, Guowei Tang<sup>1</sup>, Yiheng Yang<sup>1</sup>, Jiangkai Wu<sup>3</sup>, Yuge Huang<sup>3</sup>, Qingyi Si<sup>5</sup>, Jiaqi Wang<sup>5</sup>, Jian Liu<sup>3</sup>, Limin Wang<sup>1,†</sup><br>
  <sup>1</sup>NJU · <sup>2</sup>CUHK MMLab · <sup>3</sup>Ant Group · <sup>4</sup>SJTU · <sup>5</sup>JD · <sup>6</sup>Glint Lab · <sup>7</sup>CASIS<br>
  <sub>* Equal contribution. † Corresponding author.</sub>
</p>

<p align="center">
  <a href="https://mcg-nju.github.io/VideoChat-Live/">Homepage</a> ·
  <a href="https://huggingface.co/yyd7/VideoChat-Live-Pro">Models</a> ·
  <a href="https://github.com/MCG-NJU/VideoChat-Live">Repository</a>
</p>

<p align="center"><strong>Ask once. It keeps watching, decides when to speak, and continues observing while it answers.</strong></p>

## Update

- **2026-12-31** — Released the project homepage, model checkpoints, and inference code.

## Overview

VideoChat-Live is a full-duplex streaming video-language model for proactive interaction. It receives a live stream, maintains visual history, decides when to remain silent or respond, and keeps observing while a response is being produced.

This repository contains the released runtime, model adapters, command-line entry point, history policies, and trace writer for running the public checkpoints.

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
