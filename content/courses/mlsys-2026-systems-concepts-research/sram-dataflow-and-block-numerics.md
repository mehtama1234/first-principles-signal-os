# Deep Survey: SRAM Dataflow live answering Pipelines & Casting-Free Block-Scaled Numerics

> **Core Limit:** Waiting and Moving Data  
> **Course:** `mlsys-2026-systems-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can streaming weights through fast on-chip memory and carefully scaled small numbers beat loading big numbers from off-chip AI chips memory?

Generating one word at a time forces a chip to read huge weight tables for very little math. Every trip to a distant off-chip shelf leaves math units waiting, so keeping active weights on the fast desk cuts delay. When you shrink numbers to fewer bits, picking a smart shared scale avoids rounding damage without wasting trips converting back and forth. This breaks down if the model is too large for the desk or if shrinking hurts delicate task accuracy.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** SHIP and Dataflow keep weights streaming through on-chip SRAM without CPU launch barriers, ScaleSearch searches optimal block scales instead of max-magnitude defaults, and FP8-Flow-split-expert removes BF16 Q/DQ casts without triggering double-rounding drift.

**Why that mechanism works:** Keeping weights in on-chip SRAM bypasses the off-chip fast chip memory bandwidth wall where AI chips extract as little as 21% bandwidth during word-by-word writing, while searched block scales and casting-free FP8 cut bytes moved per token without outlier distortion.

**Why this hits a hard limit (Waiting and Moving Data):** Directly removes off-chip memory-bandwidth starvation and redundant format-conversion traffic that set per-token word-by-word writing latency and energy.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If word-by-word writing batches were large enough to become purely compute-bound and off-chip fast chip memory bandwidth were never saturated, SRAM-only pipelines and casting-free FP8 would not reduce per-token latency.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **SRAM-Based Huge Inference Pipelines (SHIP / Groq)** | keeping the whole model on fast on-chip desks across linked chips |
| **Spatial Dataflow Architecture** | streaming weights straight through math stations without CPU launch pauses |
| **Block Floating Point Scale Search (ScaleSearch)** | choosing each small number group's shared scale to minimize rounding damage |
| **Casting-Free FP8 (FP8-Flow-MoE)** | avoiding wasted format-conversion trips between 8-bit and 16-bit numbers |

- **Original Course Title:** Deep Survey: SRAM Dataflow Inference Pipelines & Casting-Free Block-Scaled Numerics
- **Pinned Primary Source:** `research/deep-surveys/sram-dataflow-and-block-numerics.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_sram_dataflow_and_block_numerics.py`
