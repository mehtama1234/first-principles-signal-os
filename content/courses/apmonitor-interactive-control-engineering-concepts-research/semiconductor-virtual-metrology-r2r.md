# Deep Survey: Semiconductor Manufacturing — Virtual Metrology, Mid-Ranging & Run-to-Run Control

> **Core Limit:** Missing or Mixed Information  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a standard wafer-to-wafer adjuster always trail behind steady chamber wear, and how does tracking slope fix it?

When chamber wear drifts steadily every wafer, a simple average adjuster always looks backward and keeps a permanent lag. Adding a second term that tracks the slope of wear removes that steady lag without chasing random noise. If lab results arrive many wafers late, you must account for in-flight wafers or use a live check.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Semiconductor fabs upgrade single-EWMA Run-to-Run (R2R) control to Double-EWMA (Predictor-Corrector Control) with context-thread isolation and confidence-gated virtual metrology.

**Why that mechanism works:** Estimating both the current offset and the per-wafer drift slope eliminates steady-state ramp lag, while gating virtual metrology bridges multi-wafer measurement delays.

**Why this hits a hard limit (Missing or Mixed Information):** Overcomes the information blind spot where in-chamber wafer thickness is unobservable during processing and physical metrology arrives hours later.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a single-EWMA controller under steady linear chamber drift achieves zero steady-state bias equal to Double-EWMA without increasing noise variance, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Double-EWMA (Predictor-Corrector Control)** | tracking both current offset and per-wafer wear slope so linear drift leaves zero steady lag |
| **Virtual Metrology (VM)** | predicting wafer thickness from live chamber traces while waiting for late lab checks |
| **Context Threading** | keeping separate drift memories for each chamber-and-product pair so tools do not corrupt each other |
| **Metrology Delay Compensation** | accounting for wafers already in flight so the adjuster does not double-correct the same error |

- **Original Course Title:** Deep Survey: Semiconductor Manufacturing — Virtual Metrology, Mid-Ranging & Run-to-Run Control
- **Pinned Primary Source:** `research/deep-surveys/semiconductor-virtual-metrology-r2r.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab12_semiconductor_virtual_metrology_r2r.py`
