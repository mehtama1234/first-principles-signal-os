# Invention Disclosure IP-04: Noise-Immune Online Rule Discovery via Smooth Weighted-Average Integration

> **Why does this matter from first principles?** Software that predicts text can retry a mistake for free, while software that steers heat, power, flight, or factory machines breaks real hardware on a 1% slip.


> **Notice:** Technical invention disclosure and prior-art engineering analysis for patent counsel review; not legal advice. Every performance figure is reproduced by `labs/lab04_sindy_governing_equations.py` and `labs/lab02_fourier_wavelets_multiscale.py`.

---

## Plain-Language Summary of the Problem
Engineers and industrial reusable mapping rules want to discover compact, human-readable operating equations directly from live sensor streams (turbines, batteries, chemical reactors, robotic joints) so they can diagnose wear and predict failures without unexplained networks. However, computing rates of change by subtracting adjacent noisy sensor readings amplifies high-frequency static by orders of magnitude: under realistic `5%` measurement noise, standard pointwise subtraction blows up discovered equation coefficients by **1,006.7%** (`lab04`), rendering online rule discovery unusable on real factory floors.

## Core Technical Invention (What Changed)
A **noise-immune online equation-discovery pipeline** that never differentiates raw noisy sensor data:
1. **Shifts all time-change operations onto smooth, compactly supported bump test functions** (integration by parts / smooth-average weighted averages), averaging out zero-mean sensor shaking before sparse regression ever runs.
2. **Pairs smooth fade-in windowing** (`lab02`: hits the exact `0.500` time-frequency sharpness floor vs. `6.882` for sharp box cuts — **13.7×** less wave-speed splatter) with sparse thresholding to isolate only the true physical terms.
3. **Runs continuously in sliding windows** on edge hardware to detect when a machine's underlying physical coefficients (friction, damping, heat-transfer rate) drift due to wear or fouling.

## Verified Working Embodiment (Deterministic Proof)
- **`labs/lab04_sindy_governing_equations.py`:** Under `5%` measurement noise on a second-order oscillator, shifting derivatives onto smooth bump test curves cuts equation coefficient error **2,455×** — from `1,006.67%` (pointwise finite differences) down to `0.41%` (smooth-average weighted averages).
- **`labs/lab02_fourier_wavelets_multiscale.py`:** Proves smooth Gaussian windows cut time-frequency splatter **13.7×** (`6.882 → 0.500` theoretical floor).

## Target CPC Classes & Prior-Art Separation
- **Target CPC Classes:** `G06F 17/18` (statistical/sparse regression), `G05B 13/04` (model-based adaptive system identification), `G05B 23/02` (predictive maintenance diagnostics).
- **Prior Art Reviewed:** Classical system identification and early sparse equation discovery require clean simulation trajectories or aggressive low-pass pre-filtering (which distorts phase and introduces lag). Almost zero patent filings cover sliding-window smooth-average sparse discovery running on noisy industrial telemetry for live wear-coefficient tracking.
- **Claimable Differentiators:**
  1. Edge-deployable sliding-window smooth-average sparse regression that outputs live human-readable physical wear parameters with `< 1%` error under `5%` raw sensor noise.
  2. Automatic disproof check comparing predicted vs. measured smooth integral balances to flag structural regime changes (e.g., sudden bearing crack or valve stiction).

## Commercial Applicability
Predictive maintenance for turbines, pumps, and HVAC/chiller loops; battery state-of-health (SOH) estimation; and online robot payload/friction recalibration.
