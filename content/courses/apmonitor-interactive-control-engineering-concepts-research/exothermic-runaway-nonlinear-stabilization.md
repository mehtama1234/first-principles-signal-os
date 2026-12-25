# Deep Survey: Exothermic Runaway, Limit Cycles, and Nonlinear Stabilization

> **Core Limit:** Feedback and Delay  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can being cautious and turning down the controller gain trigger a runaway in a heat-making reactor?

An unstable reactor or upright broomstick wants to tip away on its own, so you must act fast enough to catch it. If you make feedback too slow, the heat grows faster than cooling can pull it back. When sensor delay is also long, no tuning can catch the tip before it runs away.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Engineers keep live feedback bandwidth above the open-loop unstable pole rate and physically shrink jacket/sensor delay via fast inner cascades instead of detuning gains.

**Why that mechanism works:** Acting faster than the exponential heat-release growth rate pulls temperature back inside the cooling envelope before runaway accelerates past cooling capacity.

**Why this hits a hard limit (Feedback and Delay):** Respects the tight feedback_or_delay window where unstable plants require both a minimum speed floor and a delay-imposed speed ceiling.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If an open-loop unstable exothermic reactor remains stabilized as feedback gain drops toward zero or as measurement delay exceeds twice the runaway time constant, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Open-Loop Unstable Pole** | a self-amplifying tip rate that forces feedback to act faster than a minimum speed floor |
| **Arrhenius S-Curve** | heat release that climbs exponentially with temperature against straight-line cooling |
| **Pole-Delay Product Limit** | the hard wall where travel lag leaves no room to react fast enough to catch a runaway |
| **Region of Attraction** | the safe zone of starting temperatures from which cooling still has enough power to recover |

- **Original Course Title:** Deep Survey: Exothermic Runaway, Limit Cycles, and Nonlinear Stabilization
- **Pinned Primary Source:** `research/deep-surveys/exothermic-runaway-nonlinear-stabilization.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab09_exothermic_runaway_nonlinear_stabilization.py`
