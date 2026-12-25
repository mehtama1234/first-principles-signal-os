# Deep Survey 08: NVIDIA Dynamo and speed targets on-time completed work Economics

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a busy factory ship more total boxes per hour yet lose money because too many deliveries arrive late?

Tracking only the raw count of finished orders hides how many arrived too late to keep a customer promise. When heavy setup jobs share the same machines as steady delivery jobs, the delays pile up and ruin the real cost per on-time order. A smart serving fleet must split those two kinds of work and scale each pool to protect the latency promise.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** NVIDIA Dynamo replaces raw-throughput co-located serving with an SLA-driven split-pool control plane combining separate prompt-reading and word-by-word writing AI chips pools, KV-aware routing, an online ARIMA/Prophet Planner, offline AIConfigurator, and tiered NIXL saved-memory handoff.

**Why that mechanism works:** Separating compute-bound prompt-reading from memory-bandwidth-bound word-by-word writing removes cross-phase interference and lets each pool run its own parallelism and replica count, while KV-aware routing sends requests to workers that already hold matching prefix caches.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** Optimizing raw throughput as a proxy for serving cost breaks down whenever large batches violate time to first word or time per word deadlines; measuring and scheduling directly for speed targets on-time completed work aligns AI chips spend with billable on-time requests.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If all requests have no latency deadline (such as offline batch post-training) or if prompts are so short that prompt-reading never stalls word-by-word writing, co-located serving matches or beats split-pool serving on $/M tokens without incurring saved-memory handoff overhead.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Goodput (SLO-Compliant Throughput)** | count of requests per second that actually keep both latency promises |
| **TTFT & TPOT Service Level Objectives (SLOs)** | strict time promises for the first word and for the steady pace of each following word |
| **Prefill/Decode Disaggregation (NVIDIA Dynamo)** | splitting heavy prompt reading and steady word generation onto separate AI chips pools |
| **KV-Aware Routing & Online Planner** | sending requests to workers that already hold matching notes while resizing pools as traffic shifts |

- **Original Course Title:** Deep Survey 08: NVIDIA Dynamo and SLO Goodput Economics
- **Pinned Primary Source:** `raw-material/auto-ingested/llmsys-26-dynamo-vikram-mailthody-0ddbeb69382d5c168b6d4636a82185.txt` (`sha256: pinned-in-course...`)
