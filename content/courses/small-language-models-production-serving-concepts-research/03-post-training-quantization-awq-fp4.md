# Scaling Up One Percent of High-Signal Channels Preserves Model Quality Under Coarse Four-Bit Rounding

> **Core Limit:** Missing or Mixed Information · **Course:** `small-language-models-production-serving-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does rounding every model weight to three or four bits wreck answers unless you protect one tiny percent of channels?

When a text model writes one word at a time, the chip spends almost all its time hauling stored weights out of memory rather than doing math. On a desktop graphics card running a 7-billion-weight model, reading a 200-word prompt takes 10 milliseconds, while writing just 20 reply words takes 310 milliseconds. Weight reads outnumber live signal reads by 79 times in cross-checking layers (134 megabytes versus 1.7 megabytes) and 1,700 times in feed-forward layers (271 megabytes versus 0.2 megabytes).

Shrinking stored weights from 16 bits down to 4 bits cuts memory traffic fourfold. Yet naively rounding every weight to a coarse 3-bit or 4-bit grid ruins the model's answers.

The reason sits in simple multiplication. Every layer multiplies a stored weight by a live incoming signal. Any rounding mistake in the weight gets multiplied directly by the incoming signal passing through that channel. Roughly 99% of channels carry modest signals and tolerate rough rounding, while a tiny 0.1% to 1% of channels carry huge live signals that blow up small rounding noise into broken outputs.

## Why Picking Vital Channels by Weight Size or Mixing Bit Widths Breaks

Two common shortcuts fail when compressing weights:

- **Protecting the largest weights instead of the largest live signals:** On a 6.7-billion-weight model compressed to 3-bit blocks of 128 weights, naive rounding pushes text-prediction error (perplexity, where lower is better) from 10.86 up to 23.54. Keeping 1% of channels at 16 bits based on live input signal size drops that error all the way back to 11.39. Picking the top 1% by weight size barely helps (22.37)—almost no better than picking random channels (24.23).
- **Storing 1% in 16 bits and 99% in 4 bits:** Mixing two different bit widths inside the same table breaks aligned chip memory reads and adds branching overhead, wiping out the real-world speed gain.

## Why Per-Channel Pre-Rounding Scaling Fixes the Root Limit

This failure bottoms out in **missing or mixed information**: coarse bit grids destroy the exact 1% of feature lanes where huge live signals amplify rounding error.

A simple algebraic trick protects those vital channels while keeping every stored weight in the exact same uniform 4-bit or 3-bit format:

- **Scale weights up before rounding, divide the live signal by the same factor:** Multiply a vital weight column by a scale factor greater than 1 before rounding, and fold the inverse division into the preceding layer. Because boosting a tiny fraction of weights rarely changes the largest value in a 128-weight block, the block's rounding step stays almost flat while the vital channel's relative rounding error shrinks by nearly 1 divided by the scale factor.
- **Balance vital versus ordinary channels with one tuning knob:** On the 6.7-billion model, scaling vital channels by 2 changed the block maximum in only 8.2% of blocks (raising the step size by just 1.038x), cutting vital-channel error nearly in half (0.519x) and dropping error from 23.54 down to 11.92—and searching one smooth exponent brought it all the way to 11.39 without overfitting to a small calibration dataset.
- **Pair uniform 4-bit packing with fused unpacking code:** Keeping uniform 4-bit tables lets specialized chip routines unpack weights on the fly, delivering a measured 3.2 to 3.3 times wall-clock speedup over 16-bit serving (such as 30 words per second for a 13-billion model on an 8-gigabyte laptop chip, and fitting a 20-billion selective-slice model inside 16 gigabytes with native 4-bit floating-point storage).

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Pushing the scale factor too high backfires. At a scale of 4 on the 6.7-billion model, 21.2% of blocks expanded their maximum step size (1.213x), adding noise to the other 99% of channels and pushing error back up to 12.36. In addition, studies across 1.5-billion to 70-billion reasoning models show 8-bit and 4-bit weight storage are nearly lossless, whereas dropping below 4 bits (3 bits or fewer) carries sharp accuracy losses on smaller models and harder multi-step reasoning tasks. Without fused on-the-fly unpacking routines, 4-bit storage also fails to yield wall-clock speedups.

**How to disprove it:** On 3-bit 128-weight blocks of the 6.7-billion model, select the protected 1% of channels by weight magnitude instead of live input signal magnitude, or push the scale factor up to 4. If weight-magnitude selection matched live-signal selection, or if a scale of 4 beat a scale of 2, this explanation would be proved wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **Activation-aware Weight Quantization (AWQ)** | Selecting vital channels to scale up before rounding using live input signal size instead of weight size |
| **W4A16 Weight-Only Quantization** | Storing weights in 4 bits while keeping live signals in 16 bits to cut memory traffic fourfold during generation |
| **Group-Wise Quantization Scaler (`Delta`)** | The rounding step size set by the largest weight in a 128-weight block |
| **MXFP4 / NVFP4** | Native 4-bit floating-point formats fitting 20B–26B sparse models inside 16–20 GB of memory |
| **Fused Dequantization Kernels (`TinyChat`)** | On-the-fly 4-bit unpacking routines that convert memory savings into 3.2–3.3x wall-clock speedup |

- **Primary Source:** `small-language-models-production-serving-concepts-research/raw-material/auto-ingested/awq-activation-aware-quantization-2306-00978.txt`
- **Source SHA-256:** `1caf3363986e0594f8e4e063a98f94b0d705064b4d3916492923fde80cfa855e`
- **Inspection Scope:** `selected_sections_read`
