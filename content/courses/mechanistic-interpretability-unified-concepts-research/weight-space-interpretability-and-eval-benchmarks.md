# Why Clean Reconstruction Dictionaries Can Still Lose to Raw Units on Real Causal Tests

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Tools That Score Well on Neat Reconstruction Charts Still Lose to Raw Units on Cause-and-Effect Tests?

For years, researchers judged wide concept dictionaries by how neatly they rebuilt a layer's live number snapshots using only a few active entries. A dictionary with low rebuild error and high selectivity appeared to win clearly on paper.

When standardized cause-and-effect test suites compared those same dictionaries head-to-head in `2025` and `2026`, a stark gap appeared: unsupervised wide dictionaries failed to beat plain raw neurons on causal variable localization. Optimizing neat snapshot reconstruction does not guarantee you found the real working parts.

## Why Unsupervised Rebuild Scores and Small-Sample Circuit Masks Break Down

Two structural flaws create illusory winners in interpretability research:
1. **Broken evaluation stand-ins:** Unsupervised rebuild error measures how tightly a dictionary compresses observed snapshots, not whether its directions line up with causal variables. Downstream tests show that better rebuild scores at fixed selectivity do not reliably improve real tasks like removing spurious shortcuts or unlearning, and can hide severe feature absorption where narrow labels swallow broader ones.
2. **Small-sample selection noise:** Scanning thousands of candidate heads, neurons, or dictionary features on a small prompt sample creates heavy multiple-comparisons bias. A circuit mask evaluated on the exact same prompts used to discover it can look highly faithful purely by fitting random sample noise.

On top of that, methods that only read live number snapshots see only what happens to fire on the chosen dataset, leaving dormant circuits invisible inside the model's weight tables.

## Why Causal Test Suites, Held-Out Splits, and Weight-Space Factoring Close the Gap

This failure is driven by a **Wrong Score vs. Real Goal** limit: optimizing a tidy compression score or grading a circuit on its own discovery prompts rewards statistical artifacts instead of a true causal match.

Three shifts directly address the gap:
1. **Head-to-head causal test suites:** A standardized test suite spanning `2` tracks, `4` tasks, and `5` models showed that on circuit localization (Track 1), edge attribution and learned mask methods win faithfulness-versus-size trade-offs, while on causal variable localization (Track 2), supervised rotated-direction search wins decisively—whereas unsupervised wide dictionaries do not outperform raw neurons.
2. **Statistical discipline:** Treating circuit discovery as statistical estimation requires held-out prompt splits, confidence intervals across samples and seeds, and simple baselines (raw neurons, supervised direction matching, random masks) to separate real mechanisms from selection noise.
3. **Direct weight-space factoring:** Instead of only unpacking live number snapshots, direct weight factoring splits each weight table into a sum of simple single-rank pieces controlled by learned importance gates. Targeted factoring extracted a self-contained style-sheet submodel from a `4`-block, `28`-million-weight transformer running at only about `7%` of the full model's math operations, and isolated single-rank memorized-sequence pieces in a `12`-block transformer for surgical removal.

## Where These Tools Stop Working — and How to Disprove a Test-Suite Claim

If a direction-finding tool is trained directly to match swap tests on held-out examples—like supervised rotated-direction search—it can beat raw units, unlike unsupervised rebuild dictionaries. Even so, passing `4` to `8` standard test tasks sets a necessary baseline rather than full safety coverage. Direct weight-space factoring is also verified up to `4`-block (`28`-million-weight) and `12`-block models; scaling turnkey weight decomposition to frontier `70`-billion-weight models remains open.

**Disproof test:** Compare an unsupervised wide dictionary, raw neurons, and supervised rotated-direction matching on counterfactual swap accuracy using held-out prompts with confidence intervals. If the unsupervised dictionary fails to beat raw neurons while supervised direction matching wins, then neat rebuild compression is disproven as a reliable stand-in for causal localization.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **MIB (Mechanistic Interpretability Benchmark)** | A standardized causal benchmark across `2` tracks, `4` tasks, and `5` models comparing circuit and variable localization |
| **SAEBench** | A downstream task suite showing neat reconstruction-sparsity curves do not guarantee unlearning or prevent feature absorption |
| **APD / SPD / tPD (Parameter Decomposition)** | Splitting weight matrices directly into minimal rank-1 pieces ($U_c V_c^\top$) that sum back to the original weights |
| **Supervised DAS (Distributed Alignment Search)** | Optimizing a rotated subspace directly on counterfactual swaps rather than unsupervised reconstruction |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/weight-space-interpretability-and-eval-benchmarks.md`
- **Source SHA-256:** `cc72245cf289591415c6964a209b39e428eacdb56c08f64ad4021f9256d4f7ed`
