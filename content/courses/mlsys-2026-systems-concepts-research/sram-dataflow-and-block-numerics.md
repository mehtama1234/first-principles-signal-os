# Why On-Chip Memory Streaming and Smart Small Numbers Beat Huge Off-Chip Memory

> **Core Limit:** Waiting and Moving Data · **Course:** `mlsys-2026-systems-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Streaming Weights Through Tiny On-Chip Memory and Compact Numbers Beat Loading From Huge Off-Chip Memory?

When a language model writes one word at a time, every single word requires reading all active model weights and the entire saved prompt memory while doing very little math per byte loaded. Adding larger off-chip memory chips does not fix how slowly bytes trickle into the math cores.

Keeping active weights directly in ultra-fast on-chip memory—or shrinking every number to `8` or `4` bits with carefully chosen shared scales—slashes the bytes moved per word and removes the idle wait stalling the math units.

## Why Off-Chip Memory Starvation, Format Conversions, and Naive Block Scales Break Down

Standard word-by-word serving hits two compounding data-movement walls:
1. **Off-chip memory starvation:** Popular accelerator chips can extract as little as `21%` of their available off-chip memory transfer capacity during word-by-word generation because of host scheduling overhead, global synchronization barriers, and weak compute-transfer overlap.
2. **Format-conversion traffic and outlier distortion:** Shrinking weights and intermediate numbers to `8`-bit or microscaled `4`-bit formats cuts bytes moved by `2` to `4` times. Yet conventional `8`-bit split-expert setups repeatedly convert numbers back and forth to `16`-bit formats, burning memory transfer capacity and erasing theoretical speedups. Naively skipping those conversions triggers double-rounding drift. Meanwhile, standard block floating-point formats set each small group's shared scale strictly from its single largest value—so one extreme outlier blows up the scale and crushes every normal number in the block to zero.

## Why On-Chip Dataflow Streaming, Searched Block Scales, and Casting-Free 8-Bit Flow Fix the Wall

This slowdown is a pure **Waiting and Moving Data** limit: off-chip memory-speed starvation and redundant number-format conversions set per-word wait time and energy.

Four hardware-and-numerics advances cut that movement directly:
1. **Multi-chip on-chip memory chains:** Pin model weights entirely inside ultra-fast on-chip memory spread across a pre-scheduled multi-chip assembly line, serving hundreds of billions of words daily with fixed, repeatable sub-millisecond spacing between words and zero off-chip weight loads.
2. **Spatial dataflow streaming:** Stream weights and intermediate values straight between on-chip math stations and tiered memory without host-mediated step launches or global barriers, bypassing the `21%` effective memory-transfer ceiling.
3. **Searched block scales:** Instead of setting a `4`-bit block's shared scale from its single maximum value, search candidate scales directly to trade slight clipping of one extreme outlier against much finer precision for all remaining numbers. On `Blackwell` (`B200`), hardware microscaled `4`-bit formats fit a `70`-billion-weight model in roughly `35` gigabytes of weights plus `50` gigabytes of `128`-thousand-word saved memory on a single `192`-gigabyte chip at roughly `2x` the `8`-bit output speed of an `H100`.
4. **Casting-free 8-bit numerical flow:** Redesign the numerical flow across split-expert stages so numbers stay in `8`-bit throughout without redundant `16`-bit round-trip conversions and without accumulating double-rounding drift.

## Where On-Chip Streaming and 4-Bit Formats Stop Working — and How to Disprove Them

Pure on-chip memory chains excel at ultra-fast interactive generation, yet hit strict chip-count and dollar-per-gigabyte ceilings for trillion-weight models and huge concurrent saved-memory pools. On standard accelerator chips, microscaled `4`-bit formats work smoothly for calibration-friendly chat serving, yet delicate domain fine-tunes can lose quality and still require quality-gated `8`-bit fallback.

**Disproof test:** Run word-by-word generation at batches large enough to saturate chip math engines while off-chip memory transfer speed stays well below saturation. If on-chip streaming chains and casting-free `8`-bit formats still cut per-word wait time under purely math-bound load, the memory-movement explanation is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **SRAM-Based Huge Inference Pipelines (`SHIP` / Groq)** | Pinning weights in on-chip SRAM across deterministic multi-chip pipelines to eliminate HBM loads |
| **Spatial Dataflow Architecture (`Dataflow Is All You Need`)** | Streaming weights directly across on-chip compute units without CPU launch barriers |
| **Block Floating Point Scale Search (`ScaleSearch`)** | Searching each block's shared scale to balance outlier clipping against bulk rounding error |
| **Casting-Free FP8 (`FP8-Flow-MoE`)** | Keeping MoE activations in FP8 end-to-end without redundant BF16 Q/DQ casts or double-quantization drift |
| **Microscaled FP4 (`NVFP4` / `MXFP4`)** | Hardware `4`-bit block-scaled formats fitting `70B` weights (`~35 GB`) + `128K` KV cache (`~50 GB`) on one `192 GB` B200 |

- **Pinned Source:** `mlsys-2026-systems-concepts-research/research/deep-surveys/sram-dataflow-and-block-numerics.md`
- **Source SHA-256:** `03177f0d8c983b985d6f5d780941c76c213a43cf94ed62c9c9f932f8df7ee346`
