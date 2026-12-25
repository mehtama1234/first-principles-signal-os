# Why Simple Cutoff Rules Beat Heavy Planners on Millisecond Decisions

> **Core Limit:** Feedback and Delay · **Course:** `princeton-warren-powell-sda-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a simple price cutoff rule beat a heavy future planner when a grid battery must decide in milliseconds?

Suppose a grid battery has to decide every few milliseconds whether to buy electricity, hold, or sell power back to the grid. Running a giant multi-day schedule planner on every tick takes too long and is hard for human grid operators to audit.

Instead, you can write a direct three-zone cutoff rule: charge when the electricity price drops below a low cutoff, hold in the middle band, and discharge when the price rises above a high cutoff. The rule runs in microseconds with zero embedded planning. All the heavy work of handling delayed multi-day profits happens *offline* when you tune the cutoff numbers in a simulator.

## Why naive search and heavy live planners both break

Direct rules look easy to run, yet tuning their numbers is surprisingly tricky because you only see the full payoff *after* a long chain of delayed prices and shocks:
1. **Live planners miss tight millisecond clocks:** Solving a multi-period math program on an embedded edge chip violates microsecond-to-millisecond control budgets.
2. **Coordinate-by-coordinate nudging explodes with rule size:** When a rule has sharp cutoffs or runs inside a complex simulator with no clean formula for slopes, testing one knob at a time takes two full simulator runs per knob on every update step. With many knobs, tuning stalls.
3. **Bad step sizes and starting guesses derail search:** As Week 8 of the Princeton course demonstrates, noisy multi-day scores make standard step updates highly sensitive to both the starting cutoff guess and how fast the step size shrinks; a poor schedule stalls far from the best cutoffs.

## Why two-run simultaneous nudges and matched random paths fix the delay limit

The root limit is **Feedback and Delay**: in sequential rule tuning, you only learn whether early choices paid off after a full episode of delayed outside shocks. Direct rules tuned offline handle that limit with three mechanisms:

1. **Move all tuning offline so live execution stays instant:** Direct mappings—lookup tables, buy/sell threshold rules, weighted-sum rules, or small neural rules—skip embedded optimization completely during live decisions. They execute in microseconds and stay easy for operators to inspect.
2. **Reuse the exact same random price path when comparing nearby rules:** Testing two slightly different cutoffs on two *different* random weather or price paths buries the real difference under random luck. Feeding the exact same simulated sequence into both runs cuts comparison noise sharply.
3. **Nudge all knobs at once in just two runs:** Instead of running `2p` separate simulations to test `p` knobs one by one, simultaneous random nudging shifts every knob together in one positive run and one opposite run. That gives a usable slope estimate in **just two simulator runs regardless of how many knobs exist**. For low-dimensional single-peak surfaces, noisy golden-ratio bracket search offers a derivative-free alternative.

## Where this stops working — and how to disprove it

Direct cutoff and weighted-sum rules break down when a decision is a large bundle of linked choices bound by tight, shifting limits—such as scheduling routes for an entire airline fleet or scheduling hundreds of power-plant switches at once. On bumpy, multi-peak noisy surfaces, offline rule search also gives no guarantee of finding the single global peak without careful starting points and step-size tuning.

**How to disprove this explanation:** Compare a tuned charge/discharge cutoff rule against a full embedded optimization solver on a fast low-dimensional battery trading task. If the cutoff rule cannot run faster at decision time, or if two-run simultaneous nudging with matched random paths and tuned step sizes fails to beat random cutoff guessing, this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Policy Function Approximation (PFA) | A direct state-to-action rule (lookup table, price threshold, linear rule, or neural net) with no embedded optimization solver |
| Policy Search | Tuning a rule's parameters $\theta$ offline by maximizing expected cumulative payoff across simulated episodes |
| Common Random Numbers (CRN) | Testing two nearby parameter settings against the exact same simulated sequence $\omega$ to cut comparison noise |
| Simultaneous Perturbation Stochastic Approximation (SPSA) | Nudging all $p$ parameters together in two opposite simulator runs to estimate the slope in 2 evaluations instead of $2p$ |
| Noisy Fibonacci Search | A derivative-free bracket search for low-dimensional single-peak noisy objectives |

- **Survey Source:** `princeton-warren-powell-sda-concepts-research/research/deep-surveys/04-policy-function-approximations-and-policy-search.md` (`sha256: d5a9b85854b95d93eaf903eb998ca2724dfc25e72d22654e0c7c1324f601759a`, `complete_source_read`)
- **Primary Course Notes:** `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (Pages 4–44), `orf-544-week-3-derivative-based-stochastic-optimization.txt` (Pages 71–77)
- **Frontier Note:** `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`
- **Evidence Boundary:** Offline policy search improves local rule parameters, but on multi-peak noisy surfaces it does not guarantee global optimality without good starting points and step-size schedules.
