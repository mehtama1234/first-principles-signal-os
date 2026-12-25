# Invention Disclosure IP-02: Real-Time Hard Safety-Filter Wrappers Over Learned AI Controllers

> **Why does this matter from first principles?** Software that predicts text can retry a mistake for free, while software that steers heat, power, flight, or factory machines breaks real hardware on a 1% slip.


> **Notice:** Technical invention disclosure and prior-art engineering analysis for patent counsel review; not legal advice. Every performance figure is reproduced by `labs/lab07_feedback_control_waterbed_limits.py` and `labs/lab05_dmd_koopman_linear_lifting.py`.

---

## Plain-Language Summary of the Problem
Learned controllers — including reinforcement-learning cooling agents for gigawatt AI factories and 50B-parameter robot foundation brains — optimize average performance from historical data, but cannot mathematically guarantee that a single control command will never cross a hard thermal, electrical, or collision wall. Furthermore, any feedback loop on a naturally tipping system obeys a hard conservation law (`lab07`: unstable pole `p = 1` forces a `3.081` mandatory error bulge vs. `0.013` for a self-settling system), meaning aggressive tuning at one speed inevitably creates shaking at another.

## Core Technical Invention (What Changed)
A lightweight, model-agnostic **real-time safety-filter wrapper** that sits between any unexplained AI policy (RL agent, foundation robot brain, or large text AI planner) and the physical actuators:
1. **Separates natural drift from control push** (`lab05`) so the safety layer predicts how the machine moves on its own versus under a brand-new AI command (`9.43e-16` error vs. `1.616` when mixed).
2. **Solves a sub-millisecond minimal-override brake program** at every control step: if the AI's proposed command stays inside the safe set, it passes through untouched; if it would cross a hard wall, the wrapper computes the smallest possible braking adjustment that guarantees forward safety invariance (`h(x) >= 0` at every step).
3. **Logs every override event** with exact safety margin telemetry to retrain the upstream AI policy without ever risking physical hardware.

## Verified Working Embodiment (Deterministic Proof)
- **`labs/lab07_feedback_control_waterbed_limits.py`:** When a reckless nominal controller pushes toward `x = 2.0` past a hard safety wall at `x = 1.0`, the unfiltered system breaches to `1.999` (margin `-0.999`), whereas the safety-filter wrapper brakes smoothly to `1.0000` with **zero breaches across 400 steps** (minimum margin `+5.11e-06`). Also verifies `S + T = 1` to `3.3e-16` and the exact `3.081` unstable-pole waterbed penalty.
- **`labs/lab05_dmd_koopman_linear_lifting.py`:** Separates natural drift from motor push on held-out commands (`9.43e-16` vs. `1.616` error).

## Target CPC Classes & Prior-Art Separation
- **Target CPC Classes:** `G05B 13/02` (adaptive control systems), `G05B 9/02` (safety arrangements for control systems), `G06N 3/092` (reinforcement learning).
- **Prior Art Reviewed:** Standard industrial RL cooling controllers (e.g., feed-forward thermal agents) and general-purpose robot foundation models rely on soft reward penalties or static hard-coded emergency trips (which shut down the plant rather than smoothly hugging the boundary).
- **Claimable Differentiators:**
  1. Model-agnostic minimal-override safety-invariance filter wrapping an arbitrary learned policy with separated drift-vs.-actuation dynamics.
  2. Automatic override telemetry feedback loop that converts near-boundary interventions into offline training constraints without hardware shutdowns.

## Commercial Applicability
Gigawatt AI datacenter liquid cooling & grid load shedding, industrial robotics & humanoids, autonomous drones, and microgrid frequency stabilization.
