# Repeating Math Beats Waiting on Slow Chip Memory

> **Core Limit:** Waiting and Moving Data · **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Doing More Math Make an AI Chip Finish Six Times Faster?

An AI chip multiplies numbers hundreds of times faster than its memory wires can deliver them. Most of the time, the math circuits sit completely idle, waiting for numbers to arrive from the chip's large main memory.

When a program saves every temporary comparison score to main memory and reads it back later, those slow memory trips dominate the clock. Splitting the input into small blocks that stay inside the tiny, ultra-fast memory right next to the math circuits eliminates those round trips. Even if the chip repeats 13% more arithmetic later instead of storing old scores, total elapsed time drops by 6× because moving data—not doing math—is the real slowdown.

## Why Saving Every Pairwise Score Starves the Math Circuits

Modern AI chips have a steep gap between computing speed and memory speed. Right next to the math circuits sits tiny on-chip memory that answers in roughly 5 clock cycles and moves data at roughly 19 terabytes per second across the chip, but holds only about 20 megabytes. Further away sits the large main chip memory (80 gigabytes on an A100 or H100), which takes roughly 500 clock cycles to answer and moves data at only 1.5 to 3.35 terabytes per second.

When a naive table-multiply program reads two numbers from main memory (8 bytes) just to do one multiply and one add (2 math steps), it only reaches 483.75 billion math steps per second—just 2.48% of the chip's standard floating-point ceiling. The remaining 97.5% of the chip's math hardware sits idle.

Standard word-comparison layers hit this exact wall. To compare every word in a long text of length $N$ against every other word, standard implementations write the full $N \times N$ table of comparison scores out to slow main memory, read it back to rescale the weights, write it out again, and save the entire table for the learning pass. As text grows to thousands of words, that quadratic $N \times N$ traffic clogs the memory wires completely. Methods that cut math steps without cutting those main-memory trips fail to speed up real wall-clock time.

## Why Block-by-Block Rescaling and Recomputation Remove the Memory Wall

The fix directly attacks the fundamental limit of **Waiting and Moving Data**:

1. **Stream small blocks into fast on-chip memory:** Instead of building the whole $N \times N$ score table in main memory, the chip loads one small slice of words into its tiny fast on-chip memory, computes all local comparison scores there, and never writes the $N \times N$ table to main memory at all.
2. **Rescale running totals on the fly:** Because each word's weights depend on the largest score and total sum across the whole row, the chip keeps two tiny running numbers per row—the current maximum and the current sum. Whenever a new block arrives, the chip rescales the partial answer by the ratio of old-to-new totals before adding the new block's share. The final answer is mathematically exact, with zero approximation.
3. **Recompute scores instead of storing them:** For the backward learning pass, the chip saves only the final output and those tiny per-row totals—not the $N \times N$ table. When it needs the scores again, it reloads the small input blocks and recomputes them inside fast on-chip memory.

In measured backward-pass tests from the course, this trade-off performs **13% more arithmetic** (75.2 billion vs. 66.6 billion math steps), yet cuts main-memory reads and writes by **9×** (from 40.3 gigabytes down to 4.4 gigabytes) and slashes wall-clock time by **6×** (from 41.7 milliseconds down to 7.3 milliseconds). Across full models, it cuts memory use by 10× to 20× and delivers 2× to 4× real speedups (up to 7.6× on long word-comparison layers), making 16,000- to 64,000-word contexts practical.

On newer chips (Hopper and Blackwell), raw math speed tripled (624 to 1,979 trillion half-precision math steps per second) while main memory wire speed grew only 1.6× (2.0 to 3.35 terabytes per second), dropping utilization from 70% down to 35–40%. Newer block-by-block designs recover speed by overlapping asynchronous memory copies, table math, and slower exponential units (lifting H100 work rate from 580 to 700 trillion math steps per second) and by rotating input values before low-precision rounding to cut rounding error by 2.6×.

## Where Block-by-Block Recomputation Stops Working — and How to Disprove It

This speedup depends on one answer-changing condition: **off-chip memory traffic must be slower than on-chip arithmetic.**

- **Single-word generation:** When an AI writes one new word at a time, it must still read every saved past word's data from main memory once per step. Splitting into blocks cannot turn single-word reading into a math-heavy step.
- **Very short inputs:** If the text is so short that the entire $N \times N$ score table already fits inside fast on-chip memory, splitting and recomputing only adds extra math without saving any slow memory trips.

**How to disprove this explanation:** Run the block-by-block recomputing method against standard unfused code on a very short text whose full score table fits inside on-chip memory, or on hardware whose main-memory wire speed exceeds its math rate. If recomputing still beats standard code in wall-clock time there, the memory-movement explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **Roofline Model & Arithmetic Intensity** | Comparing how many math operations a chip does per byte moved from main memory against the chip's peak math rate and wire speed. |
| **GPU, SMs, Tensor Cores & FLOPs** | Specialized AI chip, its parallel compute cores, dedicated matrix-multiply units, and floating-point math operations per second. |
| **HBM vs. On-Chip SRAM** | Large, slower main chip memory (~500 cycles, 1.5–3.35 TB/s) versus tiny, ultra-fast memory next to the math units (~5 cycles, ~19 TB/s). |
| **FlashAttention (IO-Aware Tiling & Online Softmax Rescaling)** | Computing exact attention block-by-block inside SRAM while updating running row maxima and sums so the $N \times N$ matrix never touches HBM. |
| **Backward Recomputation** | Saving only outputs and per-row softmax stats, then recomputing attention scores in SRAM during backprop instead of storing them in HBM. |
| **FlashAttention-3 (WGMMA, TMA, Pingpong, Persistent Kernels, FP8 Hadamard)** | Hopper/Blackwell scheduling that overlaps async memory copies, matrix math, and `MUFU.EX2` exponentials, plus random orthogonal rotation to cut FP8 quantization error by 2.6×. |

- **Pinned Source:** `cmu-11868-llm-systems-inference-concepts-research/research/deep-surveys/01-gpu-memory-roofline-and-flashattention.md`
- **Source SHA-256:** `00309dc9532dd3a9d62aca67acd5381204da6d4c34759c3f75e032bc31c163c6`
- **Verification Lab:** `cmu-11868-llm-systems-inference-concepts-research/labs/lab01_gpu_roofline_flashattention.py`
