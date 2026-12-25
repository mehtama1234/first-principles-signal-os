# Why Following a Moving Wave Shrinks Fifteen Shapes Back Down to One

> **Core Limit:** Missing or Mixed Information  
> **Course:** `eigensteve-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can you separate a few true repeating patterns from a giant noisy table of numbers without keeping junk or getting fooled by a sliding shape?

A giant table of measurements often repeats the same few basic shapes mixed in different amounts. Ordering those shapes from strongest to weakest lets you drop the flat floor of random noise with a clean cutoff. Keep too many weak pieces and you only copy static. This trick fails when one simple shape slides across the frame, because each new position looks like a brand-new pattern unless you line the frames up first.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Replaced arbitrary 90%-energy truncation and unaligned pixel grids with Gavish-Donoho optimal hard thresholding above the noise bulk and co-moving coordinate alignment before low-rank factorization.

**Why that mechanism works:** Cutting right above the median-scaled white-noise floor discards pure static modes that naive energy percentages retain, while shifting translating pulses into a shared frame restores rank-1 correlation across snapshots.

**Why this hits a hard limit (Missing or Mixed Information):** It resolves a core information bottleneck: without a noise-floor cutoff and coordinate alignment, true low-dimensional structure gets buried under noise modes or shattered across dozens of fake spatial patterns.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Add white Gaussian noise to a known rank-5 matrix and compare Gavish-Donoho hard thresholding against a 90%-energy cutoff, and compare main-shape splitting of a translating pulse in a fixed grid versus a co-moving frame; if naive energy truncation beats hard thresholding or unaligned main-shape splitting compresses the translating pulse into 1 mode, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Singular Value Decomposition (SVD)** | factoring a data table into ordered non-overlapping shapes and strengths |
| **Gavish-Donoho Optimal Hard Threshold** | cutoff placed right above the random noise floor using the median strength |
| **Kolmogorov n-width barrier** | inflation of linear modes caused by a shape sliding across a fixed grid |

- **Original Course Title:** Why Following a Moving Wave Shrinks Fifteen Shapes Back Down to One
- **Pinned Primary Source:** `research/deep-surveys/svd-low-rank-coordinates.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_svd_low_rank_coordinates.py`
