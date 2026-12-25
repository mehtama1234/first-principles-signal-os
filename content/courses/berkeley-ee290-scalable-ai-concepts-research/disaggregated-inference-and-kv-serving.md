# Deep Survey 06: split-pool prompt-reading-word-by-word writing Serving & KV-Cache Scheduling

> **Core Limit:** Waiting and Moving Data  
> **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can one user pasting a huge document cause slow, jerky replies for every other user on the same server?

Reading a long prompt uses heavy parallel math, while typing replies one word at a time waits on memory speed. Putting both jobs in one shared lane lets one huge reading burst freeze every typing stream, unless you split them into separate lanes with a fast handoff. Even with split lanes, a slow front-desk clerk scheduling requests on one CPU core can still starve the whole cluster.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** split-pool serving (NVIDIA Dynamo 1.0) separates compute-bound prompt-reading workers from memory-bandwidth-bound word-by-word writing workers with RDMA saved prompt memory transfer, alongside PagedAttention (vLLM) and RadixAttention prefix trees (SGLang).

**Why that mechanism works:** Dedicated prompt-reading pools absorb long-prompt bursts without preempting active word-by-word writing steps, while RDMA transfers the computed saved prompt memory faster than recomputing it and each pool picks its own optimal number grids Parallelism.

**Why this hits a hard limit (Waiting and Moving Data):** Removes the waiting_or_movement interference between mismatched compute-bound and memory-bound phases and exposes host-CPU scheduling stalls.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If all prompts are tiny (under 64 tokens) so prompt-reading finishes in under a millisecond—or if saved-memory handoff runs over slow 10G Ethernet where transfer takes longer than recomputing prompt-reading—splitting into separate pools adds transfer latency with no tail-latency benefit.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Prefill-Decode Disaggregation (NVIDIA Dynamo)** | splitting reading and typing into separate AI chips lanes linked by fast RDMA handoff |
| **PagedAttention & RadixAttention** | storing KV memory in non-contiguous pages and reusing shared prompt prefixes in a tree |
| **Host-CPU / GIL Router Bottleneck** | a single-core front-desk clerk starving fast AI chips under high request concurrency |

- **Original Course Title:** Deep Survey 06: Disaggregated Prefill-Decode Serving & KV-Cache Scheduling
- **Pinned Primary Source:** `research/deep-surveys/disaggregated-inference-and-kv-serving.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab06_disaggregated_inference_and_kv_serving.py`
