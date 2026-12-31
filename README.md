<p align="center">
  <img src="assets/logo.png" width="160" alt="VideoChat-Live logo">
</p>

<h1 align="center">VideoChat-Live</h1>
<h3 align="center">Proactive Intelligence in Full-Duplex Streaming Video Interaction</h3>

<p align="center">
  Yuandong&nbsp;Yang<sup>1,*</sup>, Xiangyu&nbsp;Zeng<sup>1,*</sup>, Yuhan&nbsp;Zhu<sup>1,*</sup>, Xinlei&nbsp;Yu<sup>2,*</sup>, Enzhi&nbsp;Zhou<sup>3,*</sup><br>
  Zhiqiu&nbsp;Zhang<sup>4</sup>, Jun&nbsp;Zhang<sup>5</sup>, Wuxuan&nbsp;Shi<sup>3</sup>, Junan&nbsp;Lin<sup>3</sup>, Yin&nbsp;Xie<sup>6</sup>, Weisong&nbsp;Liu<sup>7</sup><br>
  Guowei&nbsp;Tang<sup>1</sup>, Yiheng&nbsp;Yang<sup>1</sup>, Jiangkai&nbsp;Wu<sup>3</sup>, Yuge&nbsp;Huang<sup>3</sup>, Qingyi&nbsp;Si<sup>5</sup>, Jiaqi&nbsp;Wang<sup>5</sup><br>
  Jian&nbsp;Liu<sup>3</sup>, Limin&nbsp;Wang<sup>1,†</sup>
</p>

<p align="center">
  <sup>1</sup>NJU · <sup>2</sup>CUHK MMLab · <sup>3</sup>Ant Group · <sup>4</sup>SJTU<br>
  <sup>5</sup>JD · <sup>6</sup>Glint Lab · <sup>7</sup>CASIS<br>
  <sub>* Equal contribution. † Corresponding author.</sub>
</p>

<p align="center">
  <a href="https://mcg-nju.github.io/VideoChat-Live/"><img src="https://img.shields.io/badge/Project%20Page-VideoChat--Live-0C2B56?style=flat-square&labelColor=555555" alt="Project Page"></a>
  &nbsp;
  <a href="https://huggingface.co/yyd7/VideoChat-Live-Pro"><img src="https://img.shields.io/badge/Model-VideoChat--Live--Pro-4F9A63?style=flat-square&labelColor=555555" alt="Model"></a>
</p>

<p align="center"><strong>Ask once. It keeps watching, decides when to speak, and continues observing while it answers.</strong></p>

## 🔥 Updates

- **2026-12-31** — Released the project homepage, model checkpoints, and inference code.

## Overview

VideoChat-Live is a full-duplex streaming video LLM for proactive interaction. It receives a live stream, maintains visual history, decides when to remain silent or respond, and keeps observing while a response is being produced.

## Main Results

VideoChat-Live-Pro leads the five core proactive benchmarks and all four perception & memory benchmarks in the current comparison. The tables follow the ranking policy used on the project homepage. ProactiveVQA and OmniMMI-PA report paired metrics, while IPIBench is included as an additional proactive benchmark.

### Proactive response

The default view shows the top seven models by average rank. Expand the table to see every model with a reported score.

| Rank | Model | Size | Avg. rank | Coverage | ProactiveVQA (PAUC-F / PAUC) | OmniMMI-PA (F1 / First) | InteractionBench | OVO-Timing | ViSpeak | IPIBench |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | VideoChat-Live-Pro | 35B-A3B | 1.2 | 6/6 | 59.0 / 54.4 | 75.8 / 76.5 | 56.0 | 55.7 | 75.7 | 24.063 |
| 2 | VideoChat-Live-4B | 4B | 2.3 | 6/6 | 55.2 / 53.5 | 70.0 / 62.0 | 54.7 | 53.0 | 71.1 | 22.000 |
| 3 | GPT-Live-1.2 | — | 2.8 | 6/6 | 51.6 / 51.1 | 65.7 / 62.5 | 52.8 | 46.6 | 61.4 | 26.049 |
| 4 | Inkling Interaction | 410B-A11.6B | 3.5 | 2/6 | — / 52.3 | — / — | 48.9 | — | — | — |
| 5 | MOSS-VL-Realtime | 11B | 6.7 | 6/6 | 40.7 / 43.9 | 62.4 / 63.5 | 40.5 | 30.9 | 46.0 | 11.718 |
| 6 | LiveCue | 35B-A3B | 6.8 | 5/6 | 30.5 / 48.9 | 39.7 / 40.5 | 43.8 | 32.3 | 55.6 | — |
| 7 | OneStreamer | 4B | 7.8 | 6/6 | 38.8 / 39.1 | 47.6 / 43.0 | 38.2 | 29.0 | 60.5 | 16.251 |

