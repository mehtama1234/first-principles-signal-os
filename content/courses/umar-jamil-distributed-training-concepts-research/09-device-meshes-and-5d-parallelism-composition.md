# Deep Survey 09: Combining All Five Splitting Methods on One AI chips Cluster

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `umar-jamil-distributed-training-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a team of workers split a huge job along five different directions at once without leaving anyone idle or mismatching their shared notes?

You arrange all workers on a single grid so each direction uses the right speed of wire. Fast local links carry heavy slice chatter, while slow outer links carry rare summary notes. This works only if every worker count and task size divides cleanly to match the grid.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** ParallelDims builds one flat world grid and unflatten-maps it into four synchronized multi-dimensional DeviceMesh views (dataloading, loss, dense, and sparse) with strict divisibility checks.

**Why that mechanism works:** Each collective operation stays on its own non-overlapping axis, placing heavy number grids-slice traffic on fast intra-node links and rare gradient or stage handoffs on slower inter-node links while sharing ranks safely.

**Why this hits a hard limit (Hard Physical Boundary Law):** Removes the boundary constraint where mismatched group sizes, ragged sequence splits, or cross-node number grids collectives stall or crash multi-AI chips runs.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If placing number grids parallelism across slow inter-node links or using a sequence length not divisible by tp * 2 * cp ran at the same speed without shape or collective errors, topology alignment and divisibility boundaries would not matter.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **DeviceMesh (ParallelDims)** | The coordinate grid mapping physical ranks onto non-overlapping parallelism axes. |
| **5D Parallelism (PP, DP_replicate, DP_shard/FSDP, CP, TP + EP/ETP)** | Splitting layers, batches, weights, sequences, and experts simultaneously along five axes. |
| **seq_len_divisor (tp * 2 * cp)** | The exact match requirement preventing ragged token slices across sequence and context parallel ranks. |

- **Original Course Title:** Deep Survey 09: Combining All Five Splitting Methods on One GPU Cluster (Device Meshes)
- **Pinned Primary Source:** `raw-material/torchfeather/torchfeather/distributed/parallel_dims.py` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab09_device_meshes_and_5d_parallelism_composition.py`
