# Profiling, Model math operations per second Utilization & Bottleneck-First Performance Debugging

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does optimizing raw hardware busyness or speeding up tiny kernels often leave real training speed flat unless you measure useful work against the hardware speed limit?

A raw hardware counter counts wasted rework like recomputing discarded activations and padding, so a chip can look busier while shipping fewer useful words. Reading a real execution timeline against the theoretical speed limit exposes the biggest gap—often an idle data stall or exposed network wait. Fixing the single largest bottleneck beats polishing tiny kernels, unless every big gap is already gone.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Bottleneck-first profiling measures Model math operations per second Utilization (MFU = useful 6ND math operations per second / peak step math operations per second) against analytical speed-vs-memory ceiling bounds and XProf/Nsight traces instead of raw Hardware math operations per second Utilization (HFU).

**Why that mechanism works:** Separating useful model math operations per second (MFU) from total silicon math operations per second (HFU) exposes hidden activation-recomputation and padding overhead, while trace timelines pinpoint the largest wall-clock stall (input starvation, exposed collectives, or host syncs) under Amdahl's Law.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It closes the incentive/proxy gap where engineers optimize local microbenchmarks or HFU while leaving 30-50% full cluster waste untouched.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare two plans on a profiled step (50% matmul, 35% exposed collective, 10% dataloader stall, 5% norm kernel): Plan A speeds up the norm kernel 5x and adds remat raising HFU; Plan B overlaps 80% of the collective and prefetches data; if Plan A yielded higher full MFU than Plan B, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Model FLOPs Utilization (MFU)** | ratio of useful forward-backward model math operations per second (6ND) to peak cluster capacity |
| **Hardware FLOPs Utilization (HFU)** | raw silicon counter that includes activation rework and padded tokens |
| **XProf / Nsight Trace Timeline** | millisecond-level visual timeline exposing idle gaps, input stalls, and exposed collectives |
| **Amdahl's Law Bottleneck Budgeting** | measuring how much total step time each bar owns before choosing what to optimize |

- **Original Course Title:** Profiling, Model FLOPs Utilization (MFU) & Bottleneck-First Performance Debugging
- **Pinned Primary Source:** `research/deep-surveys/profiling-mfu-and-systems-diagnostics.md` (`sha256: pinned-in-course...`)
