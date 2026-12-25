# Why No Window Can Pinpoint Exact Timing and Exact Pitch at the Same Instant

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `eigensteve-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can no listening window pin down both the exact instant a sound strikes and its exact pitch at the same time?

To measure pitch cleanly, you must count several full cycles of a wave, which requires a wide listening window. If you narrow the window to catch the exact timing of a sharp click, too few cycles fit inside, so the pitch blurs out. This tradeoff is a hard law of waves, not a flaw in your microphone. Adaptive multi-scale windows use short boxes for fast notes and wide boxes for low hums.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Replaced global infinite-duration sine transforms and fixed-width spectrograms with smooth Gaussian time-frequency windows and multiresolution short local waves tilings that adapt window width to frequency.

**Why that mechanism works:** A smooth Gaussian window achieves the tightest mathematically possible time-frequency area (0.500) without boxcar edge ringing, while short local waves give high-frequency bursts narrow time boxes and low-frequency drifts wide frequency precision.

**Why this hits a hard limit (Hard Physical Boundary Law):** It respects an inescapable boundary constraint of wave representation: because time spread times frequency spread cannot fall below 1/2, fixed windows always mis-resolve either sharp transients or slow tones.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compute time spread Delta_t and angular frequency spread Delta_omega for Gaussian windows spanning 16x in width and for a boxcar window; if any window achieves Delta_t * Delta_omega < 0.500 or shrinking Delta_t by 16x fails to expand Delta_omega by 16x, the uncertainty bound is disproved.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Fast Fourier Transform (FFT)** | fast O(N log N) algorithm turning a time signal into its wave strengths |
| **Gabor Transform / Spectrogram** | sliding smooth bell window tracking how pitch changes over time |
| **Heisenberg-Gabor Uncertainty Principle** | hard floor requiring time spread times frequency spread to be at least 1/2 |
| **Wavelet Multiresolution Analysis** | adaptive boxes that stay narrow in time for fast spikes and wide for slow waves |

- **Original Course Title:** Why No Window Can Pinpoint Exact Timing and Exact Pitch at the Same Instant
- **Pinned Primary Source:** `research/deep-surveys/fourier-wavelets-multiscale.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_fourier_wavelets_multiscale.py`
