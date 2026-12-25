# Deep Survey 05: Distributed KV Cache Pools — Mooncake and LMCache

> **Core Limit:** Waiting and Moving Data  
> **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? When many people ask questions about the same long book, should a team re-read the whole book each time or fetch saved notes from a shared shelf?

Reading a long book again from page one takes far more work than pulling saved notes from a shared shelf. Keeping those notes across cheaper rooms lets every worker reuse them instead of starting over. This choice only saves time when the trip to fetch the notes is shorter than the wait to re-read the book.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Mooncake and LMCache move saved prompt notes (saved prompt memory number grids) out of isolated per-AI chips memory into a shared multi-tier pool across CPU RAM, SSD, and remote nodes linked by zero-copy RDMA and optional selective blending or compression.

**Why that mechanism works:** When a new request shares a prompt prefix or retrieved document chunk, the worker pulls the saved intermediate states over high-bandwidth links instead of repeating quadratic prompt-reading matrix multiplications from scratch.

**Why this hits a hard limit (Waiting and Moving Data):** A single AI chips generates terabytes of KV state per day and cannot keep active contexts in local VRAM alone; pooling across cheaper memory tiers removes redundant prompt-reading compute as long as network movement stays faster than recomputation.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If effective transfer bandwidth drops below the KV bytes-per-token divided by local prompt-reading time per token—or if prompt reuse falls below the storage break-even hit rate (~1.06% in the LMCache cost model)—fetching remote saved prompt memory will be slower or costlier than local recomputation.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Distributed KV Cache Pool (Mooncake Store / LMCacheMP)** | shared shelf across CPU RAM, SSD, and remote nodes holding saved prompt notes |
| **Zero-Copy Multi-NIC RDMA Transfer** | fast direct trip moving saved notes between nodes without extra memory copies |
| **CacheBlend (Selective KV Recomputation)** | updating a small slice of saved notes so two separately cached documents still cross-reference each other |
| **CacheGen (In-Line KV Compression)** | packing saved notes into a smaller binary stream so the trip over the network takes less time |

- **Original Course Title:** Deep Survey 05: Distributed KV Cache Pools — Mooncake and LMCache
- **Pinned Primary Source:** `raw-material/auto-ingested/llmsys-28-mooncake-ktransformer-1243bfbecbb0c3610bf95eac030acb2a.txt` (`sha256: pinned-in-course...`)
