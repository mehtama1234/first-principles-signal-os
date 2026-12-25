# Faster Math Chips Give Zero Speedup Below the Weight-Reuse Threshold

> **Core Limit:** Waiting and Moving Data · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does upgrading to a faster math chip leave total run time unchanged until enough items reuse the same loaded weights?

Every operation on an AI chip runs against three physical limits: how fast the chip multiplies numbers, how fast memory wires deliver bytes from main chip memory, and how many total bytes that memory can hold. For any job doing a fixed amount of math while moving a fixed number of bytes, total run time can never beat the slower of math time and memory transfer time.

Dividing math operations by bytes moved gives the workload's math-per-byte ratio. Dividing the chip's peak math speed by its memory wire speed gives the chip's hardware balance point. Whenever a workload sits below that balance point, the math circuits finish early and sit idle waiting for the next batch of weights to cross the wires—so buying a chip with twice the peak math speed gives zero speedup.

## Counting Only Math Operations Misses the Real Hardware Wall

Engineers often judge model cost purely by counting multiplications. On real chips, moving bytes out of main memory governs almost every small-batch, element-by-element, or unfused operation.

Take a standard 16-bit table multiplication between a batch of input words and a large weight table. Every weight requires 2 bytes from main memory and performs 2 math operations per word in the batch. When the table width is large compared to the batch size, reading the weights dominates memory traffic, so the workload's math-per-byte ratio simplifies directly to the batch size in words.

On modern AI chips whose 16-bit balance point sits around 240 to 287 math operations per byte, any batch smaller than roughly 240 words leaves the grid-multiply circuits starved. Meanwhile, newer chip generations keep raising peak math speed faster than memory wire speed, pushing that balance point higher every cycle.

## Crossing the Hardware Balance Point Shifts Work From Wires to Math Circuits

Comparing a job's math-per-byte ratio directly against the chip's balance point tells engineers which physical lever will actually cut run time:

1. **Below the balance point, shrink bytes or raise reuse.** Do not waste money upgrading math circuits. Instead, bundle more words into the batch so every weight load feeds more multiplications, store weights in fewer bits (halving bytes moved doubles math per byte immediately), or fuse consecutive element-by-element steps so intermediate results stay in fast local chip memory instead of making extra round trips.
2. **Above the balance point, speed up math.** Once batch reuse crosses roughly 240 to 287 words in 16-bit, math time exceeds wire transfer time. Only in this regime do faster grid-math circuits or lower-math methods cut step wait time directly.

This directly resolves **Waiting and Moving Data**: it targets the exact wire-delivery wall before writing optimization code or buying new hardware.

## Where This Stops Working — and How to Disprove It

The clean balance-point model assumes steady-state streaming with smooth overlap between memory transfers and grid math. For very tiny kernels, host launch delay, unaligned memory blocks, memory-bank conflicts, or un-overlapped host sync barriers can slow execution below both the wire ceiling and the math ceiling.

**Disproof test:** Sweep batch size from 1 to 1,024 words on a 16-bit dense weight layer of width 4,096 by 4,096 running on a chip rated at 459 trillion math operations per second and 1.6 trillion bytes per second of memory wire speed (balance point near 287). If step wait time grows proportionally with batch size while the batch is well below 287 instead of staying nearly flat at the memory-read floor until crossing 287, then the memory-wire ceiling explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Roofline Model (Williams-Waterman-Patterson) | Runtime lower bound $T_{\text{roof}} = \max(F / C, \; B / W)$ separating memory-bound and compute-bound regimes |
| Arithmetic Intensity ($I = F / B$) | Floating-point operations performed per byte moved from HBM |
| Hardware Ridge Point ($I^* = C / W$) | Critical intensity (~240–287 FLOPs/byte in BF16 on TPU v5e/v5p and H100) where math time equals memory time |
| Kernel / Operator Fusion | Combining adjacent elementwise passes in fast on-chip memory so intermediate tensors skip HBM round trips |
| Double Buffering | Overlapping asynchronous HBM fetches with active matrix math to approach $\max(T_{\text{math}}, T_{\text{comms}})$ |

- **Primary Source:** `research/deep-surveys/rooflines-and-arithmetic-intensity.md`
- **Source SHA-256:** `1628beefa02360602a446d4a6d13089219f460e0fc23bedcae248c3cadf6dfcf`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab01_roofline_and_arithmetic_intensity.py`
