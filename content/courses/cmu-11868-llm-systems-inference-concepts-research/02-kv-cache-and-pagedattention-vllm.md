# Deep Survey 02: KV Cache Memory Pressure & PagedAttention / vLLM

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does an AI server reject new users for lack of memory when sixty to eighty percent of its reserved memory holds nothing?

Old servers reserve one giant unbroken notebook for every user's maximum possible reply, leaving most slots empty when replies end early. Splitting memory into small fixed pages tracked by a binder lets the server hand out pages only as words appear and share identical opening pages across replies. That removes wasted space and fits far more users at once, unless every reply has the exact same known length with nothing to share.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** PagedAttention partitions each request's saved prompt memory into fixed-size logical KV blocks mapped through a per-request block table to non-contiguous physical fast chip memory blocks allocated on demand, with reference-counted Copy-on-Write sharing across sequences.

**Why that mechanism works:** On-demand fixed-block allocation eliminates external fragmentation completely and limits internal fragmentation to at most one partially filled final block per sequence (< block_size tokens), reclaiming the 60-80% of KV memory wasted by contiguous max-length pre-allocation.

**Why this hits a hard limit (Hard Physical Boundary Law):** AI chips fast chip memory capacity is a hard physical wall (e.g., only ~12 GB remains for saved prompt memory on an A100-40GB serving a 13B model, and sparse split-expert models need 32-48x larger batches to saturate experts), so reclaiming wasted KV slots multiplies feasible batch size and throughput per AI chips.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Serve a workload where every request has an identical, known-ahead-of-time output length and zero shared prompts; if paged allocation still increases batch capacity or throughput over contiguous allocation despite its 5-10% block-table kernel indirection cost, the fragmentation explanation is wrong.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **KV Cache Internal & External Fragmentation** | empty reserved slots inside a pre-allocated notebook and unusable gaps between notebooks |
| **PagedAttention & Block Table** | splitting saved token states into fixed pages tracked by a compact binder |
| **Copy-on-Write KV Block Sharing** | multiple replies sharing the same physical opening pages until their text diverges |
| **Asynchronous Scheduling & Piecewise CUDA Graphs** | preparing the next step on CPU while AI chips runs and recording static layers to remove Python launch stalls |

- **Original Course Title:** Deep Survey 02: KV Cache Memory Pressure & PagedAttention / vLLM
- **Pinned Primary Source:** `research/deep-surveys/02-kv-cache-and-pagedattention-vllm.md` (`sha256: pinned-in-course...`)
