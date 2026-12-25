# Why Past Records Mislead You When Your Own Choices Change What Happens Next

> **Core Limit:** Few Measurements and Broken Readings · **Course:** `princeton-warren-powell-sda-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a pricing or dispatch rule that looks profitable on last year's logs flop when launched live?

Suppose a retail chain tests a new discount rule by replaying last year's sales log and sees higher profit on paper. The week it launches live, profits drop and shelves empty out. Or suppose a ride-share team tests a new driver bonus on last month's trip logs, assuming drivers accept every dispatch, and live wait times spike.

A past log only records what happened under *old* choices. Treating all randomness as one generic error term hides how outside events actually enter a system—especially when your own choice changes customer demand, when suppliers only deliver 8 of the 10 items you ordered, or when rare shocks never appeared in a quiet historical year.

## Why static log replay and single-noise models break

Weeks 3 and 7 of the Princeton course show that "randomness" is not one thing. Replaying a fixed historical log silently assumes three things that fail in live operations:
1. **Your choice does not change what arrives next:** In real pricing, traffic, and clinical trials, customer demand, congestion, and enrollment react directly to your choice. Historical logs have zero records of what would have happened at prices or dispatch rates you never tried.
2. **Orders always execute cleanly:** Asking for 10 units and receiving 8 due to a supplier stockout—or sending a ride request that a driver declines—creates implementation gaps that static logs of completed transactions completely hide.
3. **Point forecasts and averages cover rare shocks:** Replacing full uncertainty with a single average forecast, or clipping rare heavy-tailed spikes out of a backtest, hides the exact extreme events that cause supply-chain and power-grid failures.

## Why sorting uncertainty into twelve distinct classes fixes the sample-support limit

The root bottleneck is **Few Measurements and Broken Readings**: finite historical records lack real examples of how the system reacts to new choices, partial fulfillment, shifting forecasts, and rare extreme shocks. Powell's framework splits uncertainty into **12 distinct classes** so teams build realistic testbeds instead of replaying stale logs:

1. **Measurement errors** in reading the current state (noisy sensors, uncertain counts).
2. **External arrivals** spanning base trends, fast jitter, and slow regime shifts.
3. **Forecast drift** as predictions of future events evolve step by step.
4. **Hidden-state diagnosis** uncertainty (equipment wear, patient health).
5. **Repeated trial noise** across lab or field experiments.
6. **Unknown parameter values** inside the initial system model.
7. **Model-equation mismatch** (such as using a straight line for a curved physical law).
8. **Transition shocks** that perturb known physical equations.
9. **Execution gaps** between what you asked for and what actually happened (ordering 10, receiving 8; driver declines).
10. **Solver variation** from compute cutoffs or approximate search.
11. **Goal ambiguity** in how operators weigh cost against risk and service.
12. **Training-versus-live gap** between the finite samples used to tune a rule and the fresh paths seen after launch.

Separating purely passive events (like rainfall) from choice-dependent arrivals and deliberate experiments forces teams to replace static log replay with structural simulators and test every rule on fresh out-of-sample live paths.

## Where this stops working — and how to disprove it

When outside arrivals truly never depend on your state or choice, stay steady over time, and are densely recorded in past logs (including extreme spikes), plain historical replay gives valid test coverage. Cataloging the 12 classes also tells you *what* your simulator must capture, yet it cannot by itself measure the exact probability of a rare shock that has never occurred yet.

**How to disprove this explanation:** Tune a pricing or dispatch rule strictly on static historical log replay, then deploy it in a live or simulated market where demand reacts to price, orders suffer partial stockouts, or rare demand spikes occur. If static log replay predicts the live payoff within ordinary sampling error, the missing sample-support classes did not matter.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Exogenous Information $W_{t+1}(S_t, x_t)$ | Outside arrivals that may still depend on the current state and your chosen action |
| Prognostic Uncertainty | How a forecast $W_{t,t'}$ of a future event shifts as new information arrives |
| Control (Implementation) Uncertainty | The gap between requested action $x_t$ and realized action $x_t + \varepsilon_t$ (such as stockouts or declined dispatches) |
| Learning vs. Implementation Uncertainty | Variance from finite training samples $W_1, \dots, W_N$ versus fresh deployment draws $\widehat{W}$ |
| Passive vs. Active Information | Outside events that arrive on their own versus data gathered deliberately by running an experiment |

- **Survey Source:** `princeton-warren-powell-sda-concepts-research/research/deep-surveys/03-twelve-uncertainty-classes-and-exogenous-info.md` (`sha256: 0dd5cda391ec0e8095318fdcc3aaec993dc95f6710d3942f4bc0b014bfbd74b6`, `complete_source_read`)
- **Primary Course Notes:** `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (Pages 4–17), `orf-544-week-3-derivative-based-stochastic-optimization.txt` (Pages 28–38), `orf-411-2018-syllabus.txt` (Page 3)
- **Evidence Boundary:** Cataloging the 12 classes diagnoses simulator and backtest blind spots, but does not specify exact tail parameters for unmeasured rare events.
