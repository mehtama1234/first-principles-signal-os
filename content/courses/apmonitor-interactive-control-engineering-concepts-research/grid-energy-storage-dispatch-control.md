# Why Chasing Peak Power Prices Leaves a Grid Battery Empty During a Crisis

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can maximizing daily battery revenue leave the power grid exposed during a sudden generator trip?

A modern power grid runs on two completely different clocks at the same time. Every second, power supply must match demand so the grid's electrical pace stays steady. Across each day, operators also buy cheap electricity during sunny or windy hours and sell it back during evening price peaks.

If a daily battery planner chases peak energy prices alone, it drains the battery all the way to 0% during expensive evening hours or fills it to 100% during midday solar surplus. The moment a generator trips offline, an empty battery has zero charge left to push power into the grid within milliseconds, and a full battery has zero room left to absorb a sudden surplus.

## Why Separate Daily Profit and Fast Grid Loops Break Together

Treating hourly profit and sub-second stability as separate jobs creates a direct conflict between the score being maximized and the real physical goal of keeping the grid alive:

- **Empty reserve headroom:** As wind and solar inverters replace heavy spinning turbines, the grid loses natural rotational inertia. Batteries become the fastest resource available to arrest a sudden grid speed drop, yet pure price-chasing drains the exact reserve charge needed for that emergency.
- **Hidden battery wear:** Deep daily cycling without pricing cell degradation quietly destroys long-term battery life in exchange for small short-term price gains.
- **Cross-timescale hardware cliffs:** The same two-clock tension appears in other energy plants. In a gas-engine combined heat and power unit, one fuel valve moves electrical power in seconds while recovered heat settles in minutes, dumping temperature swings into the heating loop unless a heat-storage tank sits between them. In a solid oxide fuel cell, electrical current can jump in a fraction of a second while the hydrogen reformer lags by seconds; pulling current faster than hydrogen arrives starves and permanently damages the cell stack.

## Why Protecting Reserve Bands Inside the Daily Plan Fixes the Score Gap

Co-optimized energy control resolves the **Wrong Score vs. Real Goal** limit by uniting both clocks inside one shared plan:

- **Fast local reflexes run in milliseconds:** Fast local power rules push or absorb power in proportion to any sudden drop in grid electrical pace, while current-rate limiters or small backup batteries tie fuel-cell current directly to real hydrogen flow so the stack never starves.
- **Protected charge bands block price-chasing from going dry:** The slow hourly planner optimizes daily buying and selling only inside a middle band of battery charge, keeping hard upper and lower reserves off-limits so fast emergency reflexes always have room to act.
- **Cycle-wear costs enter the daily score:** Pricing battery degradation directly inside the dispatch plan stops the controller from thrashing cells for tiny price ripples.

## Where This Stops Working — and How to Disprove It

A battery reserve band only covers the energy stored inside that band. If a major power-plant outage lasts longer than the battery's reserved energy duration, slower spinning or thermal backup generators must still ramp up to carry the load. On grids with abundant backup turbines and high rotational inertia, the required battery reserve band can be smaller.

**Disproof test:** Run a grid-battery simulation with a sudden generator trip right at the end of an evening peak price window. If an unconstrained price-chasing battery drained to 0% charge catches the sudden grid dip as cleanly as a battery with a protected reserve—without tripping relays or losing long-term cell life—then this explanation fails.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| --- | --- |
| Primary Frequency Droop ($P_{\text{reg}} = -K_f \Delta f$) | A fast local rule that injects or absorbs power in proportion to a grid frequency dip within milliseconds |
| State-of-Charge (SOC) Reserve Band | Protected upper and lower battery charge zones kept off-limits to hourly price chasing |
| Economic MPC / Co-Optimized Dispatch | A slow hourly planner that schedules energy sales, reserve headroom, and cycle-wear cost inside one shared objective |
| Solid Oxide Fuel Cell (SOFC) Fuel Starvation | Permanent cell-stack damage caused when fast electrical current outruns a slower hydrogen reformer |
| Gas Engine CHP Timescale Coupling | One fuel valve driving fast electrical output (seconds) and slow recovered heat (minutes) |
| Data-Enabled Predictive Control (DeePC) | Predictive control for grid-connected power converters built directly from measured input-output data |

- **Primary Survey Source:** `research/deep-surveys/grid-energy-storage-dispatch-control.md`
- **Source SHA-256:** `121e66efa6d80da37ad9a664a4c227a350081723a3ac0478ebbbd9b6f1963c66`
- **Inspection Scope:** `selected_sections_read` (Volume 17 energy conversion & storage, Volume 1 grid frequency, Ellis et al. 2014/2016, Coulson et al. 2019, Beal et al. 2018)
- **Evidence Boundary:** Single-battery reserve models do not capture full transmission-line congestion or multi-operator power-market clearing rules.
