# One Giant Outlier Wipes Out Normal Values in Eight-Bit Math Without Tile Scaling

> **Core Limit:** Hard Physical Boundary Law · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a single giant signal spike turn ordinary neural weights into zeros under 8-bit math unless each small tile gets its own scale?

Dropping from 16-bit to 8-bit floating-point numbers doubles peak grid math speed on modern AI chips and cuts memory-wire traffic in half. Yet an 8-bit number format holds a hard physical budget of only 256 distinct values.

Neural network layer values routinely contain isolated outlier channels 100 times larger than typical entries. When a training step scales an entire table by one global maximum factor so that single giant spike fits inside 8 bits, ordinary normal values shrink below the smallest 8-bit step and underflow straight to zero—corrupting weight updates and making naive 8-bit runs diverge mid-training.

## Global Scaling and Hard Clipping Both Break Eight-Bit Precision

Spec sheets make halving bit width look like a free 2x speedup, yet two naive shortcuts fail immediately:

- **One global scale per table:** Rounding error grows directly with the ratio of the largest spike to typical entries. Under a single table-wide scale, a 100x outlier crushes the remaining 99 percent of normal values into coarse steps or zero.
- **Hard-clipping the outliers:** Simply chopping off large spikes destroys the exact high-magnitude signal channels that lookback and skip pathways rely on, visibly worsening validation loss.

Even choosing one uniform 8-bit layout fails because forward passes and backward passes have opposite numeric needs: forward weights and layer values need finer decimal spacing (4 exponent bits, 3 mantissa bits, max ±448), while backward weight updates span much wider magnitudes and need more exponent range (5 exponent bits, 2 mantissa bits, max ±57,344).

## Per-Tile Dynamic Scaling and Full-Precision Accumulation Stabilize Eight-Bit Training

Keeping 8-bit training stable over trillions of words requires confining every outlier to its own tiny neighborhood while preserving full precision where sums accumulate:

1. **Match the 8-bit bit-split to the pass.** Use the higher-precision 8-bit format (max ±448) for forward weights and layer values, and the wider-range 8-bit format (max ±57,344) for backward weight updates.
2. **Give each small tile its own dynamic scale factor.** Partition layer values into 1-by-128 tiles and weights into 128-by-128 blocks, each with its own local scale multiplier. A 100x outlier stretches only its own tiny block while leaving every other block with full 8-bit precision—cutting rounding error by an order of magnitude.
3. **Accumulate products in 32-bit and protect sensitive layers.** Accumulate grid dot products inside 32-bit hardware registers, and keep sensitive operations (normalization, probability scaling, master weights, and update-tracking tables) in 16-bit or 32-bit. Using this fine-grained recipe, a frontier 671-billion-weight run trained across 14.8 trillion words in 2.788 million chip-hours with zero irrecoverable loss spikes or rollbacks.

This directly obeys a **Hard Physical Boundary Law**: finite 8-bit dynamic range must be matched with local block scaling so extremes never erase normal values.

## Where This Stops Working — and How to Disprove It

Tile size cannot be shrunk arbitrarily: scaling every 1 to 4 elements individually forces storing so many 32-bit scale multipliers that it eats back the memory and wire-speed savings of 8-bit numbers. Block-scaled 8-bit also stabilizes grid multiplications, but does not remove the need for 32-bit master weights and update-tracking tables in standard training.

**Disproof test:** Take a synthetic list of layer values containing 99 percent unit-normal entries and 1 percent outlier channels at 100x magnitude, and round it to the 4-exponent/3-mantissa 8-bit format using (a) one table-wide scale versus (b) block-wise scaling with block size 32. If block-wise scaling fails to cut mean squared rounding error on normal entries by more than 10x relative to table-wide scaling, then the dynamic-range boundary explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| FP8 E4M3 vs. E5M2 | Two 8-bit float formats: E4M3 (4 exp, 3 mantissa, max ±448) for forward; E5M2 (5 exp, 2 mantissa, max ±57,344) for gradients |
| Per-Tile / Block-Wise Dynamic Scaling | Separate local scale factors on 1x128 activation tiles and 128x128 weight blocks (DeepSeek-V3 `arXiv:2412.19437`, 14.8T tokens, 0 rollbacks) |
| FP32 Tensor Core Accumulation | Summing FP8 multiply products inside FP32 accumulators while keeping RMSNorm, softmax, master weights, and AdamW states in BF16/FP32 |
| Outlier Crest Factor | Ratio of block maximum to typical value, governing quantization RMS error |

- **Primary Source:** `research/deep-surveys/gpu-fp8-mixed-precision-and-dynamic-range.md`
- **Source SHA-256:** `7dc22a6053fdc6e77e153f8b516ed26ffc48e9124d59787143c88e9b361df4e4`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab12_gpu_fp8_mixed_precision.py`
