# Deep Survey: Asymmetric Hardware Scaling, Kernel Pipelining & Cross-Vendor AI chips Kernels

> **Core Limit:** Waiting and Moving Data  
> **Course:** `mlsys-2026-systems-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does doubling a chip's main multiply engines leave an attention step waiting unless slower helper steps and chip-to-chip links are reshaped too?

A fast assembly line only moves as fast as its slowest station. When main multiply units double in speed, slower helper units and cable links become the new bottleneck. Workers on the main line sit in a wait unless you shift helper work onto idle lanes and overlap travel with math. This changes if the workload is small enough that the helper station and cable links never fall behind.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** FlashAttention-4 offloads part of softmax exp2 from Blackwell MUFU units onto idle FMA units via Cody-Waite range reduction and Horner polynomials with TMEM pipelining, while HipKittens and ParallelKittens expose explicit tile and intra- vs inter-SM overlap primitives.

**Why that mechanism works:** Splitting exponential math onto unused FMA lanes removes the MUFU stall between matrix multiplies, and choosing intra-SM vs inter-SM overlap per collective avoids both idle SMs and shared-SM contention.

**Why this hits a hard limit (Waiting and Moving Data):** Eliminates idle number grids Core wait cycles caused by asymmetric scaling between matrix-multiply throughput, non-matmul functional units, and inter-AI chips links, reaching 1,605 TFLOPs/s on B200 (71% utilization).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If an accelerator scaled MUFU exponential throughput, shared-memory bandwidth, and NVLink bandwidth linearly with number grids Core math operations per second, software FMA exp2 emulation and inter-SM overlap partitioning would yield zero wall-clock speedup.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Asymmetric Hardware Scaling** | main multiply engines speeding up faster than helper units and cables |
| **MUFU Software exp2 Emulation (FlashAttention-4)** | borrowing idle general math lanes to share exponential helper work |
| **Intra-SM vs Inter-SM Overlap (ParallelKittens)** | sharing each worker vs dedicating separate workers to move data between chips |
| **Tile Primitives (HipKittens / ThunderKittens)** | small reusable data-block building blocks that map cleanly onto both NVIDIA and AMD chips |

- **Original Course Title:** Deep Survey: Asymmetric Hardware Scaling, Kernel Pipelining & Cross-Vendor GPU Kernels
- **Pinned Primary Source:** `research/deep-surveys/asymmetric-hardware-attention-kernels.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_asymmetric_hardware_attention_kernels.py`
