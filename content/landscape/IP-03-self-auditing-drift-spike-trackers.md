# Invention Disclosure IP-03: Self-Auditing, Spike-Immune Sensor Fusion for GPS-Denied Navigation & Asset Diagnostics

> **Why does this matter from first principles?** Software that predicts text can retry a mistake for free, while software that steers heat, power, flight, or factory machines breaks real hardware on a 1% slip.


> **Notice:** Technical invention disclosure and prior-art engineering analysis for patent counsel review; not legal advice. Every performance figure is reproduced by `labs/lab08_observability_kalman_validation.py` and `labs/lab03_sparsity_compressed_sensing.py`.

---

## Plain-Language Summary of the Problem
Over **1,500 commercial flights daily** now experience GPS jamming or spoofing, and factory/power-plant sensors routinely emit corrupted spikes. Conventional state trackers fail in two silent ways: (1) when a tracker becomes overconfident in its own math forecast (`Q = 0`), its internal uncertainty shrinks to zero and it **stops listening to fresh sensor fixes** (`lab08`: position drift explodes to `4.39` while its self-check score blows up to `409,373` vs. ideal `2.0`); and (2) standard squared-error fitting lets just `10%` broken sensor spikes drag the estimated trend off by **75.02%** (`lab03`).

## Core Technical Invention (What Changed)
A **self-auditing, spike-immune estimation engine** for edge navigation and industrial diagnostics that:
1. **Runs a continuous live consistency audit** comparing predicted innovation spread against actual sensor mismatch errors — automatically detecting covariance collapse and adapting process-noise floor (`Q > 0`) before the tracker can go blind to real measurements.
2. **Replaces squared-error outlier scoring with linear absolute-distance (plain-distance) mismatch errors rejection** inside the measurement update, preventing single or burst sensor glitches (`>= 10%` corruption) from pulling the state estimate off course.
3. **Verifies ability to tell what is happening inside from outside readings rank in real time** when switching between GPS, inertial, magnetic-map, or vibration channels so blind directions are flagged immediately instead of silently extrapolated.

## Verified Working Embodiment (Deterministic Proof)
- **`labs/lab08_observability_kalman_validation.py`:** Under unmodeled wind/acceleration drift, a zero-`Q` overconfident tracker drifts to `4.39` RMSE (`NEES = 409,373`), whereas calibrated `Q > 0` self-auditing cuts drift **14×** to `0.314` (`NEES = 1.78`, right next to ideal `2.0`).
- **`labs/lab03_sparsity_compressed_sensing.py`:** Under `10%` gross corrupted readings, plain absolute cost keeps slope error at `0.50%` vs. `75.02%` for squared error — a **150×** improvement.

## Target CPC Classes & Prior-Art Separation
- **Target CPC Classes:** `G01C 21/16` (inertial/hybrid navigation), `G01S 19/49` (GPS-assisted/denied fusion), `G05B 23/02` (fault diagnostics), `G06N 7/01` (probabilistic estimation).
- **Prior Art Reviewed:** Classical fixed-covariance sensor-blending filters (e.g., `US5051751A`) and standard magnetic-navigation pipelines assume known, stationary noise statistics and Gaussian mismatch errors, breaking silently under unmodeled vehicle disturbances or spoofing bursts.
- **Claimable Differentiators:**
  1. Coupled live consistency-audit governor (self-check score-triggered adaptive `Q` floor) + plain-distance spike-rejection gate inside a single real-time navigation/diagnostic loop.
  2. Explicit ability to tell what is happening inside from outside readings-rank health monitor that degrades gracefully across multi-modal sensors (GPS → magnetic map → inertial).

## Commercial Applicability
GPS-denied aviation & UAS navigation (SandboxAQ/Q-CTRL segment), autonomous maritime/defense vehicles, and continuous vibration/acoustic plant monitoring (Augury/Gecko segment).