<details>
<summary>Show all proactive models</summary>

| Rank | Model | Size | Avg. rank | Coverage | ProactiveVQA (PAUC-F / PAUC) | OmniMMI-PA (F1 / First) | InteractionBench | OVO-Timing | ViSpeak | IPIBench |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | VideoChat-Live-Pro | 35B-A3B | 1.2 | 6/6 | 59.0 / 54.4 | 75.8 / 76.5 | 56.0 | 55.7 | 75.7 | 24.063 |
| 2 | VideoChat-Live-4B | 4B | 2.3 | 6/6 | 55.2 / 53.5 | 70.0 / 62.0 | 54.7 | 53.0 | 71.1 | 22.000 |
| 3 | GPT-Live-1.2 | — | 2.8 | 6/6 | 51.6 / 51.1 | 65.7 / 62.5 | 52.8 | 46.6 | 61.4 | 26.049 |
| 4 | Inkling Interaction | 410B-A11.6B | 3.5 | 2/6 | — / 52.3 | — / — | 48.9 | — | — | — |
| 5 | MOSS-VL-Realtime | 11B | 6.7 | 6/6 | 40.7 / 43.9 | 62.4 / 63.5 | 40.5 | 30.9 | 46.0 | 11.718 |
| 6 | LiveCue | 35B-A3B | 6.8 | 5/6 | 30.5 / 48.9 | 39.7 / 40.5 | 43.8 | 32.3 | 55.6 | — |
| 7 | OneStreamer | 4B | 7.8 | 6/6 | 38.8 / 39.1 | 47.6 / 43.0 | 38.2 | 29.0 | 60.5 | 16.251 |
| 8 | LiveCue | 4B | 8.2 | 5/6 | 33.5 / 44.5 | 48.7 / 43.5 | 39.2 | 25.2 | 53.0 | — |
| 9 | ALIVE | 8B | 8.3 | 6/6 | 30.1 / 48.3 | 41.2 / 38.5 | 39.5 | 37.6 | 22.5 | 23.961 |
| 10 | LLaVA-OV 2.5 | 9B | 8.7 | 6/6 | 43.6 / 38.2 | 64.0 / 62.5 | 40.5 | 17.9 | 43.8 | 10.872 |
| 11 | LLaVA-OV 2.5 | 4B | 10.2 | 6/6 | 36.6 / 30.9 | 62.7 / 62.5 | 36.9 | 22.4 | 27.0 | 13.817 |
| 12 | Gemini 4 Live | — | 10.5 | 2/6 | — / 49.8 | — / — | 31.3 | — | — | — |
| 13 | AURA-2.0 | 9B | 11.5 | 6/6 | 20.5 / 46.6 | 24.5 / 22.5 | 34.6 | 20.5 | 45.0 | 20.949 |
| 14 | Sage-Interaction | — | 11.5 | 6/6 | 22.8 / 36.2 | 54.9 / 55.0 | 36.6 | 16.2 | 35.6 | 14.408 |
| 15 | AURA | 8B | 13.2 | 6/6 | 41.7 / 35.8 | 42.3 / 40.0 | 30.1 | 22.3 | 16.6 | 7.999 |
| 16 | JoyAI-VL-Interaction | 8B | 14.5 | 6/6 | 12.5 / 39.7 | 37.6 / 18.5 | 28.2 | 17.6 | 44.2 | 11.414 |
| 17 | Realtime-Venus-Omni | 9B | 14.5 | 6/6 | 25.0 / 28.1 | 35.0 / 35.0 | 31.4 | 7.4 | 25.2 | 13.449 |
| 18 | VideoChat3 | 4B | 14.7 | 6/6 | 35.5 / 32.8 | 31.2 / 31.0 | 31.8 | 14.7 | 19.3 | 1.238 |
| 19 | Mage-VL | 4B | 15.7 | 6/6 | — / 32.8 | 14.6 / 7.0 | 21.3 | 22.5 | 1.8 | 3.210 |
| 20 | MiniCPM-o-4.5 | 9B | 17.3 | 6/6 | 24.3 / 29.7 | 17.7 / 3.5 | 21.4 | 11.6 | 13.6 | 1.355 |

