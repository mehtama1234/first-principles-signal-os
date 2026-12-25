# Deep Survey: Model Predictive Control, Economic Optimization & Learning Frontier

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can chasing a fixed steady setpoint waste money when a planner can look ahead at prices and limits?

Holding a fixed target ignores changing prices and forces you to buy energy at peak rates. A controller that can plan ahead shifts work inside a safe band to cut real cost while respecting every limit. If the planner ignores valve wear or trusts a stale model, it thrashes equipment and loses its gain.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Receding-horizon Model Predictive Control (MPC) and Economic MPC (EMPC) optimize multi-step future moves directly against hard constraints and true economic cost, paired with move-rate suppression.

**Why that mechanism works:** Looking ahead across a prediction horizon lets the controller pre-store thermal or material inventory during low-cost periods while staying strictly inside constraint bands.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** Closes the incentive_or_proxy_gap between tracking an arbitrary constant setpoint and minimizing actual plant cost or energy use.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a receding-horizon Economic MPC with accurate price forecasts and a thermal storage band spends the same or more electricity than a fixed-setpoint tracking controller under time-of-use tariffs, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Receding-Horizon MPC** | re-solving a multi-step plan at every tick and applying only the first move |
| **Economic MPC (EMPC)** | optimizing true dollar or energy cost directly instead of a fixed target proxy |
| **Move Suppression / Rate Constraint** | penalizing or capping how fast a valve can jump so equipment does not wear out |
| **Data-Enabled Predictive Control (DeePC)** | building the multi-step planner directly from past input-output trajectories instead of a fitted formula |

- **Original Course Title:** Deep Survey: Model Predictive Control, Economic Optimization & Learning Frontier
- **Pinned Primary Source:** `research/deep-surveys/mpc-economic-optimization-frontier.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab08_mpc_economic_optimization_frontier.py`
