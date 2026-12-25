# Why Rolling Schedules Keep Re-Planning Every Hour Instead of Trusting One Long Forecast

> **Core Limit:** Hard Physical Boundary Law · **Course:** `princeton-warren-powell-sda-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a microgrid controller plan 24 hours ahead, run only the first hour, and throw the rest of the plan away?

Suppose a microgrid manager schedules battery charging and power dispatch for the next 24 hours, locks in only the very first hour, and then discards hours 2 through 24 to re-solve from scratch an hour later. To an outsider, throwing away 23 hours of planned work every single hour looks wasteful.

In reality, no forecast stays right for 24 hours. Wind shifts, power prices jump, and equipment trips. Planning ahead over a moving window keeps the current hour from violating coupled physical limits later in the day, while taking only the first step lets the controller react the instant real weather and prices differ from the forecast.

## Why one-shot long plans and exact full-future trees both break

Week 12 of the Princeton course separates the **true base problem** from the **temporary lookahead model** built at time `t`. Both naive extremes fail:
1. **Static long plans crash into physical limits:** Solving one 30-day schedule at the start of the month and following it blindly pushes batteries empty or leaves customer demand unmet as soon as real arrivals drift away from early guesses.
2. **Exact multi-stage future models cannot finish on time:** Modeling every future random branch over the full horizon explodes computationally.
3. **Blind end-of-window cutoffs drain reserves:** If a 24-hour planning window ends with zero value placed on leftover battery charge at hour 24, the solver happily empties the battery right before the cutoff, leaving hour 25 defenseless.

## Why five structured simplifications and selective tree search fix the boundary limit

The root bottleneck is a **Hard Physical Boundary Law**: a planner must enforce coupled physical limits across time (battery capacity, grid lines, crew schedules) while keeping each hourly solve fast enough to run live. Rolling lookahead planning achieves this through five explicit simplifications of the future window:

1. **Shorten the planning window:** Plan over a limited moving stretch (`t` to `t + H`) instead of the entire month or year.
2. **Collapse future stages:** Simplify multi-stage future reactions into a two-stage "now versus later" plan.
3. **Replace full branching with forecasts or small samples:** Use a single rolling point forecast or a small sampled set of scenarios instead of every possible branch.
4. **Coarsen time or grid steps:** Group fine minutes into hourly blocks further out in the window.
5. **Drop secondary tracking variables:** Ignore evolving forecast-update variables inside the temporary lookahead window while keeping them in the true base system.

For discrete choices with huge uncertainty states—such as Powell's **Hurricane Sandy emergency storm response** example, where crews track both reported outages and unknown uncalled outages—selective forward tree search expands promising branches, uses a fast default rule to peek ahead, and updates upstream choices without enumerating the entire belief space.

## Where this stops working — and how to disprove it

A plain rolling planner using single-number point forecasts still runs too close to physical limits whenever real outcomes swing asymmetrically or extreme spikes hit—unless paired with reserve buffers or end-of-window leftover value rules. Selective forward tree search handles huge hidden-state beliefs cleanly, yet as Week 12 notes on page 66, it breaks down when the number of discrete actions at each step is large.

**How to disprove this explanation:** Simulate a 30-day microgrid or inventory schedule under real forecast errors. Compare a single static 30-day plan, a plain rolling point-forecast window, and a reserve-guarded rolling window. If the static plan avoids empty-battery boundary violations as well as rolling re-planning, or if an unguarded point-forecast window matches a reserve-guarded window under asymmetric forecast errors, this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Direct Lookahead Approximation (DLA) | Solving a simplified temporary future model (tilde variables $\tilde{S}_{t,t'}, \tilde{x}_{t,t'}, \tilde{W}_{t,t'}$), executing only $x_t$, and re-solving next step |
| Deterministic Lookahead / Model Predictive Control (Det-DLA / MPC) | Rolling-horizon lookahead replacing future uncertainty with point forecasts |
| Five Lookahead Approximations | Horizon truncation, stage aggregation, outcome aggregation/sampling, discretization, and dimensionality reduction |
| Monte Carlo Tree Search (MCTS) | Selective discrete-action tree expansion with UCB branching, fast rollout simulation, and backpropagation (illustrated on Hurricane Sandy storm response) |

- **Survey Source:** `princeton-warren-powell-sda-concepts-research/research/deep-surveys/07-direct-lookahead-and-rolling-forecasts.md` (`sha256: 4356bb96f7bc4f73f6a27bcd5b843cc51005a3173fb90eaf028ae6ff32c0c481`, `selected_sections_read`)
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-12-lookahead-policies.txt` (`sha256: 7ff3b7f0437f153880589fc908e9e59c6c36ae9e4e0af62f73e71380c92301fb`, Pages 1–13, 62–77)
- **Frontier Source:** `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md` (`sha256: ca6634b64da3722b1ce70a70b6e43fa4caeab2921f28c456a4b28e2568f400a6`)
- **Evidence Boundary:** Does not establish that deterministic rolling lookahead is optimal when forecast errors are asymmetric or extreme tail events dominate.