</details>

### Perception & memory

| Rank | Model | Size | Avg. rank | Coverage | OVO-Bench (w/o HLD) | StreamingBench | OVBench | ODVBench |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | VideoChat-Live-Pro | 35B-A3B | 1.0 | 4/4 | 75.3 | 89.9 | 73.0 | 78.3 |
| 2 | VideoChat-Live-4B | 4B | 2.0 | 4/4 | 71.3 | 87.1 | 69.0 | 76.2 |
| 3 | OneStreamer | 4B | 3.2 | 4/4 | 68.5 | 86.9 | 66.8 | 71.3 |
| 4 | LLaVA-OV 2.5 | 9B | 6.2 | 4/4 | 69.1 | 86.0 | 60.2 | 60.5 |
| 5 | ALIVE | 8B | 6.8 | 4/4 | 66.5 | 86.5 | 62.2 | 60.0 |
| 6 | JoyAI-VL-Interaction | 8B | 7.2 | 4/4 | 63.4 | 82.7 | 62.3 | 68.6 |
| 7 | LLaVA-OV 2.5 | 4B | 7.2 | 4/4 | 68.0 | 85.3 | 58.5 | 62.0 |

<details>
<summary>Show all perception & memory models</summary>

| Rank | Model | Size | Avg. rank | Coverage | OVO-Bench (w/o HLD) | StreamingBench | OVBench | ODVBench |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | VideoChat-Live-Pro | 35B-A3B | 1.0 | 4/4 | 75.3 | 89.9 | 73.0 | 78.3 |
| 2 | VideoChat-Live-4B | 4B | 2.0 | 4/4 | 71.3 | 87.1 | 69.0 | 76.2 |
| 3 | OneStreamer | 4B | 3.2 | 4/4 | 68.5 | 86.9 | 66.8 | 71.3 |
| 4 | LLaVA-OV 2.5 | 9B | 6.2 | 4/4 | 69.1 | 86.0 | 60.2 | 60.5 |
| 5 | ALIVE | 8B | 6.8 | 4/4 | 66.5 | 86.5 | 62.2 | 60.0 |
| 6 | JoyAI-VL-Interaction | 8B | 7.2 | 4/4 | 63.4 | 82.7 | 62.3 | 68.6 |
| 7 | LLaVA-OV 2.5 | 4B | 7.2 | 4/4 | 68.0 | 85.3 | 58.5 | 62.0 |
| 8 | VideoChat3 | 4B | 7.8 | 4/4 | 59.6 | 81.9 | 62.5 | 70.8 |
| 9 | AURA | 8B | 8.8 | 4/4 | 58.8 | 83.2 | 58.3 | 65.6 |
| 10 | MOSS-VL-Realtime | 11B | 9.0 | 4/4 | 66.4 | 82.9 | 53.7 | 63.9 |
| 11 | AURA-2.0 | 9B | 9.2 | 4/4 | 65.3 | 85.8 | 54.4 | 58.9 |
| 12 | Mage-VL | 4B | 9.5 | 4/4 | 60.2 | 82.1 | 57.5 | 64.1 |

</details>

Human reference is shown in the InteractionBench chart only. BLIP-Live-Qwen remains in the ProactiveVQA chart but is omitted from aggregate rankings because it reports one benchmark. Realtime-Venus-Omni-1.5 is included in the InteractionBench chart and is excluded from the aggregate ranking.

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
