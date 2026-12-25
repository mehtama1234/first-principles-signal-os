# Why Flattening Value Curves Let Planners Allocate Expiring Blood Bags and Fleets Without Giant Tables

> **Core Limit:** Waiting and Moving Data · **Course:** `princeton-warren-powell-sda-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a blood bank or freight railroad value thousands of stock combinations without checking every possible inventory list?

Suppose a regional blood network manages **8 blood types** across multiple hospitals, **42 days of shelf life**, and fresh versus frozen stock—with strict medical substitution rules (such as type O-negative serving as a universal donor while infants cannot accept substitutes). Or suppose a freight railroad like Norfolk Southern or an electric-vehicle fleet manages thousands of vehicles spread across dozens of cities and battery levels.

Every day, the planner must decide which units to use or move today and which to hold for tomorrow before blood expires or demand spikes. Building a lookup table over every possible combination of stock counts explodes beyond any computer's memory. Yet physical stock follows a simple, powerful shape: each extra unit held in the same bucket helps less than the unit before it.

## Why flat tables, myopic dispatch, and neural value predictors break on multi-bucket stock

The Princeton Blood Management and Week 11 lectures show why standard shortcuts fail on multi-attribute resource networks:
1. **Combination tables explode exponentially:** Counting units across dozens or thousands of type-location-age buckets makes flat state tables impossible to store or visit.
2. **Zero-future-value dispatch wastes critical stock:** Minimizing only today's shipping cost uses up universal O-negative blood or drains busy city hubs today, leaving tomorrow's emergencies uncovered.
3. **Unstructured neural networks cannot sit inside hard flow solvers:** A large fleet or blood bank must strictly obey flow conservation and medical substitution rules at every step. You cannot plug an arbitrary curved neural network cleanly into a fast straight-line dispatch solver, and raw noisy slope updates can break the natural decreasing-return shape.

## Why piecewise-sloped curves and stabilized cutting planes fix the waiting-or-moving limit

The root limit is **Waiting and Moving Data**: every choice holds or moves physical units that age toward expiration or shift across a network, so the solver needs the exact future opportunity cost of each extra unit. Exploiting diminishing marginal returns solves this at industrial scale without AI chips:

1. **Replace giant tables with one flattening curve per stock bucket:** Approximate the future value of the post-decision stock list as a sum of simple piecewise-straight curves—one curve for each blood type, age, or city hub—where each extra unit adds a smaller slope than the previous unit.
2. **Plug those slopes straight into a fast straight-line solver:** Because a flattening piecewise-straight curve is made of flat straight segments, it embeds directly inside the daily dispatch solver. The solver respects every hard flow-conservation and substitution rule in polynomial time, moving units from low-slope surplus buckets to high-slope scarce buckets until marginal values balance.
3. **Keep slopes ordered after every simulated update:** Naive noisy dual-slope updates can accidentally make the 5th unit look worth more than the 4th. Simple projection rules (such as knob-free leveling or range-shrinking updates) restore strictly decreasing slopes after each simulated day.
4. **Add stabilized cutting planes when buckets interact tightly:** When multiple resource buckets interact strongly across locations or substitution rules, forward-backward cutting planes approximate the joint future value from above, and adding a small penalty against jumping too far from the prior stock level tightens the bound sharply. On large multi-battery and fleet problems, separate flattening curves often settle even faster than joint cutting planes.

## Where this stops working — and how to disprove it

Separate per-bucket curves miss strong cross-bucket interactions when tight substitution or multi-location coupling dominates—requiring non-separable cutting planes instead. In addition, hard fixed setup charges (such as paying a flat fee to open a depot or start a generator) create jumps that break smooth straight-line marginal slopes.

**How to disprove this explanation:** Run a multi-period perishable blood-allocation or fleet-repositioning test comparing a myopic daily solver (zero future value) against the exact same daily solver equipped with learned flattening marginal slopes. If the flattening-slope solver fails to cut expirations, shortages, or total cost over the myopic baseline, the value-of-slopes claim is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Separable Piecewise-Linear Concave VFA (SPWL) | Approximating post-decision future value as a sum of diminishing-slope curves $\sum_a \bar{V}_{ta}(R_{ta}^x)$ embedded directly inside a Linear Program |
| CAVE / Leveling / SPAR | Slope-projection methods that keep marginal values decreasing ($v_{ta}(0) \ge v_{ta}(1) \ge \dots$) so the LP stays concave |
| Regularized SDDP & Benders Cuts | Forward-backward cutting planes $\bar{V}_t(R_t^x) \le \theta_t + \langle \pi_t, R_t^x \rangle$ with Asamov–Powell regularization against wild resource jumps |
| Blood Management & Freight Fleet Allocation | High-dimensional vector resource problems (8 ABO/Rh blood types, 42-day shelf life, Norfolk Southern rail, EV fleets) |

- **Survey Source:** `princeton-warren-powell-sda-concepts-research/research/deep-surveys/11-vector-resource-allocation-and-piecewise-vfas.md` (`sha256: 728a236fa32faac7feccf24bc4c59d42350f883736282e79e59c8ee29572356d`, `selected_sections_read`)
- **Primary Course Notes:** `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-second-half.txt` (`sha256: ae49dcc0d08a79f77a19cc8e221b4b139e160125fd3d05a1598a2e6c83c4d902`, Pages 182–208) and `orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt` (`sha256: 5f5601774b6572332fdd5cd0067a584f4da8c1e74e7dcd43e26222635e2f9fc2`, Pages 60–77, 174–185)
- **Frontier Source:** `raw-material/frontier-sources/rlso-20-chapter-architecture-and-convex-adp.md` (`sha256: 199b073eb66072e137a278a1ead41df0cb6f047e2c8feaada73751fff9130ae4`)
- **Evidence Boundary:** Separable concave curves do not prove exact non-separable optimality under tight cross-attribute substitution or fixed non-convex setup charges.
