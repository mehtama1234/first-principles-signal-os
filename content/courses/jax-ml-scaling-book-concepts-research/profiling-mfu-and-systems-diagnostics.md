# Raw Hardware Counters Reward Wasted Rework While Useful Speed Drops

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does optimizing raw hardware busyness or speeding up tiny kernels often leave real training speed flat unless you measure useful work against the hardware speed limit?

A raw hardware math counter counts *every* multiplication executed on the silicon—including discarded activations recomputed during the backward pass and empty padding words added to square off uneven batches. Because full activation recomputation adds roughly 33 percent extra math (raising 6 operations per weight-word to 8), a chip's raw hardware math counter can actually climb while real training speed in useful words per second drops.

Meanwhile, engineers who skip step-level timelines often spend weeks speeding up a small normalization or attention kernel that accounts for only 3 to 5 percent of step time. Making a 3-percent step 10 times faster saves only 2.7 percent overall, while a 35-percent exposed network wait or 30-percent data-loading stall sits untouched.

## Proxy Metrics Hide Four Concrete Cluster Stalls

Chasing raw hardware counters or isolated kernel benchmarks creates a structural mismatch between what looks busy and what actually trains the model. A real millisecond-by-millisecond cluster trace immediately exposes four concrete stalls that proxy counters conceal:

1. **Input-pipeline starvation:** AI chips finish a step and sit completely idle waiting on host processors to load and preprocess the next batch.
2. **Un-overlapped cross-chip transfers:** Large gather or sum blocks execute sequentially, pausing all matrix circuits until network cables finish.
3. **Unfused element-by-element chains and memory fragmentation:** Hundreds of tiny memory-bound passes round-trip through main chip memory instead of running together on chip.
4. **Padding and load-imbalance stragglers:** Every chip in the cluster pauses at synchronization barriers waiting on the single slowest slice or overloaded expert.

## Bottleneck-First Budgeting Anchored to Useful Math Closes the Gap

Frontier training teams replace raw hardware busyness with a strict four-step diagnostic loop targeting 40 to 60 percent+ useful math utilization on dense models:

1. **Compute the physical lower bound first.** Calculate the theoretical step floor from the larger of required math time, memory-wire time, and network-wire time before touching any code.
2. **Track useful model math utilization, not raw hardware counters.** Divide strictly useful training math (6 operations per parameter per real training word) by measured step time times peak cluster math speed.
3. **Capture a real execution timeline and rank every gap.** Partition the difference between measured step time and the physical floor into data stalls, exposed network waits, unfused ops, and stragglers.
4. **Fix the single largest bar first, then re-measure.** By Amdahl's Law, hiding 80 percent of a 35-percent exposed network wait saves far more wall-clock time than making a 5-percent kernel 5x faster.

This directly fixes **Wrong Score vs. Real Goal**: anchoring engineering work to useful words per second against the physical speed floor eliminates wasted optimization effort.

## Where This Stops Working — and How to Disprove It

Once useful math utilization reaches roughly 55 to 65 percent on dense models (accounting for real clock throttling and unavoidable software overhead), further low-level kernel tuning hits diminishing returns compared to precision or architectural improvements. High useful hardware utilization also does not prove that a model architecture or training data mixture achieves the lowest loss per dollar—and activation recomputation can occasionally be an intentional win when freeing memory allows a much larger batch size.

**Disproof test:** Take a profiled training step spending 50 percent on matrix math, 35 percent on an exposed cross-chip transfer, 10 percent on a data-loader stall, and 5 percent on a normalization kernel. Compare Plan A (speeding up the normalization kernel 5x while adding activation recomputation that lifts raw hardware counters) against Plan B (overlapping 80 percent of the network transfer and prefetching data). If Plan A delivers higher useful model math utilization or faster words per second than Plan B, then the bottleneck-first explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Model FLOPs Utilization (MFU) | Useful model training FLOPs ($6ND$) divided by `measured_step_time * peak_cluster_FLOPs_per_sec` |
| Hardware FLOPs Utilization (HFU) | Total silicon FLOPs executed, including activation rematerialization ($8ND$) and dummy padding |
| XProf / Nsight Trace Timeline | Millisecond-level cluster trace exposing input starvation, exposed collectives, unfused ops, and stragglers |
| Amdahl's Law Bottleneck Budgeting | Ranking the largest wall-clock gaps between $T_{\text{measured}}$ and $T_{\text{roof}}$ before optimizing |

- **Primary Source:** `research/deep-surveys/profiling-mfu-and-systems-diagnostics.md`
- **Source SHA-256:** `3aaaa420d0dc8a05cfbe880bf9e394493016833f283ac8fdb47da557aa7ffe55`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab08_profiling_mfu_diagnostics.py`
