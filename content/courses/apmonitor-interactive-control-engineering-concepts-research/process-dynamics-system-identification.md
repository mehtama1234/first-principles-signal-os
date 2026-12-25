# Why Passive Plant Logs Hide the Real Behavior You Need to Control It

> **Core Limit:** Few Measurements and Broken Readings · **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can you not learn how a tank or heater responds by watching it sit steady at one level?

Every physical plant obeys conservation of mass, energy, and momentum: accumulation rate equals what flows in minus what flows out, plus generation minus consumption. In a gravity-drained tank, outflow through the bottom valve grows with the square root of liquid height.

Because of that square-root law, both how far the level moves per unit of inlet flow and how slowly it settles grow with the square root of height. A tank running at 4x the height responds twice as slowly and moves twice as far for the same inlet flow change. Watching the tank sit quietly at one low level gives zero information about how it will behave at high throughput.

## Why Passive Historian Data Breaks Model Fitting

Many teams try to fit models from months of passive plant logs without disturbing production. That runs straight into the **Few Measurements and Broken Readings** limit for three reasons:

- **Quiet steady data carries no dynamic contrast:** When valves barely move, distinct physical speeds and delays produce nearly identical flat traces.
- **Active feedback confounds cause and effect:** If a controller is already running during logging, the valve only moves because it is fighting hidden outside upsets. Fitting a model blindly to those correlated moves can estimate not just the wrong strength, but the wrong sign.
- **Single-point tests miss nonlinear shifts:** Across gravity tanks, air drag on vehicles, and heat-making reactors, testing around one operating point gives zero support for how response strength and speed shift at other loads.

## Why Conservation Balances and Planned Multi-Level Nudges Fix the Limit

Reliable plant models combine physical structure with deliberate, rich testing:

- **Start from conservation balances:** Writing mass and energy balance equations captures how storage and outflow shift with height or load, requiring far fewer data points than an unstructured data-only fit.
- **Nudge the input across operating ranges:** Applying planned multi-level valve steps or switching patterns across different heights and loads breaks feedback confounding and wakes up every dynamic mode so strength, speed, and delay can be separated cleanly.
- **Collapse minor lags transparently:** When a real plant has dozens of small sensor, valve, and thermal lags, splitting the largest leftover minor lag evenly—adding half to the main response time and half to the effective travel delay—yields a compact three-number model (strength, speed, delay) ready for control design.

## Where This Stops Working — and How to Disprove It

Even a rich, well-designed test eventually goes stale. Across more than 600,000 monitored industrial loops, heat-exchanger fouling, catalyst decay, and valve wear shift plant behavior over months. Models need periodic verification against fresh held-out moves, and online test nudges always require engineer-set amplitude caps and safety interlocks.

**Disproof test:** Fit a data-only model strictly on quiet steady-state logs collected while an active feedback loop holds a gravity-drained tank at one low level. If that model accurately predicts open-loop step responses across a 4x change in tank height without using conservation balance equations, then this explanation fails.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| --- | --- |
| First-Order Plus Time Delay (FOPDT) | A compact three-number summary of plant response: steady gain ($K_p$), main settling speed ($\tau_p$), and travel delay ($\theta$) |
| Persistence of Excitation | Nudging inputs across enough patterns and levels so data can mathematically separate true dynamics |
| Skogestad Half Rule | Collapsing minor lags by splitting the largest neglected lag evenly between the main time constant and effective dead time |
| Differential-Algebraic Equation (DAE) Modeling (GEKKO) | Combining first-principles conservation balances with nonlinear parameter estimation from data |
| Willems' Fundamental Lemma & DeePC | Formal condition showing that even data-driven predictive control requires persistently exciting input trajectories |
| Closed-Loop Confounding | Bias caused when an active feedback loop correlates valve moves with unmeasured disturbances during passive logging |

- **Primary Survey Source:** `research/deep-surveys/process-dynamics-system-identification.md`
- **Source SHA-256:** `91c37974762999e53e8a78fc7cf7fcc7cffb2d1a0deee17884fb2c185d7cd2cb`
- **Inspection Scope:** `selected_sections_read` (Volume 1 process dynamics & identification; Skogestad 2003; Beal et al. 2018; Coulson et al. 2019; Starr, Petersen & Bauer 2016)
- **Evidence Boundary:** Safe online excitation always requires operator-defined amplitude limits and plant-specific safety interlocks; models still drift over time as equipment fouls or wears.
