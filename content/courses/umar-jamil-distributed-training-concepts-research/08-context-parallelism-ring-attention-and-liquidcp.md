# Deep Survey 08: Splitting Long Texts Across AI chips

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `umar-jamil-distributed-training-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can multiple workers read a book that is too long for any single desk, without leaving early-chapter workers sitting idle?

Each worker holds one chapter of the book and passes notes around a ring while updating a running score. Because early chapters cannot peek at later chapters, workers holding early chapters finish fast and sit idle waiting at the ring. Splitting the work into balanced regions removes that idle wait when chapters have uneven rules.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Ring Attention splits across chips Q, K, V along the sequence dimension and rotates K, V blocks around a P-AI chips ring using online softmax rescaling; LiquidCP decouples fine-grained attention region tasks from rigid ring steps (MegaRing / MegaDCP).

**Why that mechanism works:** Online softmax lets each AI chips compute exact attention incrementally without materializing the full SxS matrix, while task decoupling balances causal triangles and variable-length batches across AI chips.

**Why this hits a hard limit (Hard Physical Boundary Law):** Breaks the single-AI chips sequence-length memory boundary and fixes the causal load-imbalance boundary where contiguous ring splits across chips leave early ranks idle.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If attention is bidirectional (no causal mask) on fixed-length sequences, contiguous Ring Attention already has equal work per rank and LiquidCP task decoupling will show negligible load-balance gain.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Ring Attention** | keep local queries stationary and pass key/value blocks around a circle using running softmax scores |
| **Online Softmax Rescaling** | updating the running max and sum as each new block arrives so partial scores stay exact |
| **DeepSpeed Ulysses** | all-to-all swap from sequence-split to head-split, bounded by the number of KV heads |
| **LiquidCP (MegaRing / MegaDCP)** | decoupling small attention region tasks from rigid ring steps to eliminate causal idle gaps |

- **Original Course Title:** Deep Survey 08: Splitting Long Texts Across GPUs (Context Parallelism, Ring Attention, and LiquidCP)
- **Pinned Primary Source:** `raw-material/frontier-sources/context-parallelism-ring-ulysses-liquidcp.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab08_context_parallelism_ring_attention_and_liquidcp.py`
