# Why Teams Train Smaller Models Far Longer Than Classic Scaling Rules Say

> **Core Limit:** Few Measurements and Broken Readings · **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does training a smaller model on far more clean text beat the classic training-only recipe?

Classic scaling rules balanced model size and training length to minimize one thing: the one-time bill for pre-training. That formula recommends roughly **20 word-pieces per weight**. Today, frontier labs routinely break that rule by training compact models on **1 to 15+ trillion word-pieces**—pushing the ratio **100x to 10,000x** higher.

Two real-world forces explain the shift. First, answering billions of live user requests costs far more over a model's life than training it once, and every answer scales directly with model size. Second, modern pre-training runs already burn **4 to 40 trillion word-pieces**, running straight into the finite supply of fresh, high-signal human text.

## Why Training-Only Formulas and Repeated Text Break Down

Minimizing only upfront training compute ignores everything that happens after launch:

- **Lifetime answering cost dominates:** Total lifecycle compute equals upfront training cost plus live answering cost across all users and repeated reasoning tries. A giant model that minimized training cost forces every future user query—and every multi-attempt reasoning check—to pay a heavy per-word tax. Validations across **more than 100 models**, **12 compute levels**, and **8 tested tasks** show that classic training-only checkpoints behave inconsistently once test-time answering compute is counted, while smaller overtrained models improve steadily.
- **Stale repeats lose value fast:** Classic formulas assume every training word-piece is a fresh draw from an infinite pool. In reality, repeating identical or low-diversity text gives rapidly shrinking gains compared to clean, deduplicated text balanced across web pages, code, math, books, and papers.
- **Uneven weight updates:** Standard update rules adjust each single weight on its own, ignoring the two-dimensional table shape of neural layers. As a result, updates collapse onto a few loud directions while under-training quieter ones.

## Why Serving-Aware Overtraining, Clean Curation, and Number-Grid Updates Fix the Root Limit

Modern pre-training confronts the core limit—**Few Measurements and Broken Readings** (`sample_support`)—by aligning compute budgets, data freshness, and update geometry:

1. **Minimize total lifetime compute:** Training a smaller model far longer pays more upfront so every billion future user answers costs proportionally less.
2. **Curate fresh multi-stage data:** Strict deduplication, quality filtering, domain mixing, and clean synthetic textbooks and math problems stretch finite unique data across **4 to 40 trillion word-pieces**, followed by high-quality late-stage tuning.
3. **Equalize updates across table directions:** Newer table-aware weight-update rules balance step sizes across every direction of a weight table and cut random minibatch noise, reaching lower prediction error—provided comparisons are checked against fairly tuned standard baselines.

Crucially, data quality still dominates: no clever update rule can rescue a small pool of noisy, duplicated text.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Training a smaller model far past **20 word-pieces per weight** only saves total compute when cumulative live answering demand is large compared to training volume, and it degrades once unique high-signal data runs dry and turns into repetitive loops.

**How to disprove this explanation:** Train a model for a one-off offline experiment with almost zero live answering queries after training. If overtraining far past **20 word-pieces per weight** still cuts total combined compute—or if repeating the same tiny text pool matches fresh deduplicated text—then this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Chinchilla Scaling Law ($D \approx 20N$) | Training-only compute-optimal ratio balancing parameter count $N$ and training tokens $D$ without counting serving cost |
| Inference-Aware & $T^2$ Scaling Laws | Minimizing combined training plus serving and test-time `pass@k` compute ($6ND + 2N \cdot D_{\text{inf}}$) (`arXiv:2604.01411`) |
| Repetition Decay & Sample Support | Diminishing marginal information from repeating duplicate tokens once unique high-signal corpora are exhausted |
| Muon & MARS-M Matrix Optimizers | Preconditioning 2D weight gradients via approximate orthogonalization (Newton-Schulz) and minibatch variance reduction (`arXiv:2411.10438`, `arXiv:2510.21800`) |

- **Primary Source:** `research/deep-surveys/pretraining-data-scaling-and-matrix-optimizers.md`
- **Source SHA-256:** `4d3ffa9f7443367c8799388b20b8b77d8d266a79ce5c1d48ba1b84113035e52a`
- **Citations:** UC Berkeley EE 290/194 Fall 2026 (`raw-material/auto-ingested/lecture8.txt`, `lecture9.txt`, `lecture10.txt`), Sardana et al. (2024/2025), $T^2$ Scaling Laws (`arXiv:2604.01411`, Apr 2026), MARS / MARS-M (`arXiv:2411.10438`, `arXiv:2510.21800`), `arXiv:2605.06654` (May 2026).
