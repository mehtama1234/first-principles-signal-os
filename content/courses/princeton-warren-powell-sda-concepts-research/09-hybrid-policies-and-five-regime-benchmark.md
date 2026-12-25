# Why No Single Decision Rule Wins Across All Five Energy-Storage Worlds

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `princeton-warren-powell-sda-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does the exact same grid battery need a completely different decision rule when weather or electricity prices change character?

Suppose a utility operates one physical grid-scale battery that can charge, hold, or sell power under changing wind, customer load, and electricity prices. Teams often argue endlessly over whether simple cutoff rules, rolling planners, or learned value tables are "the best" method for battery control.

Powell and Meisel settled that debate by building **five distinct test worlds** from the *exact same* battery model and testing all four fundamental decision-rule families. The result was decisive: each pure family wins in one specific world—and when prices and wind are noisy, shifting, and hard to forecast all at once, **a blended rule beats every pure rule**.

## Why every pure decision rule breaks outside its home regime

Every pure rule leans on one shortcut, and that shortcut turns into a liability as soon as the market shifts:
1. **Simple price cutoffs win only with steady, spiky prices (World 1):** When electricity prices have wild, heavy-tailed spikes around a steady pattern, buying below a low cutoff and selling above a high cutoff captures spikes without trusting noisy forecasts. Yet fixed cutoffs ignore daily load cycles and shifting regimes.
2. **Cushioned straight-line schedules win with steady, moderate noise (World 2):** Optimizing over a horizon with tunable upper and lower storage bounds hedges moderate steady price and wind swings cleanly, yet still struggles when forecasts degrade and daily patterns shift.
3. **Time-indexed value tables win when forecasts are bad (World 3):** When loads vary across the day and wind forecasts are inaccurate, learning a piecewise-sloped value curve for stored energy directly from simulation avoids trusting bad forecasts—yet value tables lag behind when regimes shift suddenly.
4. **Plain rolling forward planners win only when forecasts are accurate (World 4):** In low-noise worlds with accurate forecasts, a clean rolling schedule plans accurately with zero extra bias. As soon as wind forecasts turn noisy, a plain forward planner over-commits to false predictions and gets burned.

## Why blending a forward planner with a tuned safety cushion fixes the wrong-score limit

The root limit is **Wrong Score vs. Real Goal**: every pure rule optimizes a simplified stand-in (a fixed price cutoff, a single point forecast, or a static value curve). In **World 5**—where electricity prices and wind are both noisy, forecasts have errors, and patterns shift over time—every single pure stand-in drifts away from true long-run profit.

Blended rules neutralize each other's weak spots:
- **Forward planner + tuned safety cushion:** Run a fast rolling-horizon schedule to track time-varying forecasts, while embedding tunable upper/lower reserve bounds or forecast multipliers tuned in a simulator against true realized profit. This turns the manual safety margins grid operators already add by hand into a calibrated, simulator-verified rule.
- **Value table + fast price cutoff:** Use a time-indexed value curve to track daily load shifts while letting a fast price-cutoff rule react instantly to extreme real-time price spikes.
- **Cushioned short plan + fast cutoff:** Keep a short-horizon cushioned schedule for linked limits while delegating rapid switching to a threshold rule.

As Week 7 summarizes on page 84, any decision rule might be best depending on the data. Diagnosing noise level, spike severity, forecast error, and time drift tells you which pure rule or blend matches reality.

## Where this stops working — and how to disprove it

Blended rules add tuning effort and require a realistic simulator that captures actual shifting dynamics. In calm, low-noise worlds with highly accurate forecasts (World 4), a plain rolling forward planner already suffices without extra tuning knobs. And if market dynamics shift faster than you can re-tune the cushion in simulation, even a blended rule falls behind.

**How to disprove this explanation:** Run all four pure rule families across all five regimes of the same energy-storage test. If any single pure family—such as a plain rolling point-forecast planner or a single price-cutoff rule—earns the highest share of hindsight-optimal profit across all five regimes without blending or switching, this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Four Universal Policy Classes (PFA, CFA, VFA, DLA) | Direct rules, buffered optimization models, learned value-of-state curves, and rolling forward lookaheads |
| Five-Regime Energy Storage Benchmark (Powell & Meisel) | Five test regimes built from one battery model where PFA, CFA, VFA, DLA, and a hybrid each win in their matching regime |
| DLA+CFA Hybrid | A rolling-horizon deterministic lookahead augmented with simulator-tuned upper/lower reserve bounds $(u, l)$ or forecast multipliers |
| VFA+PFA Hybrid | A time-indexed piecewise-linear concave value function paired with fast price-threshold rules for extreme spikes |

- **Survey Source:** `princeton-warren-powell-sda-concepts-research/research/deep-surveys/09-hybrid-policies-and-five-regime-benchmark.md` (`sha256: dd09bb529a623a4290503a9a789772dde9a49b07782a452d1936f0b90c939b59`, `selected_sections_read`)
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (`sha256: be4a508cec4650818d68fdd83c8b97ce7ef9aca194b4c154c238f8ef6b4b8425`, Pages 76–85)
- **Frontier Source:** `raw-material/frontier-sources/rlso-20-chapter-architecture-and-convex-adp.md` (`sha256: 199b073eb66072e137a278a1ead41df0cb6f047e2c8feaada73751fff9130ae4`)
- **Evidence Boundary:** Benchmark proves regime dependence empirically across the five worlds, without a closed-form theorem predicting exact regime cutoffs without simulation.
