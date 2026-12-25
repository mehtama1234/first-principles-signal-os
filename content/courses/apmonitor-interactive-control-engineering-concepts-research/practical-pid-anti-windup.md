# Deep Survey: Practical PID Control, Anti-Windup & Implementation

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a controller that hits a full-open valve keep overshooting long after the upset ends?

When a valve hits its hard stop, a naive controller keeps adding past error into its memory. Once the target is reached, that bloated memory keeps a full push on the valve and causes a big overshoot. If the valve never hits its stop, this hidden build-up does not appear.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Controllers use velocity-form updates or back-calculation clamping so the integral term tracks the actual saturated valve position instead of integrating unconstrained error.

**Why that mechanism works:** Halting integral growth at the actuator limit prevents stored error from holding the valve pinned after the process crosses setpoint.

**Why this hits a hard limit (Hard Physical Boundary Law):** Removes recovery lag and overshoot imposed by hard physical boundary_constraint stops on real valves, heaters, and throttles.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If an unclamped position-form PID driven into 100% saturation for 30 seconds recovers with the same settling time and overshoot as a back-calculation anti-windup PID, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Integral Windup** | runaway growth of past-error memory while the valve sits pinned at a stop |
| **Back-Calculation Anti-Windup** | bleeding excess memory away using the gap between desired and actual valve position |
| **Velocity-Form PID** | calculating only the step change from the real clamped valve position |
| **SIMC Tuning** | choosing one live feedback speed knob that balances calm recovery against delay |

- **Original Course Title:** Deep Survey: Practical PID Control, Anti-Windup & Implementation
- **Pinned Primary Source:** `research/deep-surveys/practical-pid-anti-windup.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_practical_pid_anti_windup.py`
