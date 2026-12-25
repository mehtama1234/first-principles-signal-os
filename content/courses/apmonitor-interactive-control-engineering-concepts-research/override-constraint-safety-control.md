# Deep Survey: Override, Split-Range, and Safety Constraint Control

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a plant run close to its profitable limit without slamming past its safety cliff?

Running far from an edge wastes capacity, so plants pair a normal controller with a safety guard that can share the same valve. A selector lets the guard switch in immediately when a limit nears, keeping the machine safe. If the idle controller winds up while waiting, the switch arrives too late.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Engineers place a min/max override selector (or a Control Barrier Function safety filter) between competing controllers and a shared actuator, paired with external reset feedback.

**Why that mechanism works:** The safety loop takes command the instant the state approaches a hard equipment limit, while external reset tracking keeps both controllers ready for bumpless handoff.

**Why this hits a hard limit (Hard Physical Boundary Law):** Enforces hard physical boundary_constraint envelopes (surge line, pressure, thermal limits) without abandoning profitable operation during normal periods.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a compressor running under a throughput loop with an anti-surge override selector still enters surge limit cycles when downstream flow is throttled, or if removing external reset feedback causes no handoff delay, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Override Selector (Auctioneering)** | a min or max gate that hands a shared valve to whichever controller keeps the plant safe |
| **External Reset Feedback** | feeding the actual selected valve position back to idle controllers so their memory stays ready |
| **Split-Range Control** | dividing one command span across two complementary actuators like cooling and heating |
| **Control Barrier Function (CBF)** | a smooth mathematical guard that bends any command to keep the state inside the safe set |

- **Original Course Title:** Deep Survey: Override, Split-Range, and Safety Constraint Control
- **Pinned Primary Source:** `research/deep-surveys/override-constraint-safety-control.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_override_constraint_safety_control.py`
