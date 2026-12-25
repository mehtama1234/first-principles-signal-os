# Deep Survey 04: Pre-Training Data Mixtures, live answering-Aware Scaling & Matrix Optimizers

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does training a smaller model on far more clean text beat the classic training-only recipe?

Classic rules balance model size and practice only for the one-time training bill, ignoring the huge cost of serving billions of future users. Training a smaller model with far more practice lowers lifetime cost, as long as you feed fresh text instead of stale repeats. Better updates also push every weight direction evenly, but no update rule can rescue a small pool of noisy repeats.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** live answering-aware and test-time (T2) scaling laws shift compute toward smaller models overtrained past 20 tokens/param on multi-stage curated corpora (4-40T tokens), paired with matrix-orthogonalized (Muon) and variance-reduced (MARS/MARS-M) optimizers.

**Why that mechanism works:** Overtraining shrinks parameter count N so every future serving query and repeated test-time sample costs proportionally fewer math operations per second, while deduplication preserves unique information per token and matrix orthogonalization equalizes update progress across ill-conditioned singular directions.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Confronts the sample_support limit: unique high-signal data is finite, and repeating stale tokens hits diminishing returns even when extra compute is available.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a model is trained for a one-off offline run with near-zero serving volume (D_inf << D_train), overtraining past Chinchilla's D=20N wastes total compute; likewise, if a corpus had infinite unique clean tokens, repetition decay would vanish.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Inference-Aware & T2 Scaling Laws** | choosing smaller size and longer practice to minimize combined training plus serving cost |
| **Repetition Decay** | shrinking value of repeated tokens compared to fresh unique practice |
| **Muon / MARS-M Matrix Preconditioning** | orthogonalizing 2D weight updates and reducing batch noise so every direction moves steadily |

- **Original Course Title:** Deep Survey 04: Pre-Training Data Mixtures, Inference-Aware Scaling & Matrix Optimizers
- **Pinned Primary Source:** `research/deep-surveys/pretraining-data-scaling-and-matrix-optimizers.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_pretraining_data_scaling_and_matrix_optimizers.py`
