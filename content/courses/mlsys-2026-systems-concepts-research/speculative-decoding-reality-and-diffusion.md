# Deep Survey: Speculative Decoding Reality Check, Sparse Self-Speculation & Diffusion Drafters

> **Core Limit:** Feedback and Delay  
> **Course:** `mlsys-2026-systems-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does drafting multiple future words at once speed up single-user generation yet fail or slow down when a server serves a large crowd?

Drafting several words ahead lets a big model check them all in one pass using spare math capacity. For one user, checking five guesses takes nearly the same time as one word because reading memory sets the pace. In a large crowd, the server has no spare math capacity left, so wrong guesses waste real work and slow everyone down. This changes if the drafter predicts in parallel and matches the big model closely while batch size stays low.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Speculative Decoding: Performance or Illusion? bounds production vLLM speedups across real batch sizes; SpecDiff-2 and TiDAR replace sequential drafting with aligned parallel diffusion drafting; Sparse Self-Speculation drafts reasoning chains using sparse KV reads.

**Why that mechanism works:** Parallel diffusion drafting removes the serial dependency inside drafting, sparse self-speculation cuts saved prompt memory reads during long reasoning chains, and batch-aware bounds prevent enabling speculation past the compute-bound crossover.

**Why this hits a hard limit (Feedback and Delay):** Breaks the sequential one-token-at-a-time feedback delay in memory-bound regimes while preventing negative speedups when high production concurrency saturates compute.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If target-model verification cost stayed completely flat as batch size grew from 1 to 128, speculative decoding would maintain the same speedup factor in crowded production servers as at batch size 1.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Speculative Decoding Batch Crossover (Performance or Illusion?)** | the crowd size where spare math disappears and checking guesses slows the server |
| **Diffusion Drafter Alignment (SpecDiff-2 / TiDAR)** | proposing multiple candidate words in parallel while matching the main model closely |
| **Sparse Self-Speculative Decoding** | drafting with a light subset of memory notes and checking against the full notes |
| **Multi-Token Prediction (MTP)** | built-in extra prediction heads that guess several future tokens inside the main model |

- **Original Course Title:** Deep Survey: Speculative Decoding Reality Check, Sparse Self-Speculation & Diffusion Drafters
- **Pinned Primary Source:** `research/deep-surveys/speculative-decoding-reality-and-diffusion.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab06_speculative_decoding_reality_and_diffusion.py`
