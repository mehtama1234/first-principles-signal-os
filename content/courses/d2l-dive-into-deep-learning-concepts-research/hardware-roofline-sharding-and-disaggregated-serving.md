# AI chips speed-vs-memory ceiling, Distributed State splitting across chips & split-pool prompt-reading-word-by-word writing Serving

> **Core Limit:** Waiting and Moving Data  
> **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does putting long prompt reading and word-by-word reply writing on the same chip stall everyone's replies unless you split them onto separate pools?

Reading a long prompt is heavy batch prep, while writing one word at a time is quick plating that waits on memory fetches. Sharing one kitchen lets a big prep order freeze the entire plating queue. Splitting prep and plating onto separate rooms speeds up service, provided the handoff between rooms stays fast.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** split-pool serving (DistServe) places compute-bound prompt-reading and memory-bandwidth-bound word-by-word writing on separate AI chips pools with phase-specific parallelism, while training splits across chips weight-update states across AI chips.

**Why that mechanism works:** Separating prompt-reading from word-by-word writing stops long-prompt compute bursts from stalling memory-bound word-by-word writing batches, lets each pool pick its own parallelism plan for time to first word or time per word targets, and keeps fast chip memory utilization high without phase interference.

**Why this hits a hard limit (Waiting and Moving Data):** It removes the cross-phase queueing and memory-movement bottleneck, letting DistServe handle up to 7.4x more requests or 12.6x tighter speed targets (>90% compliant, arXiv:2401.09670).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Simulate mixed prompt-reading and word-by-word writing traffic under joint time to first word and time per word speed targets, comparing shared on the same chips batching against split-pool pools with explicit saved-memory handoff time; if splitting into separate pools did not cut tail time per word stalls and lift speed targets-compliant on-time completed work when saved-memory handoff is faster than shared on the same chips interference, this mechanism would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Roofline Arithmetic Intensity** | how much math happens per byte hauled between memory and compute cores |
| **Prefill-Decode Disaggregation (DistServe)** | splitting heavy prompt prep and word-by-word plating onto separate AI chips pools |
| **TTFT / TPOT SLO Goodput** | rate of user requests meeting both first-word wait and steady typing-speed promises |
| **ZeRO / FSDP State Sharding** | splitting training weights and weight-update tables across AI chips instead of duplicating them |

- **Original Course Title:** GPU Roofline, Distributed State Sharding & Disaggregated Prefill-Decode Serving
- **Pinned Primary Source:** `research/deep-surveys/hardware-roofline-sharding-and-disaggregated-serving.md` (`sha256: pinned-in-course...`)
