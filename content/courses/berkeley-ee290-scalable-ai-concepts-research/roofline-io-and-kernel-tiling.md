# Deep Survey 01: speed-vs-memory ceiling Ceilings, FlashAttention Tiling & SonicMoE IO Optimization

> **Core Limit:** Waiting and Moving Data  
> **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a fast chip sit mostly idle even when you shrink the total math work?

A fast chip finishes math far quicker than it can carry numbers down the hallway to its workbench. If you break work into small chunks that stay on the workbench and trim empty padding, you cut wasted trips. This stops helping once the hallway is no longer crowded and the workbench itself is already full.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** FlashAttention tiles attention blocks inside fast on-chip SRAM with online softmax, while SonicMoE overlaps fast chip memory memory transfers with compute and rounds routed split-expert token groups to hardware tile sizes.

**Why that mechanism works:** Keeping intermediate score matrices inside on-chip SRAM eliminates multi-gigabyte round-trips to off-chip fast chip memory, and rounding expert token counts removes zero-padded empty rows from grouped matrix multiplies.

**Why this hits a hard limit (Waiting and Moving Data):** Removes the waiting_or_movement wall where number grids Cores stall idle waiting for off-chip fast chip memory bytes to arrive.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a kernel already has arithmetic intensity far above the AI chips speed-vs-memory ceiling ridge point (such as a large 4096x4096 dense matrix multiply) or if off-chip fast chip memory bandwidth matched SRAM bandwidth, SRAM tiling and IO overlap would deliver near-zero wall-clock speedup.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Roofline Ridge Point** | the exact ratio of math to hallway bytes where the workbench stops waiting on the hallway |
| **FlashAttention SRAM Tiling** | splitting tables into small workbench chunks so huge intermediates never cross the hallway |
| **SonicMoE Tile-Aware Token Rounding** | snapping uneven expert groups to clean chunk sizes to eliminate empty padding |

- **Original Course Title:** Deep Survey 01: Roofline Ceilings, FlashAttention Tiling & SonicMoE IO Optimization
- **Pinned Primary Source:** `research/deep-surveys/roofline-io-and-kernel-tiling.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_roofline_io_and_kernel_tiling.py`
