# Sharded Matrix Multiplications & Collective Communication Primitives

> **Core Limit:** Waiting and Moving Data  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does splitting a distributed matrix multiplication along one dimension require zero network chatter while splitting the shared summing dimension forces every chip to merge partial answers?

When you cut a table multiplication along an outer edge, each chip finishes its own slice completely with zero network chatter. When you cut along the shared summing edge, every chip only holds a partial sum and must merge answers across the network. Splitting AllReduce into ReduceScatter plus AllGather cuts wasted copies, unless number grids are too tiny and link latency dominates.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Named number grids splitting across chips classifies every distributed matmul by contracting (shared) vs. non-contracting (outer) axes and decomposes AllReduce into ReduceScatter + AllGather.

**Why that mechanism works:** Tracking which axis is sharded tells engineers and compilers whether a matmul needs zero communication, one AllGather (~S/W), or a contracting-axis ReduceScatter/AllReduce (~S/W or ~2S/W), eliminating accidental resharding traffic.

**Why this hits a hard limit (Waiting and Moving Data):** It minimizes collective bytes moved across interconnects so multi-chip matrix multiplies stay compute-bound at scale.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compute collective bytes transferred across 8 chips for A[I,J] @ B[J,K] under outer-axis splitting across chips (A[I_X,J] @ B[J,K]), contracting-axis ReduceScatter, and contracting-axis AllReduce; if AllReduce did not transfer ~2x the bytes of ReduceScatter and outer splitting across chips did not transfer 0 bytes, the sharded-matmul rules would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Contracting vs. Non-Contracting Axis** | the shared summing edge that forces a merge versus the independent outer edge |
| **AllGather (AG) & ReduceScatter (RS)** | collecting all slices onto every chip versus merging partial sums into distinct slices |
| **AllReduce (AR = RS + AG)** | merging partial sums and sharing the full total with every chip at 2x the byte cost |
| **AllToAll (A2A)** | trading slices across chips to switch which axis is sharded (used in split-expert routing) |

- **Original Course Title:** Sharded Matrix Multiplications & Collective Communication Primitives
- **Pinned Primary Source:** `research/deep-surveys/sharded-matmuls-and-collectives.md` (`sha256: pinned-in-course...`)
