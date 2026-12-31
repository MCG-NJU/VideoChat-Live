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

The tables below show the seven models selected for each group. Our released checkpoints are highlighted. See the [project homepage](https://mcg-nju.github.io/VideoChat-Live/) for the complete comparison, full benchmark results, and interactive charts.

### Proactive response

ProactiveVQA is reported as **PAUC-F / PAUC**. OmniMMI-PA is reported as **F1 / First-hit accuracy**.

| Model | Size | Interaction-<br>Bench | ProactiveVQA<br>PAUC-F / PAUC | OmniMMI&#8209;PA<br>F1 / First | OVO-Timing | ViSpeak | IPIBench |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **VideoChat-Live-Pro** | 35B&#8209;A3B | **56.0** | **59.0**&nbsp;/&nbsp;**54.4** | **75.8**&nbsp;/&nbsp;**76.5** | **55.7** | **75.7** | **24.1** |
| **VideoChat-Live-4B** | 4B | **54.7** | **55.2**&nbsp;/&nbsp;**53.5** | **70.0**&nbsp;/&nbsp;62.0 | **53.0** | **71.1** | 22.0 |
| GPT-Live-1.2 | — | 52.8 | 51.6&nbsp;/&nbsp;51.1 | 65.7&nbsp;/&nbsp;62.5 | 46.6 | 61.4 | **26.0** |
| Inkling&nbsp;Interaction | 410B&#8209;A11.6B | 48.9 | —&nbsp;/&nbsp;52.3 | —&nbsp;/&nbsp;— | — | — | — |
| MOSS-VL-Realtime | 11B | 40.5 | 40.7&nbsp;/&nbsp;43.9 | 62.4&nbsp;/&nbsp;**63.5** | 30.9 | 46.0 | 11.7 |
| LiveCue | 35B&#8209;A3B | 43.8 | 30.5&nbsp;/&nbsp;48.9 | 39.7&nbsp;/&nbsp;40.5 | 32.3 | 55.6 | — |
| OneStreamer | 4B | 38.2 | 38.8&nbsp;/&nbsp;39.1 | 47.6&nbsp;/&nbsp;43.0 | 29.0 | 60.5 | 16.3 |

### Perception & memory

| Model | Size | OVO-Bench<br>w/o HLD | StreamingBench<br>Real-Time | OVBench | ODVBench |
| --- | ---: | ---: | ---: | ---: | ---: |
| **VideoChat-Live-Pro** | 35B&#8209;A3B | **75.3** | **89.9** | **73.0** | **78.3** |
| **VideoChat-Live-4B** | 4B | **71.3** | **87.1** | **69.0** | **76.2** |
| OneStreamer | 4B | 68.5 | 86.9 | 66.8 | 71.3 |
| LLaVA-OV&nbsp;2.5&nbsp;9B | 9B | 69.1 | 86.0 | 60.2 | 60.5 |
| ALIVE | 8B | 66.5 | 86.5 | 62.2 | 60.0 |
| JoyAI-VL-Interaction | 8B | 63.4 | 82.7 | 62.3 | 68.6 |
| LLaVA-OV&nbsp;2.5&nbsp;4B | 4B | 68.0 | 85.3 | 58.5 | 62.0 |
## Models

| Model | Size | Link |
| --- | ---: | --- |
| VideoChat-Live-Pro | 35B&#8209;A3B | [Hugging Face](https://huggingface.co/yyd7/VideoChat-Live-Pro) |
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
