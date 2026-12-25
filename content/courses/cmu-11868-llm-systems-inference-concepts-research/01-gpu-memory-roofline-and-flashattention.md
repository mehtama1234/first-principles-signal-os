# Deep Survey 01: AI chips Memory speed-vs-memory ceiling & IO-Aware FlashAttention

> **Core Limit:** Waiting and Moving Data  
> **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a computer chip finish a long reading task much faster when it repeats some math instead of saving every intermediate score?

An AI chip computes far faster than it can carry numbers from its large slow warehouse to its tiny fast workbench. Working on one small chunk at a time keeps every temporary score on the workbench and cuts warehouse trips by up to nine times. Repeating a little math on the workbench beats waiting on slow warehouse trips, unless the input is so short that every score already fits on the workbench.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** FlashAttention splits query, key, and value matrices into SRAM-sized tiles, rescales running softmax statistics online inside on-chip SRAM without writing the N-by-N score matrix to fast chip memory, and recomputes attention scores in SRAM during the backward pass instead of storing them in fast chip memory.

**Why that mechanism works:** Eliminating reads and writes of the N-by-N attention matrix between slow fast chip memory (~500 cycles, 1.5-3.35 TB/s) and fast on-chip SRAM (~5 cycles, ~19 TB/s) reduces fast chip memory byte movement from Omega(Nd + N^2) to O(N^2 d^2 M^-1) and keeps arithmetic units fed.

**Why this hits a hard limit (Waiting and Moving Data):** Modern AI chips stall on off-chip data movement rather than arithmetic throughput (naive FP32 matmul on A100 uses only 2.48% of peak FP32 math operations per second; FlashAttention backward does 13% more math operations per second yet cuts fast chip memory IO 9x and runtime 6x), so cutting fast chip memory trips removes the primary waiting bottleneck on long sequences.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Run attention on a very short sequence where the entire N-by-N score matrix already fits inside on-chip SRAM/squared-distance, or on a hypothetical chip whose fast chip memory bandwidth exceeds compute demand (ridge point below 1 math operations per second/byte); if recomputation and tiling still beat standard unfused attention in wall-clock time there, the fast chip memory-movement explanation is wrong.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Arithmetic Intensity & Roofline Model** | ratio of math work done on the workbench per byte carried from the warehouse |
| **HBM vs. On-Chip SRAM** | the large slow warehouse (~500 cycles) versus the tiny fast workbench (~5 cycles) |
| **IO-Aware Tiling & Online Softmax Rescaling** | working chunk by chunk on the workbench while adjusting the running score totals |
| **FlashAttention-3 (WGMMA, TMA, Pingpong & Persistent Kernels)** | overlapping warehouse deliveries, matrix math, and slow exponential steps on Hopper AI chips |

- **Original Course Title:** Deep Survey 01: GPU Memory Roofline & IO-Aware FlashAttention
- **Pinned Primary Source:** `research/deep-surveys/01-gpu-memory-roofline-and-flashattention.md` (`sha256: pinned-in-course...`)
