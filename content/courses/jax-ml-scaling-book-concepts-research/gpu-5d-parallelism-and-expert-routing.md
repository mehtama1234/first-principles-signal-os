# 5D Parallelism on AI chips Clusters: Combining DP, TP, PP, CP & split-expert Expert Parallelism

> **Core Limit:** Waiting and Moving Data  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does routing too many tokens to one popular expert stall every other AI chips in a synchronous sparse model step?

In a sparse model, each AI chips hosts a different specialist and a fast mailroom ships every token to its chosen specialist. If a sudden crowd floods one popular specialist, every other AI chips finishes early and must wait at the finish line. Keeping routing in balance prevents stalls, unless the crowd fits inside a single fast node.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** 5D parallelism adds Expert Parallelism (EP) via AllToAll dispatch/combine collectives paired with load-balancing penalties or auxiliary-loss-free bias routing (DeepSeek-V3).

**Why that mechanism works:** Keeping whole experts intact on separate AI chips preserves wide number grids Core matmuls while AllToAll routes only active tokens across fast intra-node NVLink lanes, and explicit load balancing prevents one overloaded AI chips from dictating the entire synchronous step time.

**Why this hits a hard limit (Waiting and Moving Data):** It removes the split-expert straggler and AllToAll dispatch bottleneck that otherwise erases the theoretical math operations per second savings of sparse models.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Simulate an 8-AI chips Expert Parallel layer routing 8,192 tokens under balanced load (1,024/AI chips) versus skewed load (one hot expert receiving 3,584 tokens); if synchronous step time tracked average tokens per AI chips rather than the hottest AI chips plus AllToAll transfer time, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Expert Parallelism (EP) & AllToAll** | placing specialists on separate AI chips and using a mailroom collective to route tokens |
| **5D Parallelism (DP + TP + PP + CP + EP)** | combining five splitting axes aligned to AI chips NVLink and InfiniBand link speeds |
| **Auxiliary-Loss-Free Load Balancing** | adjusting router biases to keep specialist crowds balanced without hurting language loss |
| **Straggler Barrier Latency** | total step wait dictated by the single most overloaded AI chips |

- **Original Course Title:** 5D Parallelism on GPU Clusters: Combining DP, TP, PP, CP & MoE Expert Parallelism
- **Pinned Primary Source:** `research/deep-surveys/gpu-5d-parallelism-and-expert-routing.md` (`sha256: pinned-in-course...`)
