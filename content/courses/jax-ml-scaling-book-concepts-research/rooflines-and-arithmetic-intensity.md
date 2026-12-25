# Rooflines, Arithmetic Intensity & Compute-vs-Memory Bounds

> **Core Limit:** Waiting and Moving Data  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does upgrading to a faster math chip leave runtime unchanged until enough items reuse the same loaded weights?

A chip can only multiply numbers as fast as a delivery truck hauls weight crates from memory into the factory. With a tiny batch, the factory finishes early and sits idle waiting on the next crate, so a faster factory gives zero speedup. Once batch reuse passes the hardware threshold, math time beats hauling time and faster chips pay off.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** speed-vs-memory ceiling modeling compares arithmetic intensity (math operations per second per byte moved) against the hardware ridge point (peak math operations per second/s divided by memory bandwidth bytes/s).

**Why that mechanism works:** Computing math operations per second/byte directly reveals whether an operation is waiting on fast chip memory byte transfers (intensity below the ridge point, ~240 tokens for BF16 matmuls) or saturating matrix-multiply units, guiding whether to raise batch size, quantize weights, or fuse kernels.

**Why this hits a hard limit (Waiting and Moving Data):** It prevents wasted hardware upgrades and targets the true waiting/movement bottleneck before writing optimization code.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Sweep batch size from 1 to 1024 on a BF16 (B, 4096) x (4096, 4096) matmul under fixed peak TFLOPs and fast chip memory bandwidth (ridge point ~287); if step latency grew linearly with B for B << 287 instead of staying flat at the fast chip memory-read floor until crossing the ridge point, the speed-vs-memory ceiling explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Arithmetic Intensity (FLOPs/byte)** | how much factory math reuses each byte hauled off the memory truck |
| **Hardware Ridge Point (Critical Batch Size)** | the reuse threshold where memory hauling time equals factory math time |
| **Memory-Bandwidth Bound vs. Compute Bound** | waiting on the delivery truck versus running the factory at full speed |
| **Kernel Fusion** | doing multiple steps inside the factory before shipping crates back to memory |

- **Original Course Title:** Rooflines, Arithmetic Intensity & Compute-vs-Memory Bounds
- **Pinned Primary Source:** `research/deep-surveys/rooflines-and-arithmetic-intensity.md` (`sha256: pinned-in-course...`)
