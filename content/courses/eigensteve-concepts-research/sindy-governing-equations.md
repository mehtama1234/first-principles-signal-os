# Why Smooth Weighted Averages Cancel Noise Before Finding Physical Laws

- **Fundamental Limit:** Hidden Information (`information`)
- **Verification Scripts:** `labs/lab04_sindy_governing_equations.py`, `scripts/disproof_lab/exp_01_weak_sindy_noise.py`
- **Review Gate:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why Dividing Tiny Random Static by a Tiny Time Step Destroys the Real Physical Rule

Suppose you film a swinging weight on a spring and want software to uncover its exact physical rule. The naive plan subtracts neighboring positions to estimate speed, then subtracts neighboring speeds to estimate acceleration.

With even 5% camera jitter, that naive plan breaks completely. This raises two sharp questions:

1. Why does subtracting neighboring noisy frames destroy the real physical signal?
2. How can you test an acceleration rule without ever subtracting noisy frames?

---

## How Smooth Test Curves Cancel Camera Jitter Before Selecting the Physical Rule

### Why does subtracting neighboring frames blow up small camera jitter?

Suppose each frame has 0.05 camera jitter and the camera shoots every 0.01 seconds. Subtracting two neighboring noisy frames and dividing by 0.01 multiplies that jitter by 100. Subtracting again to get acceleration multiplies that same jitter by 10,000.

Now the acceleration numbers are almost pure blown-up static. Searching for a physical law to match that static either drops the true spring pull or invents fake terms.

### How do smooth test curves check acceleration without noisy subtraction?

You can shift the rate-of-change step off the noisy video and onto a smooth, noise-free test curve. Pick a smooth bell-shaped curve that touches zero cleanly at both ends of a short video stretch. Multiply both sides of your candidate rule by that smooth curve and sum across the stretch.

Because the bell curve equals zero at both ends, the rate-of-change calculation moves entirely onto the known smooth curve. You never divide noisy frame differences by 0.01. Better yet, summing across many frames cancels positive and negative camera jitter toward zero.

### Why zero out weak terms instead of keeping all candidate terms?

Keeping 30 candidate terms lets a rule bend to memorize random bumps in one video. On a new starting height, those fake terms blow up. Zeroing tiny weights leaves only the short true physical law.

---

## Where Smooth Bump Averaging Misses Sudden Step Breaks or Missing Terms

Menu search fails if the true physical term is missing from your candidate list. Smooth averaging also blurs sudden shocks that happen faster than the averaging window. Finally, if a sensor has a steady one-sided bias rather than random zero-mean jitter, summing over a window will not cancel that bias.

---

## Measured Rule Error Under Static: Neighbor Subtraction vs. Smooth Bump Curves

| What Was Tested | Subtracting Neighboring Frames | Smooth Test-Curve Balance | Measured Result |
| :--- | :--- | :--- | :--- |
| **Noisy Spring Recording (5% noise)** | Spring pull **-44.267** vs. true **-4.0** (**1006.67%** error) | Spring pull **-4.0164** vs. true **-4.0** (**0.41%** error) | **2,455×** lower error |
| **Noisy Fluid Wave (10% noise)** | Relative law error **0.837** (picks wrong terms) | Relative law error **0.0076** (exact terms) | **110×** lower error |

---

## Five-Step Cause Chain: From Tiny Time Steps to Blown-Up Static

1. *Why did 5% camera jitter produce a 1,006.67% error in the spring pull?* Dividing twice by a tiny frame step magnified random position jitter by thousands of times.
2. *Why did smooth test curves cut that error 2,455× down to 0.41%?* Moving the rate-of-change step onto a known smooth curve avoided dividing noisy differences completely.
3. *Why did summing across each window clean the data further?* Positive and negative random jitter canceled out inside the sum while true spring motion added up.
4. *Why must weak candidate terms still be pruned to zero?* Even small leftover noise creates fake nonzero weights that explode on unseen larger swings.
5. *What bottom limit does this hit?* Hidden Information — noisy differentiation buries signal in static until smooth integration restores it.

---

## Exact Disproof Test for Smooth-Curve Static Cancellation

Add 5% random jitter to a known spring recording or 10% jitter to a fluid wave. Compare neighboring frame subtraction against smooth test-curve balancing. If frame subtraction recovers a closer spring constant than smooth balancing, this explanation is wrong.

---

## Formal Names & Pinned Sources

- **Transcript corpus:** `raw-material/youtube/transcripts/data-driven-science-and-engineering/clean/`.
- **Validated lecture briefs:** `analysis/why-ladder/sindy.md`, `analysis/why-ladder/cs-022-parsimonious-models.md`, `analysis/why-ladder/ddse-002-anatomy-dynamical-system.md`.
- **Verification scripts:** `labs/lab04_sindy_governing_equations.py`, `scripts/disproof_lab/exp_01_weak_sindy_noise.py`.

> **Paper names (optional reference):** Finite Differences, Sparse Identification of Nonlinear Dynamics (SINDy), Weak-Form Integration by Parts (Weak SINDy), Sequential Thresholded Least Squares (STLSQ).
