# Why Following a Moving Wave Shrinks Fifteen Shapes Back Down to One

- **Fundamental Limit:** Hidden Information (`information`)
- **Verification Scripts:** `labs/lab01_svd_low_rank_coordinates.py`, `scripts/disproof_lab/exp_04_svd_optimal_truncation.py`, `scripts/disproof_lab/exp_05_svd_alignment_failure.py`
- **Review Gate:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why a Fixed Camera Splits One Moving Wave Into Dozens of Shapes

A thermal camera with 10,000 pixels records 100 frames of a warming machine. That produces one million raw numbers. Most of those numbers repeat a few core heat patterns covered in camera static.

Trying to compress that million-number table immediately raises two sharp questions:

1. Why does a rule like "keep 90% of the table" accidentally copy random static?
2. Why does one moving hot spot shatter into 15 separate shapes on a fixed pixel grid?

---

## How Tracking the Moving Wave Center Collapses Fifteen Shapes Back Down to One

### Why does a noise-floor cutoff beat a fixed 90% energy rule?

Splitting a table into ordered shapes puts real machine motion at the top. Random static spreads evenly across every remaining shape. Each static piece is small on its own. Together, hundreds of tiny static pieces add up to a large total.

A fixed 90% rule forces the computer to pull in dozens of pure-static shapes just to cross 90%. Pure random static always sits beneath a predictable flat ceiling set by the middle shape strength and the table's height-to-width ratio. Cutting right above that ceiling keeps the real shapes and drops the static.

### Why does tracking the moving center cut 15 shapes down to 1?

A fixed-grid compressor only compares values sitting at the exact same pixel address across frames. If a hot spot stays at pixel 50, one shape captures 100% of the movie.

When that hot spot slides from pixels 10–15 to pixels 16–21 and then 22–27, those pixel groups barely overlap. The fixed grid treats each new spot as an unrelated shape. Shifting every frame to center the hot spot first restores full overlap. One single shape then captures 100.00% of the motion.

### Why don't you need a giant computer for a million-pixel table?

A recording with 1,000,000 pixels and 200 frames has at most 200 independent patterns. Comparing 200 frames against each other takes a tiny 200 × 200 table instead of a trillion pixel pairs. Random test combinations sketch the strongest shapes even faster.

---

## Where Co-Moving Coordinates Split When Two Waves Cross at Different Speeds

The noise-floor cutoff assumes independent random static and a small number of real shapes. Shifting frames to follow one center breaks when two waves travel at different speeds or cross paths. One single shift cannot hold both waves still at the same time.

---

## Measured Shape Count: Fixed Camera vs. Moving-Wave Coordinates

| What Was Tested | Naive Baseline | First-Principles Fix | Measured Result |
| :--- | :--- | :--- | :--- |
| **Noise Cutoff (5 true shapes in static)** | Keep 90% rule keeps **57** shapes (error **1.1388**) | Noise-floor cutoff keeps **5** exact shapes (error **0.3632**) | **3.1×** lower error, **11.4×** fewer shapes |
| **Sliding Pulse (1-shape capture)** | Fixed grid top shape captures **20.11%** | Shifted frame top shape captures **100.00%** | **4.97×** higher capture |
| **Sliding Pulse (99% capture)** | Fixed grid needs **15** shapes (top shape **14.4%**) | Shifted frame needs **1** shape (**100.00%**) | **15×** fewer shapes |

---

## Five-Step Cause Chain: From Fixed Grids to Fifteen Blurry Shapes

1. *Why did the 90% rule keep 57 shapes when only 5 were real?* Hundreds of tiny static shapes sum to a large share of total table energy, forcing the 90% rule to include 52 noise shapes.
2. *Why did the noise-floor cutoff cut error 3.1× (1.1388 down to 0.3632)?* Dropping every shape below the random static ceiling removed 52 noise shapes while preserving all 5 true shapes.
3. *Why did one sliding pulse capture only 20.11% energy in the top fixed-grid shape?* Moving across different pixel addresses destroys pixel-to-pixel overlap between frames.
4. *Why did shifting each frame jump 1-shape capture from 20.11% to 100.00%?* Aligning the pulse center makes every frame share the exact same spatial profile.
5. *What bottom limit does this hit?* Hidden Information — simple structure stays hidden until you cut above the noise floor and align moving frames.

---

## Exact Disproof Test for Moving-Wave Coordinate Collapse

Add random static to a known 5-shape table and compare a 90% rule against the noise-floor cutoff. Next, slide one pulse across a fixed grid and compare fixed vs. aligned compression. If the 90% rule beats the noise-floor cutoff, or if a fixed grid captures the sliding pulse in 1 shape, this explanation is wrong.

---

## Formal Names & Pinned Sources

- **Transcript corpus:** `raw-material/youtube-extended/transcripts/svd-chapter-1/clean/` (43 clean lectures).
- **Validated lecture briefs:** `analysis/why-ladder/svd-001-overview.md`, `analysis/why-ladder/svd-003-matrix-approximation.md`, `analysis/why-ladder/svd-004-dominant-correlations.md`, `analysis/why-ladder/svd-008-method-of-snapshots.md`, `analysis/why-ladder/svd-013-pseudoinverse-least-squares.md`, `analysis/why-ladder/svd-022-pca.md`, `analysis/why-ladder/svd-034-optimal-truncation.md`, `analysis/why-ladder/svd-037-alignment-cautionary-tale.md`, `analysis/why-ladder/svd-040-randomized-svd.md`.
- **Verification scripts:** `labs/lab01_svd_low_rank_coordinates.py`, `scripts/disproof_lab/exp_04_svd_optimal_truncation.py`, `scripts/disproof_lab/exp_05_svd_alignment_failure.py`.

> **Paper names (optional reference):** Singular Value Decomposition (SVD), Gavish-Donoho Optimal Hard Thresholding, Co-Moving Frame Alignment, Method of Snapshots, Randomized SVD.
