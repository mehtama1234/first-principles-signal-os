# Deep Survey 04: Sharing Gradients and Global Checks Across Multiple AI chips

> **Core Limit:** Missing or Mixed Information  
> **Course:** `umar-jamil-distributed-training-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can dozens of separate chips train one shared model and get the exact same update as a single giant chip?

Each chip sees only its own split of the data or layers, so no single chip knows the full update on its own. To learn, each chip must keep its forward answers until the backward pass, then share and sum its partial updates with the other chips. A final check across every group makes sure all chips agree on the same step size and random seeds. That equivalence breaks if even one group is left out of the sum.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Added non-overlapping DeviceMesh process groups (ParallelDims) with collective reductions (_dist_reduce), synchronized timeout barriers (set_pg_timeouts), and cross-mesh gradient norm clipping (clip_grad_norm_).

**Why that mechanism works:** Decomposing AllReduce into ReduceScatter + AllGather and reducing partial norms across pp_mesh and ep_params ensures every rank reconstructs exact global gradients and identical clipping scales without redundant traffic.

**Why this hits a hard limit (Missing or Mixed Information):** Each rank only holds local activations and partial gradients; missing cross-rank information causes divergent weights or wrong global gradient norms.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Skip the pp_mesh all_reduce inside clip_grad_norm_ across a 2-stage pipeline with unbalanced layer norms; if the resulting parameter updates match single-AI chips training, cross-mesh information exchange was unnecessary.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Reverse-Mode Autodiff** | computing parameter and input gradients backward using saved forward activations |
| **AllReduce (ReduceScatter + AllGather)** | summing partial vectors across P ranks and distributing the result in 2*(P-1)/P*M traffic |
| **DeviceMesh** | structured multi-dimensional grid mapping each parallelism axis to hardware process groups |

- **Original Course Title:** Deep Survey 04: Sharing Gradients and Global Checks Across Multiple GPUs
- **Pinned Primary Source:** `raw-material/torchfeather/torchfeather/distributed/utils.py` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_distributed_autograd_and_collectives.py`
