# Chip Activity Meters Hide Idle Math Behind Copies and Waiting

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `google-deepmind-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a dashboard show ninety percent chip activity while a training run finishes three times slower than the chip speed limit predicts?

Standard hardware dashboards only report whether *any* instruction is currently sitting on the chip. A chip spinning on memory copies, waiting inside a blocked cross-chip sync, or running unfused type conversions still reads above 95 percent active—even while useful model math crawls below 15 percent of hardware peak.

Teams that trust coarse activity meters or isolated matrix micro-benchmarks miss why real training runs land at 20 to 30 percent of theoretical speed. The dashboard measures busyness, not useful learning math.

## Automatic Compilers and Proxy Dashboards Mask Four Silent Stalls

Declarative compilers let engineers name how input and output tables should be split across a chip grid and then automatically insert cross-chip transfers everywhere in between. That saves huge engineering effort, yet hides four concrete sources of wasted wall-clock time:

1. **Exposed cross-chip transfers:** The compiler schedules a cross-chip sum sequentially after a matrix multiply instead of overlapping it with active math.
2. **Host data-loading stalls:** Chips finish a step and sit waiting for the host computer to deliver the next batch of training words.
3. **Unfused element-by-element steps and silent copies:** Unexpected reshapes or type casts write full tables out to fast chip memory and read them right back, bloating peak memory and burning memory-wire time.
4. **Padding and recomputation waste:** Computing over empty padding slots or redundant work keeps circuits warm while advancing zero useful training words.

Because a busy meter lumps all four stalls together with productive matrix math, optimizing the meter does nothing to shorten training time.

## Measuring Useful Model Math Against Step Traces Exposes the True Bottleneck

Closing the gap between theoretical chip speed and real step time requires replacing proxy meters with two direct measurements and one targeted escape hatch:

1. **Measure useful math utilization directly.** Divide the exact required training math per step (6 math operations per parameter per real training word) by the product of step time, chip count, and peak chip math speed. This single ratio immediately exposes padding, memory-copy waste, and exposed syncs.
2. **Break down every millisecond on a step timeline.** Use a profiler trace and compiler memory graph to split wall-clock step time into useful matrix math, exposed cross-chip waits, host input stalls, and unfused element-by-element work, then fix the largest non-math bar first.
3. **Override automatic splitting where traces show stalls.** When automatic compiler splitting fails to overlap transfers or mis-schedules ring communication, switch to explicit per-chip control—or hand-tuned low-level kernels (such as dedicating 20 streaming units to network routing with 4-kilobyte chunks to avoid cache thrashing, reaching roughly 180,000 chip-hours per trillion words).

This directly resolves **Wrong Score vs. Real Goal**: swapping a busyness proxy for useful math per wall-clock second aligns engineering effort with actual training speed.

## Where This Stops Working — and How to Disprove It

Useful math utilization compares against dense peak chip speed, not learning progress per word. A run that packs duplicate or low-value words can score higher hardware utilization while taking longer to reach target quality. Some extra math—such as recomputing activations to fit inside chip memory—is also an intentional memory tradeoff rather than pure waste.

**Disproof test:** Use a step timeline trace to remove the largest exposed cross-chip syncs and host data stalls. If device-active percentage stays above 85 percent yet useful model math utilization fails to rise, then the trace breakdown did not identify the true bottleneck.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Model FLOPs Utilization (MFU) | Useful training FLOPs ($6ND_{\text{step}}$) divided by `step_time * num_chips * peak_flops` |
| GPU-Util % / Duty Cycle | Coarse proxy measuring whether any kernel is resident, blind to copies, padding, or busy-waits |
| GSPMD / `jax.jit` (`NamedSharding`, `PartitionSpec`) | Declarative JAX/XLA compiler propagation of shardings and automatic collective insertion |
| `shard_map` | Explicit JAX per-shard escape hatch for manual collective placement and chunked overlap |
| XProf Trace Viewer & HLO Memory Viewer | Step-time profiler decomposing MXU math, exposed collectives, host input stalls, and VPU/copy overhead |
| Warp-Specialized PTX Kernels | DeepSeek-V3's low-level bypass (20 SMs for IB/NVLink routing, 4 KB chunks, ~180K H800 GPU-hours/T tokens) |

- **Primary Source:** `research/deep-surveys/jax-sharding-and-xprof-bottleneck-diagnosis.md`
- **Source SHA-256:** `28ef88cdf1408a922aa6f305251eb59f5c7ac10c2bf508d40f1e10cfbd660b08`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab08_jax_sharding_and_xprof_bottleneck_diagnosis.py`
