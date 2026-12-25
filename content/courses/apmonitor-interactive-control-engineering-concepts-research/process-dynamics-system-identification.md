# Deep Survey: Process Dynamics, Modeling, and System Identification

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can you not learn how a tank or heater responds by watching it sit steady at one level?

If you never nudge the input across a wide range, a steady level hides how fast the tank reacts. You need clear moves at different heights so your guess matches both the true speed and size of the response. When the machine runs at a new height, its speed changes, so one narrow test stops working.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Engineers apply planned multi-level input steps and combine mass/energy balance structure with data fitting instead of regressing quiet live feedback historian logs.

**Why that mechanism works:** Deliberate input steps break feedback correlation and reveal how both steady gain and response speed shift across operating heights.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Removes the sample_support blind spot where narrow or quiet data leaves distinct physical models indistinguishable.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a model fitted solely on quiet steady-state live feedback data predicts step responses accurately across a 4x change in tank height without physical balance equations, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **FOPDT (First-Order Plus Time Delay)** | a three-number summary of gain, response speed, and delay |
| **Persistence of Excitation** | nudging the input across enough patterns that the data can separate real dynamics |
| **Skogestad Half Rule** | splitting the biggest leftover lag half into speed and half into delay |
| **Differential-Algebraic Equation (DAE) Model** | balance equations linking storage change to inflows and outflows |

- **Original Course Title:** Deep Survey: Process Dynamics, Modeling, and System Identification
- **Pinned Primary Source:** `research/deep-surveys/process-dynamics-system-identification.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_process_dynamics_system_identification.py`
