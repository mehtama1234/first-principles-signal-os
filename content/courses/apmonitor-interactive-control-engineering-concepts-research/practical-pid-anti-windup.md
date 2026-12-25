# Why a Maxed-Out Valve Makes Standard Controllers Overshoot Long After the Upset Ends

> **Core Limit:** Hard Physical Boundary Law · **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a controller that hits a full-open valve keep overshooting long after the upset ends?

Three-term regulatory controllers run roughly 98% of the control loops in a median chemical plant. Yet most real-world failures come not from the basic formula, but from hitting a **Hard Physical Boundary Law**: every real valve, heater, or engine throttle stops at 0% closed and 100% open.

When a car on cruise control climbs a steep hill, the throttle pins at 100% wide open while road speed still dips below target. A naive controller keeps adding that ongoing speed error into its internal running sum. Even after the car crests the hill and speed returns to target, that bloated memory holds the throttle pinned at 100% until sustained overspeed finally unwinds it—launching the car far past its target speed.

## Why Naive Implementation Breaks on Real Valves and Changing Loads

Audits across more than 600,000 monitored industrial loops show that hardware limits and basic implementation flaws cause far more plant loss than missing complex algorithms:

- **Hidden memory buildup at stops:** Whenever a valve sits pinned at 0% or 100%, the commanded push and the actual physical valve position separate. Unchecked error memory keeps growing for as long as the stop lasts, turning a brief upset into a long overshoot.
- **Target-step spikes and sensor noise:** Taking the rate of change of the error creates a sharp valve kick every time a plant engineer types a new target, and amplifies raw sensor jitter.
- **Shifting physical strength:** In automobile cruise control, air drag grows with speed squared, shrinking both response strength and settling time at highway speeds. In acid-base neutralization, strength shifts by orders of magnitude near neutral pH 7. One fixed tuning that sits calmly at one operating point swings wildly at another.

## Why Clamping Memory to the Real Valve Fixes the Boundary Limit

Four practical engineering changes keep everyday loops calm across hard stops and changing loads:

- **Tie error memory to the real valve position:** Using back-calculation tracking—feeding the gap between desired command and actual clamped valve position back into the running sum—or computing incremental step changes directly from the real clamped valve stops internal memory from ever growing past 0% or 100%.
- **Differentiate only the filtered measurement:** Measuring rate of change on the smoothed sensor reading rather than the error removes violent kicks when operators change targets.
- **Tune around one transparent speed knob:** Setting desired response speed no faster than the plant's travel delay prevents rapid sensor jitter from being amplified and avoids slamming valves needlessly into their stops.
- **Schedule gains where physics bends:** Adjusting tuning smoothly with road speed or chemical pH keeps loop behavior steady across wide operating ranges.

## Where This Stops Working — and How to Disprove It

Memory clamping cannot create extra physical power when a valve or engine is simply too small for the load. Nor can any software algorithm fix a mechanically sticky or worn valve that grabs and jumps in repeated limit cycles; mechanical valve maintenance is required.

**Disproof test:** Drive a cruise-control or valve-control loop into 100% full-open saturation for 30 seconds during a heavy load step. If a naive unclamped controller recovers with the same settling time and overshoot as one using back-calculation memory clamping—without staying pinned past target—then this explanation fails.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| --- | --- |
| Proportional-Integral-Derivative (PID) Control | Standard three-term regulatory loop accounting for roughly 98% of loops in a median chemical plant |
| Integral Windup | Runaway buildup of past-error memory while a valve or throttle sits pinned at 0% or 100% |
| Back-Calculation Anti-Windup & Velocity-Form PID | Bleeding away excess memory from the command-vs-actual gap, or adding incremental moves directly to the clamped valve position |
| Derivative on Measurement | Computing rate-of-change action from the filtered sensor signal so setpoint steps do not kick the valve |
| SIMC Tuning Rules ($\tau_c \ge \theta$) | Analytic tuning distilled to one response-speed knob bounded by process travel delay |
| Bode Waterbed Effect & Valve Stiction | Fundamental noise-amplification trade-off when pushing speed too hard, and mechanical valve friction requiring hardware repair |

- **Primary Survey Source:** `research/deep-surveys/practical-pid-anti-windup.md`
- **Source SHA-256:** `5b0002d6903ba8e2175d7f5ba1e97fc42c0ad1032f2a6fc10f9ffc23562fe15a`
- **Inspection Scope:** `selected_sections_read` (Volume 2 practical PID control; Skogestad 2003; Åström 2000; Desborough & Miller 2002; Starr, Petersen & Bauer 2016 across >600,000 loops)
- **Evidence Boundary:** Analytic tuning rules and anti-windup blocks do not eliminate limit cycles caused by mechanical valve stiction or large nonlinear gain jumps without hardware maintenance and gain scheduling.
