# Deep Survey 03: Post-Training number rounding — AWQ, INT4 & FP4

> **Core Limit:** Missing or Mixed Information  
> **Course:** `small-language-models-production-serving-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does shrinking every model weight to three or four bits wreck answers unless you protect one tiny percent of channels?

Every weight error gets multiplied by the incoming signal passing through that channel. When a few channels carry huge signals, rough rounding in fewer bits turns tiny weight noise into broken outputs. Scaling those vital channels up before rounding keeps them sharp in uniform bits, unless you push the scale so high that every other channel loses detail.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** AWQ identifies the top 0.1%–1% salient weight channels using average input activation magnitudes (not weight norms) and applies a grid-searched per-channel scale s = s_X^alpha (fused inversely as 1/s into the prior layer) before uniform low-bit weight rounding.

**Why that mechanism works:** Output error equals Delta * RoundErr * x, so channels with large activations x dominate total distortion; scaling w by s > 1 while dividing x by s shrinks salient-channel relative error by (Delta'/Delta) * (1/s) without mixed-precision memory fragmentation or calibration-set regression.

**Why this hits a hard limit (Missing or Mixed Information):** large text AI decoding is memory-bandwidth bound with 79x–1700x more weight reads than activation reads, so preserving salient information inside uniform 4-bit weights lets fused kernels cut DRAM traffic ~4x and deliver 3.2–3.3x measured speedup on edge AI chips.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Select the 1% protected channels by weight squared-distance-norm instead of activation magnitude on INT3-g128 OPT-6.7B, or push the scale factor to s=4; if weight-norm selection matches activation-based selection or s=4 beats s=2, the mechanism is wrong.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Activation-aware Weight Quantization (AWQ)** | choosing which channels to scale up before rounding by measuring live input signal size instead of weight size |
| **W4A16 Weight-Only Quantization** | storing weights in 4 bits while keeping live signals in 16 bits to cut memory traffic during token generation |
| **Group-Wise Quantization Scaler (Delta)** | the step size set by the largest weight in a 128-weight block |
| **MXFP4 / NVFP4** | native 4-bit floating-point storage formats that fit 20B–26B sparse models inside 16–20 GB of memory |

- **Original Course Title:** Deep Survey 03: Post-Training Quantization — AWQ, INT4 & FP4
- **Pinned Primary Source:** `raw-material/auto-ingested/awq-activation-aware-quantization-2306-00978.txt` (`sha256: pinned-in-course...`)
