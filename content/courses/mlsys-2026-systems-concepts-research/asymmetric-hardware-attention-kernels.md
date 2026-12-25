# Why Doubling a Chip's Fastest Math Engines Still Leaves AI Workloads Waiting

> **Core Limit:** Waiting and Moving Data · **Course:** `mlsys-2026-systems-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does Doubling a Chip's Main Multiply Engines Leave Word-Matching Steps Sitting Idle?

For a decade, each new generation of AI chips sped up its main grid-multiply engines at roughly the same rate as its on-chip memory and helper math units. On newer flagship chips and multi-chip clusters, that balance broke.

The main multiply engines doubled or tripled in speed, while the special helper units that compute exponential scaling, on-chip memory links, and chip-to-chip cables scaled much more slowly. As a result, the fast multiply engines finish their tiles early and sit idle waiting for the slower helper units and cables to catch up.

## Why Treating Every Hardware Stage as Balanced Breaks Down

In a word-matching layer, every data block must run an exponential scaling step between two large table multiplications. On earlier chips, that helper math could hide behind the multiply work. On newer flagship chips (`B200`), the multiply engines finish so fast that the dedicated exponential units become the slowest link in the chain, stalling the entire chip.

The exact same imbalance appears across multiple chips: chip-to-chip data transfers can consume more than half of total run time when math speed outpaces cable transfer capacity. Worse, trying to overlap math and data movement with a one-size-fits-all layout can backfire sharply. On an `8`-chip cluster running large `32,768`-wide table multiplies paired with a full all-to-all sum, forcing every compute block to share its registers with communication drops useful math rate from `450.9` down to `172.3` trillion math operations per second due to severe resource crowding.

## Why Offloading Helper Math and Matching Overlap Layout to Each Transfer Pattern Fix the Stall

This slowdown is a direct **Waiting and Moving Data** limit: fast multiply engines stall whenever slower helper math units or chip-to-chip cables set the step time.

Three targeted hardware-software changes remove the idle wait:
1. **Sharing exponential work across idle math lanes:** Split exponential calculations between the dedicated special-function units and underused general multiply-add lanes using range splitting and a degree-`3` polynomial (`p0 = 1.0`, `p1 ≈ 0.6951`, `p2 ≈ 0.2276`, `p3 ≈ 0.0771`), paired with deep asynchronous on-chip memory pipelining. On `B200`, this reaches up to `1,605` trillion math operations per second (`71%` hardware utilization), running `1.3x` faster than the vendor library (`cuDNN 9.13`) and `2.7x` faster than standard code-translator output.
2. **Explicit tile primitives across chip vendors:** Expressing register and shared-memory data blocks explicitly lets high-speed word-matching forward routines be written in roughly `500` lines of code on AMD chips while matching or beating hand-written vendor assembly.
3. **Choosing the right overlap layout per communication pattern:** On `8×H100`, sharing each compute block between math and transfer wins for scatter-reduce (`743.7` versus `510.1` without overlap and `618.1` with dedicated transfer blocks), while dedicating separate compute blocks strictly to communication wins decisively for all-reduce (`623.9` versus `450.9` without overlap and `172.3` when shared).

## Where These Optimizations Stop Working — and How to Disprove Them

If a workload is short enough that helper units and chip-to-chip cables never fall behind, offloading exponential math or partitioning compute blocks adds unnecessary complexity. Offloading exponential math onto general lanes also introduces tiny polynomial rounding differences and uses registers that can shrink active thread counts, while hand-tuned tile code carries maintenance cost across chip revisions.

**Disproof test:** Run the same word-matching and multi-chip workloads on a chip whose exponential units, shared memory, and cable transfer capacity grow at the exact same pace as its multiply engines. If software-emulated exponential math and dedicated communication-block partitioning still speed up wall-clock time on that balanced chip, the asymmetric-scaling explanation is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Asymmetric Hardware Scaling** | Matrix-multiply engines speeding up far faster than helper exponential units, on-chip memory, and interconnects |
| **MUFU Software `exp2` Emulation (`FlashAttention-4`)** | Splitting softmax exponential math across idle FMA lanes using Cody-Waite range reduction and Horner polynomials |
| **Intra-SM vs. Inter-SM Overlap (`ParallelKittens`)** | Sharing each Streaming Multiprocessor versus dedicating separate SMs to overlap compute and multi-GPU communication |
| **Tile Primitives (`HipKittens` / `ThunderKittens`)** | Reusable register and shared-memory tile abstractions compiling cleanly across NVIDIA and AMD GPUs |

- **Pinned Source:** `mlsys-2026-systems-concepts-research/research/deep-surveys/asymmetric-hardware-attention-kernels.md`
- **Source SHA-256:** `9c91fe82098c68cdbe32b4e79ea0b1fca1ae9626de2547349705559db6e1cc02`
