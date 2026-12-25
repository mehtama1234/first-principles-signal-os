# Why Plain Distance Ignores Broken Sensor Spikes and Rebuilds Mostly-Zero Signals

- **Fundamental Limit:** Missing Data Coverage (`sample_support`)
- **Verification Scripts:** `labs/lab03_sparsity_compressed_sensing.py`, `scripts/disproof_lab/exp_06_qr_sensor_placement.py`, `scripts/disproof_lab/exp_07_compressed_sensing_l1.py`
- **Review Gate:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why a Few Broken Sensor Spikes Pull Squared-Error Lines Way Off Track

Real sensors cost money, take time to scan, and occasionally spit out broken spikes. Ocean buoys cover only a few spots, and factory gauges glitch.

This creates three practical engineering questions:

1. Why does one broken sensor reading pull a squared-error line far off course?
2. How can 32 readings uniquely rebuild a full 128-point wave?
3. Why does choosing smart sensor spots cut error amplification by 200 billion times?

---

## How Plain Absolute Distance Ignores Broken Spikes and Rebuilds Mostly-Zero Signals

### Why does one glitch hijack a squared-error fit?

Standard line fitting squares every point's miss distance. Nine clean points missing by 0.1 each cost 0.01 squared, totaling 0.09. One glitched point missing by 10 costs 100 squared. That single spike outweighs all nine clean points by over 1,000×, yanking the line off track.

Adding plain, unsquared miss distances fixes this directly. Each unit of miss gets the exact same pull, so the clean majority easily outvotes the broken spike.

### How can 32 readings rebuild 128 unknown numbers?

Normally, 32 dots leave infinitely many curves through 128 unknowns. Yet real signals are usually built from only a few active pieces in the right building blocks. Out of 128 possible waves, only a few are active while the rest sit at exact zero.

Minimizing squared wave strengths punishes big numbers much harder than tiny ones, spreading blurry slop across all 128 waves. Minimizing plain absolute wave strengths has sharp corners that push unused waves to exact zero. That snaps recovery straight onto the few true waves.

### Why does sensor placement change error amplification by 200 billion times?

Evenly spaced sensors can land right on the zero crossings of a wave, leaving it invisible. Spreading sensors irregularly prevents waves from hiding. When you know past system shapes, picking spots where remaining shapes disagree most stops duplicate readings and prevents rounding errors from exploding.

---

## Where Plain Distance Breaks When Over Half of Sensors Lie Together

Plain-distance fitting breaks when too many readings fail together in the same direction. Few-active rebuilding fails if the true signal is crowded, with nearly all 128 waves active at once. Tailored sensor spots also fail if a brand-new fault appears in a shape never seen in past scans.

---

## Measured Slope Error Under Spikes: Squared Error vs. Plain Absolute Distance

| What Was Tested | Naive Baseline | First-Principles Fix | Measured Result |
| :--- | :--- | :--- | :--- |
| **10% Broken Sensor Readings** | Squared-error slope error **75.02%** (true slope **2.5**) | Plain absolute-error slope error **0.50%** (median gap **0.0699**) | **150×** lower slope error |
| **Rebuilding 128 Points from 32** | Squared-strength guess error **0.840** | Plain absolute-strength guess error **1.75 × 10⁻¹⁵** | Exact few-wave recovery |
| **Choosing Sensor Spots** | Poorly placed sensors error amplification **2.97 × 10¹¹** | Tailored sensor spots error amplification **1.47** | **200-billion×** cleaner solve |

---

## Five-Step Cause Chain: From Squared Outliers to Hijacked Lines

1. *Why did 10% broken readings drag the squared-error slope off by 75.02%?* Squaring magnifies big errors far faster than small ones, letting a few spikes overpower clean readings.
2. *Why did plain absolute distance cut slope error 150× down to 0.50%?* Every point pulls with equal weight per unit distance, so the 90% clean points anchor the true slope.
3. *Why did plain absolute strength rebuild 128 points from 32 with 1.75 × 10⁻¹⁵ error?* Sharp corners in absolute-value sums force unused waves to exact zero instead of spreading blurry slop.
4. *Why did tailored sensor placement drop error amplification from 2.97 × 10¹¹ to 1.47?* Placing each sensor where known shapes disagree most eliminates near-duplicate rows and blind spots.
5. *What bottom limit does this hit?* Missing Data Coverage — mostly-zero structure and smart placement let few readings stand in for a full grid.

---

## Exact Disproof Test for Spike Resistance and Mostly-Zero Recovery

Corrupt 10% of readings in a line fit and compare squared error against plain absolute error. Next, rebuild a mostly-zero 128-point wave from 32 readings using squared vs. absolute wave sums. If squared error beats plain distance under 10% glitches, or rebuilds the 32-sample wave cleanly, this explanation is wrong.

---

## Formal Names & Pinned Sources

- **Transcript corpus:** `raw-material/youtube-extended/transcripts/sparsity-compressed-sensing-chapter-3/clean/` (20 clean lectures).
- **Validated lecture briefs:** `analysis/why-ladder/cs-002-vastness-of-image-space.md`, `analysis/why-ladder/cs-004-compressed-sensing-overview.md`, `analysis/why-ladder/cs-008-beating-nyquist.md`, `analysis/why-ladder/cs-012-sparsity-l1-norm.md`, `analysis/why-ladder/cs-013-when-compressed-sensing-works.md`, `analysis/why-ladder/cs-014-robust-regression-l1.md`, `analysis/why-ladder/cs-019-robust-pca.md`.
- **Verification scripts:** `labs/lab03_sparsity_compressed_sensing.py`, `scripts/disproof_lab/exp_06_qr_sensor_placement.py`, `scripts/disproof_lab/exp_07_compressed_sensing_l1.py`.

> **Paper names (optional reference):** L1 Norm, Basis Pursuit, L2 Norm, Least Squares, Compressed Sensing, QR-Pivoted Sensor Placement.
