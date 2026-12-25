# Deep Survey: Nuclear & Fusion Systems — Inherent Feedback, Asymmetric Actuators & Protection Limits

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a single symmetric pressure controller oscillate violently when cold spray cools a vessel nine times faster than heaters warm it?

When a cold spray acts nine times stronger than electric heaters, one shared tuning is either too weak to warm or too strong when cooling. Scaling controller gain down on the strong spray side with a calm middle band stops the pressure swing. On fusion coils, independent safety limits still sit underneath every fast controller.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Engineers use gain-scheduled asymmetric split-range control (with a calm handoff deadband) on pressurizers and wrap fast plasma controllers inside deterministic hardware protection envelopes.

**Why that mechanism works:** Matching controller gain inversely to each actuator's physical strength keeps loop gain constant across the handoff, preventing spray-side overshoots and heater-spray fighting.

**Why this hits a hard limit (Hard Physical Boundary Law):** Keeps nuclear primary pressure and tokamak plasma trajectories strictly inside hard physical boundary_constraint limits without limit-cycle wear.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a single fixed-gain PID tuned for slow heaters stays non-oscillatory when handed to a 9x stronger cold spray valve, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Asymmetric Split-Range Control** | adjusting controller strength across two unequal actuators sharing one pressure loop |
| **Negative Moderator Temperature Coefficient** | built-in reactor physics where hotter water slows fission automatically |
| **Defense-in-Depth Protection Envelope** | independent hard safety limits sitting beneath normal or learned controllers |
| **Tokamak Vertical Instability** | millisecond magnetic tip tendency that coils must catch before plasma hits the wall |

- **Original Course Title:** Deep Survey: Nuclear & Fusion Systems — Inherent Feedback, Asymmetric Actuators & Protection Limits
- **Pinned Primary Source:** `research/deep-surveys/nuclear-fusion-protection-plasma-control.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab14_nuclear_fusion_protection_plasma_control.py`
