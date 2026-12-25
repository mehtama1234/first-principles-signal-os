# Deep Survey: Compiler splitting across chips, Profiling & Closing the MFU Gap

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `google-deepmind-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a dashboard show ninety percent chip activity while a training run finishes three times slower than the chip speed limit predicts?

A simple busy meter counts any moment a chip is active, even when it is spinning on copies, waiting on messages, or redoing old work. Looking at a step trace and counting only useful math exposes where real time actually went. When you track useful math against hardware peak instead of the busy meter, however, the hidden waste becomes obvious.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Replace coarse device-utilization proxies with Model math operations per second Utilization (MFU) and XProf trace-level step attribution (separating useful MXU math, exposed collectives, host stalls, and unfused VPU copies), using shard_map or custom kernels where auto-splitting across chips stalls.

**Why that mechanism works:** Measuring useful model math operations per second per wall-clock second directly exposes non-productive device activity (padding, redundant copies, serialized collectives, input stalls) that device-active meters hide.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It closes the proxy measurement gap between looking busy and actually advancing training near the physical speed-vs-memory ceiling.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If eliminating exposed collectives and host input stalls identified in an XProf trace fails to raise measured MFU while device-active percentage stays above 85%, then the trace attribution did not identify the true bottleneck.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Model FLOPs Utilization (MFU)** | share of peak chip speed spent on truly useful model math |
| **GSPMD / NamedSharding vs. shard_map** | automatic compiler splitting versus hand-guided per-chip control when traces show waste |
| **XProf Step-Time Breakdown** | the itemized trace separating useful math from spinning and waiting |

- **Original Course Title:** Deep Survey: Compiler Sharding (GSPMD/JAX), Profiling & Closing the MFU Gap
- **Pinned Primary Source:** `research/deep-surveys/jax-sharding-and-xprof-bottleneck-diagnosis.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab08_jax_sharding_and_xprof_bottleneck_diagnosis.py`
