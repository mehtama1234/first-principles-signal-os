# Deep Survey: 4D/5D Distributed Training — DP, FSDP, number grids & Pipeline Parallelism

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `google-deepmind-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a team layout that ran smoothly on one cluster crash out of memory or stall on another?

Splitting work across desks saves space in each worker's folders, yet adds handoffs between them. Push one way of splitting too far and workers sit idle waiting on messages or run past desk limits. When you balance all splits inside every room limit together, however, the whole floor stays busy.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Solve the coupled feasibility inequalities across Data, Fully-Sharded Data, number grids, and Pipeline parallelism simultaneously instead of tuning one axis in isolation.

**Why that mechanism works:** Sizing FSDP above the per-chip token speed-vs-memory ceiling, capping TP inside fast intra-node links, and giving PP enough micro-batches keeps fast chip memory usage under capacity while preventing any single collective from exceeding layer compute.

**Why this hits a hard limit (Hard Physical Boundary Law):** It places the training layout inside the feasible operating region defined by memory capacity, global batch size, and link bandwidth boundaries.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If doubling FSDP splits across chips past the point where per-chip tokens drop below the hardware communication critical batch size maintains constant step-time scaling with no drop in MFU, then the coupled speed-vs-memory ceiling boundary is not binding.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **FSDP Critical Batch Size** | the minimum tokens per desk needed to hide folder handoffs |
| **Pipeline Bubble Fraction** | the share of time desks sit idle while the first and last orders drain |
| **5D Parallelism Feasible Region** | the narrow zone where memory, handoff speed, and batch limits all hold at once |

- **Original Course Title:** Deep Survey: 4D/5D Distributed Training — DP, FSDP, Tensor & Pipeline Parallelism
- **Pinned Primary Source:** `research/deep-surveys/distributed-training-parallelism-tradeoffs.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab05_distributed_training_parallelism_tradeoffs.py`
