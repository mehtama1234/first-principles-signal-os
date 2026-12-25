# 4D Parallel Training: Data Parallelism, FSDP, number grids Parallelism & Pipeline Schedules

> **Core Limit:** Waiting and Moving Data  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does every single way of splitting a huge model hit a hard wall well before a thousand chips unless you combine them across link speeds?

Keeping full model copies on every chip runs out of memory, while splitting one layer across too many chips floods the network with chatter. Passing layers down a line cuts network traffic yet creates idle bubbles whenever the batch is small. Mixing all four styles matches each split to the network that can carry it, unless the model fits on one node.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** 4D parallelism combines FSDP (weight/state splitting across chips), number grids Parallelism (intra-node layer splitting), Pipeline Parallelism (inter-node stage splitting), and Flexible Context Parallelism (long-sequence ring splitting).

**Why that mechanism works:** FSDP stays compute-bound above a critical tokens-per-chip threshold, TP stays compute-bound up to ~8-16 fast local links, PP keeps cross-node traffic tiny when microbatch count exceeds stages, and dynamic Ring-CP balances skewed sequence lengths (1.47x-2.24x in arXiv:2602.21788).

**Why this hits a hard limit (Waiting and Moving Data):** It navigates non-overlapping fast chip memory capacity, link bandwidth, and pipeline-bubble cliffs so 70B-600B+ training runs sustain high utilization across thousands of chips.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare per-step compute versus exposed communication and bubble time on a 64-chip cluster for pure 64-way TP, 8-way PP with 8 microbatches, and hybrid 8-way TP x 8-way FSDP; if hybrid TP x FSDP did not beat both pure TP link saturation and small-microbatch PP bubbles, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **FSDP / ZeRO-3 (Fully-Sharded Data Parallelism)** | splitting across chips weights and weight-update copies across chips and gathering each layer just in time |
| **Megatron Tensor Parallelism (TP)** | splitting each layer's width across fast local chips at the cost of per-layer chatter |
| **Pipeline Parallelism (PP) & Bubble Fraction** | passing layers down a line of nodes with idle startup/flush bubbles of (P-1)/(M+P-1) |
| **Flexible Context Parallelism (Ring-CP)** | splitting long sequences around a ring and adapting group sizes to skewed document lengths |

- **Original Course Title:** 4D Parallel Training: Data Parallelism, FSDP, Tensor Parallelism & Pipeline Schedules
- **Pinned Primary Source:** `research/deep-surveys/parallel-training-dp-fsdp-tp-pp.md` (`sha256: pinned-in-course...`)
