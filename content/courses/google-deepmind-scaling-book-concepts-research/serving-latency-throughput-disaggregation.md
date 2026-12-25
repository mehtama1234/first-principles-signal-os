# Deep Survey: Serving Pareto Frontier — time to first word/time per word on-time completed work & prompt-reading-word-by-word writing splitting into separate pools

> **Core Limit:** Feedback and Delay  
> **Course:** `google-deepmind-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a single long prompt make replies stutter for every other user on the same server even when average load looks moderate?

When giant carts and one-item shoppers share a single checkout lane, one full cart blocks everyone behind it and causes long delays. Splitting giant carts into a bulk lane and quick items into an express lane lets both groups meet their promise. When the mix of shoppers swings wildly without moving cashiers, however, one lane backs up while the other sits empty.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Disaggregate compute-bound prompt-reading and bandwidth-bound word-by-word writing onto separate hardware pools with phase-specific parallelism and optimize on-time completed work (joint time to first word + time per word SLA compliance) instead of raw throughput.

**Why that mechanism works:** Isolating long prompt-reading bursts from active word-by-word writing loops prevents prompt processing from stalling per-token word-by-word writing steps and lets each pool pick its own optimal number grids-parallel and batch configuration.

**Why this hits a hard limit (Feedback and Delay):** It eliminates cross-phase queuing interference and tail-latency spikes in interactive user feedback loops.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If collocating 4K-token prefills with active word-by-word writing batches on the same AI chips pool achieves equal or higher on-time completed work at 500 ms time to first word and 50 ms time per word SLAs than a split-pool pool with matched total chips, then prompt-reading-word-by-word writing interference is not limiting on-time completed work.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **TTFT & TPOT** | wait for the first word versus steady gap between each generated word |
| **Goodput** | shoppers served who actually beat both wait-time promises |
| **Prefill-Decode Disaggregation** | separating bulk checkout lanes from express lanes and handing off the receipt |

- **Original Course Title:** Deep Survey: Serving Pareto Frontier — TTFT/TPOT Goodput & Prefill-Decode Disaggregation
- **Pinned Primary Source:** `research/deep-surveys/serving-latency-throughput-disaggregation.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_serving_latency_throughput_disaggregation.py`
