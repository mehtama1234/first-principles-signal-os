# Why an Overconfident Tracker Stops Listening to Fresh GPS Readings

- **Fundamental Limit:** Stand-In Score vs. True Goal Gap (`incentive_or_proxy_gap`) & Hidden Information (`information`)
- **Verification Scripts:** `labs/lab08_observability_kalman_validation.py`, `scripts/disproof_lab/exp_11_kalman_q_divergence.py`
- **Review Gate:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why Telling a Tracker Your Physics Rule Is Exact Makes It Ignore Live Sensors

A navigation tracker estimates a vehicle's position by blending two clues every second. First, it predicts motion using its physics rule. Second, it reads a fresh, slightly noisy GPS fix.

In a classic failure, the tracker reports 1-meter confidence while the real vehicle drifts 50 meters off course, even though GPS works fine. This raises two practical questions:

1. Why does assuming zero unknown pushes make a tracker stop listening to GPS?
2. Why can a learned model score near-perfect on seen data while failing badly on unseen runs?

---

## How Keeping Realistic Motion Doubt Forces a Tracker to Keep Listening to Fresh Sensors

### Why does zero model uncertainty make a tracker go blind?

Every second, the tracker weights fresh GPS against its own physics guess using one simple ratio: model uncertainty divided by model uncertainty plus GPS static.

If you tell the tracker that your physics rule has zero unknown pushes, every new reading shrinks its internal model uncertainty toward zero. Once model uncertainty hits zero, GPS weight drops to zero too. From then on, the tracker ignores live GPS completely and proudly reports tiny false error bars while wind pushes the vehicle off course.

Admitting a realistic nonzero allowance for unmodeled wind and bumps keeps model uncertainty alive. The tracker keeps listening to GPS and keeps its error bars honest.

### Why can no software recover a hidden state invisible to sensors?

Before building any tracker, check whether two different internal states produce identical sensor logs over time. If they do, no math trick can separate them. You must move or add sensors first.

### Why does chasing training scores fool models the same way?

A tracker that trusts its own formula over fresh GPS mirrors a model graded only on seen training points. Testing on held-out unseen runs and checking whether reported error bars match real errors is the only honest check.

---

## Where Even a Self-Checking Tracker Cannot Recover Unmeasured Directions

Setting the unknown-push allowance too high makes the tracker trust noisy GPS too much, letting static shake the estimate. Standard straight-line trackers also struggle when motion bends sharply or when GPS glitches inject giant outlier jumps.

---

## Measured Tracker Drift: Zero Motion Doubt vs. Live Self-Checked Doubt

| What Was Tested | Overconfident Baseline (Zero Push Allowance) | Tuned Uncertainty Fix | Measured Result |
| :--- | :--- | :--- | :--- |
| **Position Tracking Error** | Average drift error **4.39** (loses vehicle) | Average drift error **0.314** (locked on vehicle) | **14×** lower tracking error |
| **Error-Bar Honesty Score** | Honesty score **409,372.9** (wildly overconfident; ideal is **2.0**) | Honesty score **1.78** (honest, calibrated bars) | **230,000×** more honest uncertainty |

---

## Five-Step Cause Chain: From Zero Model Doubt to Ignoring Fresh GPS

1. *Why did the zero-allowance tracker drift to 4.39 position error?* Its internal uncertainty collapsed to zero, causing it to ignore fresh GPS updates.
2. *Why did its error-bar honesty score explode to 409,372.9?* The tracker kept shrinking its claimed error bars while actual drift grew larger every step.
3. *Why did admitting realistic unknown pushes cut position error 14× to 0.314?* Nonzero push allowance kept GPS weight positive so live fixes corrected wind drift every step.
4. *Why did the honesty score land at 1.78 near the ideal value of 2.0?* Realistic uncertainty kept reported error bars matched to actual tracking errors.
5. *What bottom limit does this hit?* Stand-In Score vs. True Goal Gap — internal confidence scores lie whenever unmodeled reality is assumed away.

---

## Exact Disproof Test for Tracker Overconfidence and Sensor Blind Spots

Run a tracker with zero unknown-push allowance versus realistic push allowance on a vehicle pushed by small unmodeled wind. If zero allowance tracks closer and keeps error-bar honesty near 2.0, this explanation is wrong.

---

## Formal Names & Pinned Sources

- **Transcript corpus:** `raw-material/youtube/transcripts/control-bootcamp/clean/` and `raw-material/youtube/transcripts/intro-to-data-science/clean/` (20 lectures).
- **Validated lecture briefs:** `analysis/why-ladder/cb-016-observability.md`, `analysis/why-ladder/cb-018-kalman-filter.md`, `analysis/why-ladder/cb-021-kalman-filter-matlab.md`, `analysis/why-ladder/ids-001-overview.md`, `analysis/why-ladder/ids-011-cross-validation.md`, `analysis/why-ladder/ids-015-neural-networks-caveats.md`.
- **Verification scripts:** `labs/lab08_observability_kalman_validation.py`, `scripts/disproof_lab/exp_11_kalman_q_divergence.py`.

> **Paper names (optional reference):** Observability, Kalman Filter, Process Noise Covariance (Q), Normalized Estimation Error Squared (NEES), Cross-Validation.
