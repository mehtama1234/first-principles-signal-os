# Faster Math Circuits Stay Idle When Memory Wires Set the Pace

> **Core Limit:** Waiting and Moving Data · **Course:** `google-deepmind-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a chip with twice the math speed finish a small job in the exact same time as an older chip?

Every AI chip has two separate physical jobs: moving numbers out of memory and multiplying those numbers on its math circuits. The wall-clock time for a step is never faster than the slower of those two jobs. When a workload runs only a handful of words at once, the chip spends almost all its time hauling stored model weights across the memory wires.

Doubling the speed of the math circuits does not widen the memory wires. As long as memory delivery takes longer than multiplication, the extra math circuits sit empty waiting for the next batch of weights to arrive.

## Buying Faster Silicon Fails When Each Weight Is Used Only Once

Teams routinely buy newer AI chips based on peak math speed, then see less than 25 percent of that speed in live small-batch serving. The failure comes from how chip hardware has evolved: peak multiplication speed has grown far faster than memory wire bandwidth.

Consider multiplying a batch of input words by a large table of stored 16-bit weights. Each weight takes 2 bytes to carry from memory, and each word in the batch does 2 math operations against that weight. When the batch size is much smaller than the table width, reading the weights dominates memory traffic, so the ratio of math operations to bytes moved equals the batch size itself.

If a chip can perform 313 math operations in the time it takes to move 1 byte from memory, any batch smaller than 313 words leaves the math circuits starved. Even worse, simple element-by-element steps like scaling or adding perform only a few math operations per byte moved, so they stay stuck on memory wires unless combined into the same memory pass as neighboring work.

## Matching Batch Reuse and Weight Size to the Hardware Ratio Eliminates Idle Wait

To keep math circuits continuously fed, engineers must raise the number of math operations performed for every byte moved from memory until math time matches or exceeds memory transfer time. There are two direct levers:

1. **Bundle more words per weight load.** Increasing the batch size lets the chip reuse every loaded weight across more words before fetching the next weight table. On flagship 2025–2026 chips—which reach 2,307 to 2,500 trillion 16-bit math operations per second over 7.37 to 8.0 trillion bytes per second of memory bandwidth—the balance point sits at roughly 312 to 313 words per batch.
2. **Shrink stored weight bytes without raising peak math speed.** Moving both weights and math to 8-bit or 4-bit numbers cuts memory bytes by 2x or 4x, yet hardware peak math speed also jumps 2x or 4x (up to 4,614–5,000 trillion 8-bit operations per second, or 10,000 trillion 4-bit operations per second). That leaves the required batch size stuck near 312–313 words. Shrinking only the stored weights to 4-bit while keeping math at 16-bit genuinely cuts the balance-point batch size, because memory traffic drops while math speed stays fixed.

This directly addresses the physical limit of **Waiting and Moving Data**: once math time exceeds wire transfer time, memory wait disappears from the critical path.

## Where This Stops Working — and How to Disprove It

The clean balance-point formula assumes the chip perfectly overlaps memory fetches with multiplication. In practice, badly aligned matrix blocks, cache misses, or slow host command launches can push real speed below both the memory ceiling and the math ceiling.

**Disproof test:** Hold the model weights fixed in fast chip memory and increase the batch size from 16 words to 64 words while keeping everything else identical. If time per word fails to drop by roughly 3x to 4x in that small-batch regime, then memory wire bandwidth was not the active bottleneck.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Roofline Model | The speed ceiling set by the slower of memory transfer time and math execution time |
| Arithmetic Intensity ($\alpha$) | Math operations performed per byte moved from chip memory |
| Critical Arithmetic Intensity ($\alpha^*$) | Hardware peak FLOP/s divided by HBM bandwidth (the roofline ridge point) |
| Critical Batch Size ($B^*$) | Smallest token batch needed in BF16/FP8/FP4 to keep Matrix Multiply Units / Tensor Cores busy |
| HBM3e Bandwidth | Fast on-package memory wire speed (7.37 TB/s on TPU v7 Ironwood; 8.0 TB/s on NVIDIA GB200) |
| MXU / Tensor Cores vs. VPU | Matrix math circuits versus vector units for elementwise operations (LayerNorm, RMSNorm, softmax) |
| Weight-Only Quantization (W4A16) | Storing weights in 4-bit while running 16-bit math to cut HBM bytes without raising peak FLOP/s |

- **Primary Source:** `research/deep-surveys/roofline-arithmetic-intensity.md`
- **Source SHA-256:** `b67a37d686fc609e7b348005a382e7a22f3d97e3ac135282f7b6272c13baa92b`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab01_roofline_arithmetic_intensity.py`
