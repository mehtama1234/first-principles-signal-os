# Deep Survey: Nonlinear Stabilization, Batch, and Run-to-Run Control

> **Core Limit:** Missing or Mixed Information  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a cold, calm batch reactor still explode, and how do you steer a wafer tool measured only after each run?

A batch reactor can hold a calm temperature while hidden fuel keeps piling up inside until it ignites all at once. Likewise, a wafer tool often reveals its result only after a run ends, so you must blend the latest check with past runs. If you react too hard to one reading, you chase random noise instead of real drift.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Engineers bound reactant dosing/accumulation in semi-batch reactors, maintain minimum live feedback bandwidth on open-loop unstable plants, and apply exponentially weighted moving average (EWMA) recipe updates between discrete runs.

**Why that mechanism works:** Limiting unreacted inventory prevents hidden energy storage from overwhelming cooling, while EWMA discounting separates gradual tool drift from random wafer-to-wafer measurement noise.

**Why this hits a hard limit (Missing or Mixed Information):** Overcomes the information gap where internal chemical accumulation or in-chamber wafer thickness cannot be observed directly during the run.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If an EWMA controller with weight 1.0 (full single-run correction) produces lower output variance than an intermediate weight (0.2 to 0.4) under slow drift plus white measurement noise, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Open-Loop Unstable Pole** | a runaway tendency that forces feedback to act faster than a minimum speed floor |
| **Semi-Batch Reagent Accumulation** | hidden buildup of unburned fuel while temperature still looks calm |
| **Run-to-Run (R2R) EWMA Control** | blending each post-run measurement with past runs to adjust the next recipe |
| **Virtual Metrology** | estimating hidden wafer quality from live chamber traces between physical checks |

- **Original Course Title:** Deep Survey: Nonlinear Stabilization, Batch, and Run-to-Run Control
- **Pinned Primary Source:** `research/deep-surveys/nonlinear-stability-batch-run-to-run.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_nonlinear_stability_batch_run_to_run.py`
