# Deep Survey 01: SLM Architecture & Data Efficiency

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `small-language-models-production-serving-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a compact language model with ten times fewer weights match a giant model from two years earlier on coding and math?

A small model closes the gap through far more curated practice and leaner memory shortcuts during reading. Instead of checking every past word at every layer, it mixes short local windows with a few wide checks to stay inside a tight memory budget. That trick breaks down when a task demands rare trivia lookup that cannot fit inside a tiny weight budget.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Modern 1B–14B SLMs replace uniform dense attention stacks and compute-optimal token budgets with heavily over-trained curated corpora (11T–36T tokens) and hybrid layer layouts (local/global attention, Gated DeltaNet, Mamba-2, or small-active split-expert).

**Why that mechanism works:** Curated multi-trillion-token practice packs dense task patterns into every active weight, while interleaving local windows or linear-state layers cuts the per-token saved prompt memory bytes that must be stored and streamed at long context.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Production serving is paid per live answering token rather than per training token, so shifting effort into training sample_support and compact state lets a 3B–9B model fit on a single 16–24 GB AI chips at 128K–262K context.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Train a hybrid-layer 4B model and a uniform 4B model on identical curated token counts and measure sustained 128K-context throughput and benchmark scores; if the hybrid shows no KV-memory or throughput gain, or if tripling curated tokens yields zero gain on held-out coding and math, the explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Over-training beyond Chinchilla ratio** | giving a small model far more curated practice tokens to minimize serving cost rather than training cost |
| **Hybrid SSM / Local-Global Attention** | mixing short local windows or running-summary layers with a few wide full-attention checks |
| **KV-Cache Footprint** | the working memory stored for earlier tokens during long-context reading |
| **Small-Active Mixture-of-Experts (MoE)** | activating only a small slice of total weights per token to stay within the compute budget |

- **Original Course Title:** Deep Survey 01: SLM Architecture & Data Efficiency
- **Pinned Primary Source:** `raw-material/auto-ingested/slm-survey-2501-05465.txt` (`sha256: pinned-in-course...`)
