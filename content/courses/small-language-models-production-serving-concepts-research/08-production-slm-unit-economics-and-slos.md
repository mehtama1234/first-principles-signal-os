# Deep Survey 08: Production SLM Unit Economics and speed targets

> **Core Limit:** Waiting and Moving Data  
> **Course:** `small-language-models-production-serving-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a small model running on one chip cut serving bills by ten to thirty times at high traffic, yet cost more per answer than a shared big model when traffic is slow?

A small model fits on one chip with no cross-chip waiting, so packing many requests into one batch slashes cost per word under a strict speed budget. Once traffic fills the chip, however, extra requests pile up in a queue and break response-time promises. And if traffic is too low, paying for an idle dedicated chip costs more per word than a shared pay-per-use service.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Host a 7B-9B small language model on a single AI chips with continuous batching and multi-adapter sharing (such as S-LoRA or modular schedulers like Dynamo) instead of splitting across chips a 70B-175B dense model across 4 to 8 AI chips.

**Why that mechanism works:** Fitting all weights on one AI chips eliminates cross-AI chips all-reduce communication latency, moves roughly 10 times fewer weight bytes from memory per word-by-word writing step, and leaves more memory for concurrent saved prompt memory slots so larger batches share one weight read.

**Why this hits a hard limit (Waiting and Moving Data):** It removes two physical waiting-and-movement bottlenecks—inter-AI chips synchronization and massive weight streaming per token—driving a 10 to 30 times drop in saturated unit cost while staying inside interactive P99 time to first word and time per word speed targets.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Benchmark a single-AI chips 8B SLM against a multi-AI chips 70B large text AI across a QPS sweep while enforcing fixed P99 time to first word and time per word speed targets; if the SLM fails to deliver lower $/1M tokens at speed targets-compliant saturation, or if actual production QPS sits below the idle-AI chips break-even point against a serverless API, self-hosting the SLM loses.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Time-to-First-Token (TTFT) & Time-Per-Output-Token (TPOT)** | the two halves of the user speed budget: waiting for the first word (queue plus prompt read) and the pace of each following word |
| **Continuous Batching Saturation** | the batch size where grouping more requests stops lowering cost safely because queue waiting breaks latency promises |
| **Single-GPU Residency vs. Tensor Parallelism** | keeping all weights on one chip instead of splitting them across multiple chips that must wait on each other every layer |
| **Idle-GPU Cost Inversion (AV2 / CA3)** | the low-traffic zone where paying hourly for an underused specialist AI chips costs more per token than a shared generalist API |

- **Original Course Title:** Deep Survey 08: Production SLM Unit Economics and SLOs
- **Pinned Primary Source:** `raw-material/auto-ingested/nvidia-slm-agentic-ai-2506-02153.txt` (`sha256: pinned-in-course...`)
