# Why Plain Distance Ignores Broken Sensor Spikes and Recovers Sparse Signals

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `eigensteve-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can you recover a full signal or field from far fewer measurements than standard sampling rules demand, without getting fooled by outliers?

Real signals and physical fields are almost empty once written in the right building blocks, leaving only a few active pieces. Measuring randomly below standard rates still preserves those few pieces if you pick the sparse answer with the smallest sum of absolute sizes, whose sharp corners land on clean zeros. When you already know the main patterns, placing each sensor at the highest-impact spot beats random guesses. Using absolute penalties also stops a few wild outliers from dragging a fit off course.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Replaced dense minimum sampling-rate sampling and squared-error squared-distance recovery with incoherent sub-minimum sampling-rate plain-distance basis pursuit, plain-distance outlier-resistant regression, and QR-pivoted tailored sensor placement.

**Why that mechanism works:** The diamond geometry of the plain-distance ball meets underdetermined constraint planes at sparse coordinate corners instead of smearing energy across every frequency like squared-distance, while linear plain-distance penalties cap outlier pull and QR pivoting minimizes measurement matrix condition number.

**Why this hits a hard limit (Few Measurements and Broken Readings):** It overcomes a severe sample-support limit: when sensors, MRI scan time, or field probes are scarce and expensive, exploiting sparsity or known low-rank patterns reconstructs the full state with a fraction of the measurements.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Sample a 3-sparse 128-point signal at 32 random points (4x below minimum sampling-rate) and compare plain-distance basis pursuit against squared-distance minimum-norm, and compare QR-pivoted sensors against 50 random sensor sets on a low-rank spatial basis; if plain-distance fails to recover the signal or random sensors match QR conditioning, the mechanism fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Compressed Sensing / L1 Basis Pursuit** | recovering a sparse signal from few incoherent samples by minimizing the sum of absolute sizes |
| **Restricted Isometry Property (RIP)** | condition ensuring random measurements do not collapse two different sparse signals onto each other |
| **Column-Pivoted QR Sensor Placement (SSPOR)** | greedy sensor placement on a known spatial basis to keep reconstruction well-conditioned |

- **Original Course Title:** Why Plain Distance Ignores Broken Sensor Spikes and Recovers Sparse Signals
- **Pinned Primary Source:** `research/deep-surveys/sparsity-compressed-sensing.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab03_sparsity_compressed_sensing.py`
