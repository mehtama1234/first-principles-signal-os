# Why No Window Can Pinpoint Exact Timing and Exact Pitch at the Same Instant

- **Fundamental Limit:** Hard Boundary Law (`boundary_constraint`)
- **Verification Scripts:** `labs/lab02_fourier_wavelets_multiscale.py`, `scripts/disproof_lab/exp_09_uncertainty_time_freq.py`
- **Review Gate:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why Sharp Time Cuts Splatter False Tones Across Every Pitch

A microphone records a spinning motor for ten seconds. A slow, steady hum runs the whole time. At second 4.20, a tiny crack makes a sharp, high-pitched click lasting one millisecond.

Measuring pitches across all ten seconds pins down the hum's exact pitch, yet loses when the click happened. Slicing one millisecond around second 4.20 catches the click, yet blurs the hum completely.

This raises two sharp questions:

1. Why can no algorithm pinpoint exact timing and exact pitch at the exact same instant?
2. How do adaptive signal tools capture both slow hums and brief clicks cleanly?

---

## How Smooth Adaptive Windows Catch Both Slow Hums and Brief Clicks Without False Tones

### Why does checking pitch across the whole recording erase timing?

To measure a pure pitch, the computer multiplies the recording by a steady repeating wave and sums every instant into one number. Because every instant blends into one sum, a click at second 4.20 gives the same total as a click at second 8.90. The sum itself erases timing.

### Why does narrowing a time window automatically widen pitch blur?

Pitch counts how many full cycles happen in one second. Inside a tiny 0.01-second window, a slow wave cannot finish even one cycle. Many nearby slow pitches look identical over 0.01 seconds, so no tool can separate them.

This creates a hard physical floor: Time Blur times Pitch Blur is always at least 0.500. Squeezing a smooth window 4.00× narrower in time forces pitch blur 4.00× wider. Chopping with a sharp square edge injects fake high-pitched splatter and jumps the blur product to 6.882 (13.7× worse than 0.500).

### How do adaptive windows catch both slow hums and brief clicks?

One fixed window width is always a bad compromise. Adaptive tools keep the 0.500 area floor fixed while changing the box shape for each pitch. High-pitched clicks use short windows for sharp timing. Low-pitched hums use long windows for sharp pitch.

---

## Where Every Window Hits the Hard Floor Between Exact Timing and Exact Pitch

Smooth repeating waves ring near sudden cliffs or sharp jumps. Small overshoots appear right next to any abrupt step and never vanish completely. Adaptive windows can reshape the time-versus-pitch box, yet no window can ever beat the 0.500 product floor.

---

## Measured Time-Pitch Blur: Sharp Box Cuts vs. Smooth Bell Windows

| What Was Tested | Baseline | First-Principles Check | Measured Result |
| :--- | :--- | :--- | :--- |
| **Narrowing Time Window** | Smooth bell window narrowed **4.00×** in time | Pitch blur widens by exact **4.00×** | Product stays pinned at **0.5000** (floor ≥ 0.500) |
| **Window Edge Shape** | Sharp square-cut window | Smooth fade-in bell window | Square cut pays **6.882** vs. **0.500** (**13.7×** blurrier) |

---

## Five-Step Cause Chain: From Sharp Time Cuts to Splatters Across Pitch

1. *Why did whole-recording pitch sums lose the click's timestamp?* Adding every instant into one total removes all information about when each burst occurred.
2. *Why did narrowing the time window 4.00× widen pitch blur by exact 4.00×?* Shorter slices contain fewer wave cycles, making neighboring pitches harder to tell apart.
3. *Why did the blur product stay pinned at 0.5000?* A smooth bell window already sits at the hard mathematical floor of time-versus-pitch sharpness.
4. *Why did a sharp square cut jump the blur product 13.7× to 6.882?* Abrupt cliff edges contain fake fast-wiggle energy that splatters across neighboring pitches.
5. *What bottom limit does this hit?* Hard Boundary Law — time sharpness and pitch sharpness trade off against an unbreakable 0.500 floor.

---

## Exact Disproof Test for the Time-Pitch Sharpness Floor

Narrow a smooth bell window by 4.00× in time and measure both time blur and pitch blur. Compare that product against a sharp square-cut window. If the smooth product ever drops below 0.500, or if a square cut matches the smooth window, this explanation is wrong.

---

## Formal Names & Pinned Sources

- **Transcript corpus:** `raw-material/youtube-extended/transcripts/fourier-wavelets-chapter-2/clean/` (37 clean lectures).
- **Validated lecture briefs:** `analysis/why-ladder/fw-001-fourier-overview.md`, `analysis/why-ladder/fw-004-inner-products-hilbert-space.md`, `analysis/why-ladder/fw-010-fourier-transform.md`, `analysis/why-ladder/fw-011-fourier-derivatives.md`, `analysis/why-ladder/fw-012-fourier-convolution.md`, `analysis/why-ladder/fw-014-heat-equation-fourier.md`, `analysis/why-ladder/fw-017-fast-fourier-transform.md`.
- **Verification scripts:** `labs/lab02_fourier_wavelets_multiscale.py`, `scripts/disproof_lab/exp_09_uncertainty_time_freq.py`.

> **Paper names (optional reference):** Fourier Transform, Fast Fourier Transform (FFT), Gabor Spectrogram, Heisenberg-Gabor Uncertainty Bound, Wavelets (Multiresolution Analysis).
