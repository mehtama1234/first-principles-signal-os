# Why Eighty-Percent Busy AI Chips Still Waste Half Their Useful Fleet Work

> **Core Limit:** Missing or Mixed Information · **Course:** `mlsys-2026-systems-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can a Data Center Dashboard Report Eighty Percent Busy Chips While Useful Output Lags Far Behind?

Large AI clusters are commonly graded by chip utilization—the share of time accelerator circuits are switched on and active. That single number can read `80%` or higher while real completed tokens or valid training steps collapse.

A busy chip is not automatically doing useful work. Chips burn clock cycles waiting on slow straggler nodes, repeating work lost to a single failed card, stalling behind host data pipelines, or recompiling execution graphs. Without fine-grained visibility across both host servers and accelerator chips, teams optimize fake busyness while real output lags.

## Why Raw Utilization Scores, Heavyweight Tracers, and Tight Multi-Chip Coupling Break Down

Operating thousands of AI chips runs into three intertwined blind spots:
1. **Deceptive busyness metrics:** Raw duty-cycle scores count wasted retries, wait loops, and recomputed prompt memory right alongside valid completed answers.
2. **Measurement distortion:** Turning on heavyweight software profilers slows down the exact sub-millisecond serving latencies they are trying to measure, so operators switch them off in production and fly blind.
3. **Silent math drift and fragile multi-chip splits:** Because computer floating-point addition depends on grouping order, changing which user requests sit together in a dynamic batch subtly changes addition order and causes even zero-randomness word picking to drift. Meanwhile, tightly linked multi-chip serving halts an entire model replica and wipes its saved prompt memory whenever a single chip fails.

## Why Useful-Work Accounting, Zero-Drag Tracing, Bit-Exact Replay, and Fault-Tolerant Serving Close the Blind Spot

This fleet failure hits a **Missing or Mixed Information** limit: operators lack accurate, low-overhead measurements linking host code, chip execution, math rounding order, and actual completed work.

Four systems tools turn those blind spots into measurable, controllable quantities:
1. **Useful-work fleet accounting:** Replace raw chip busyness with a full-stack measure of completed valid work that explicitly attributes every lost cycle across hardware, model layout, input pipelines, frameworks, compilers, and cluster schedulers.
2. **Low-overhead host-to-chip tracing:** Attach lightweight operating-system probes across host software and chip boundaries without changing application code or disturbing worst-case wait times, paired with unified host-and-accelerator timelines that flag slowdowns automatically across thousands of chips.
3. **Bit-exact arithmetic replay:** Characterize a chip's exact rounding direction, tiny-number handling, and table-multiply sum order so any chip table multiply can be re-executed bit-for-bit identically on a standard processor for verifiable auditing and exact training-versus-serving matching.
4. **Fault-tolerant multi-chip serving:** Keep multi-chip replicas running through irregular chip availability and single-card failures without halting service, redoing all saved prompt memory, or leaving permanent load imbalance.

## Where Strict Controls Stop Working — and How to Disprove the Blind-Spot Claim

Enforcing strict batch-invariant math across every live user request carries a real cost: it gives up dynamic batch-packing output rate. Operators should therefore keep low-overhead tracing and useful-work accounting on across the whole fleet, while turning on strict bit-exact invariance selectively for reinforcement-learning rollouts, regulated audits, and debugging.

**Disproof test:** Measure raw chip duty cycle alongside completed valid tokens per dollar across stragglers, recompiles, and single-chip faults, and compare greedy word outputs across varying batch sizes. If raw busyness tracks useful output one-to-one and greedy outputs never drift when batch neighbors change, then useful-work accounting, lightweight tracing, and bit-exact replay add no value.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **ML Productivity Goodput (`ML Fleet Efficiency`)** | True useful completed ML work after subtracting stragglers, stalls, recompiles, and fault losses |
| **eBPF Inference Profiling (`ProfInfer`)** | Lightweight OS-level tracing across host CPU and GPU boundaries without distorting tail latency |
| **Full-Stack OpenXLA Profiling (`XProf`)** | Unified host and accelerator timeline with automated bottleneck diagnosis at fleet scale |
| **Bit-Exact GPU-to-CPU Replay (`Hawkeye`)** | Measuring exact Tensor Core rounding and accumulation order to replay GPU math bit-for-bit on CPUs |
| **Fault-Tolerant Tensor-Parallel Serving (`RaidServe`)** | Keeping tensor-parallel serving alive across single-GPU failures without full KV-cache recomputation |

- **Pinned Source:** `mlsys-2026-systems-concepts-research/research/deep-surveys/fleet-profiling-goodput-and-resilient-serving.md`
- **Source SHA-256:** `99cb938597188cc1f78826a5b3422c04a175c9645a05db841022cab1d1ceb20a`
