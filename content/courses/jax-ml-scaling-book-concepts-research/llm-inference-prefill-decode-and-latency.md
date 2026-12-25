# large text AI live answering Physics: prompt-reading vs. word-by-word writing, Batch-Size Knee & Speculative/split-pool Serving

> **Core Limit:** Waiting and Moving Data  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does checking five drafted words in parallel cost nearly the same step time as generating one word during low-batch serving?

Writing one word at a time drags the entire model off the memory shelf while leaving almost all math cores spare. Because hauling the model dominates step time, you can run a small burst of five guessed words through one check pass for almost free. Speculative guessing speeds up replies dramatically, unless huge user batches have already filled the spare math cores.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Speculative decoding (e.g., EAGLE-3, arXiv:2503.01840) pairs a tiny draft head with parallel target verification, while split-pool serving (DistServe, arXiv:2401.09670) separates compute-bound prompt-reading from bandwidth-bound word-by-word writing.

**Why that mechanism works:** During low-batch word-by-word writing, arithmetic intensity sits far below the ~240-token ridge point, so verifying K drafted tokens in one pass reuses the exact same fast chip memory weight read with spare number grids-core cycles—cutting ms per accepted token up to 6.5x in EAGLE-3—while splitting into separate pools stops prompt-reading bursts from stalling word-by-word writing steps.

**Why this hits a hard limit (Waiting and Moving Data):** It breaks the serial memory-bandwidth wall of autoregressive decoding without changing the target model's exact output distribution.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compute step time and ms per accepted token for a 70B BF16 model at batch=1 comparing 1-token autoregressive word-by-word writing versus 5-token parallel verification (average 3.5 accepted tokens) on 3.35 TB/s fast chip memory; if verifying 5 tokens did not stay memory-bandwidth-bound and cut ms/token by >3x, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Speculative Decoding (EAGLE-3)** | proposing cheap token guesses and running one parallel target check using spare math |
| **Exact Rejection Sampling Verification** | accepting matching guessed tokens so final answers keep the target model's exact distribution |
| **Throughput-Latency Pareto Frontier (TTFT / TPOT)** | the best trade-off between fast per-user replies and high total users per chip |
| **Weight-Sharded Decode & Quantization** | splitting or shrinking model weights so shelf reads finish faster per token |

- **Original Course Title:** LLM Inference Physics: Prefill vs. Decode, Batch-Size Knee & Speculative/Disaggregated Serving
- **Pinned Primary Source:** `research/deep-surveys/llm-inference-prefill-decode-and-latency.md` (`sha256: pinned-in-course...`)
