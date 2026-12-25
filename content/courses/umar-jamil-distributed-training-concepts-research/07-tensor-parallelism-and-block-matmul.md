# Deep Survey 07: Splitting Individual Matrix Multiplies Across AI chips

> **Core Limit:** Waiting and Moving Data  
> **Course:** `umar-jamil-distributed-training-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can two calculators split a giant two-step table multiplication so they only need to combine their totals once at the end instead of after every step?

Split the first table by columns so each worker builds half of the middle result independently, then split the second table by rows so each worker finishes a partial total. They only wait to sum those partial totals once after the second step. If the link between workers is slow, that single wait per layer still stalls the whole run.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Pairs a column-parallel first linear layer (Shard(0) on weights) with a row-parallel second linear layer (Shard(1) on weights), and keeps norms and mismatch errors sequence-sharded (Shard(1)) via AllGather and ReduceScatter.

**Why that mechanism works:** Column-parallel outputs already align with the row-parallel input dimension, so intermediate non-linearities (SiLU, attention heads) run locally with zero cross-AI chips communication until the final Partial sum.

**Why this hits a hard limit (Waiting and Moving Data):** Minimizes synchronous cross-AI chips data movement per transformer block to one AllGather and one ReduceScatter (one AllReduce equivalent) while also eliminating duplicated norm/mismatch errors activations.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If you place number grids Parallelism across slow inter-node InfiniBand links instead of intra-node NVLink, step latency will spike because every single layer waits on synchronous AllGather and ReduceScatter collectives.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Column-Parallel Linear (Shard(0))** | split weights by output columns so each worker computes independent middle slices |
| **Row-Parallel Linear (Shard(1))** | split weights by input rows so each worker produces a partial total to be summed |
| **Sequence Parallelism** | keep norm and mismatch errors activations split along tokens so no worker duplicates them |
| **DTensor (Shard / Replicate / Partial)** | PyTorch distributed number grids tracking whether each dimension is split, copied, or awaiting a sum |

- **Original Course Title:** Deep Survey 07: Splitting Individual Matrix Multiplies Across GPUs (Tensor Parallelism)
- **Pinned Primary Source:** `raw-material/torchfeather/minimal_examples/tp_attention.py` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_tensor_parallelism_and_block_matmul.py`
