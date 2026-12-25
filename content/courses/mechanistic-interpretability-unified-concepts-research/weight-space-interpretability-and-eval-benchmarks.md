# Weight-Space Interpretability and Evaluation Benchmarks

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can tools that score well on neat reconstruction charts still lose to raw units on real cause-and-effect tests?

A tidy scorecard for rebuilding snapshots does not guarantee you found the real working parts. When you swap pieces in a true cause-and-effect test, a dictionary trained only on neat snapshots can fail to beat raw parts. Splitting the actual blueprint directly and checking scores on fresh data keeps us from mistaking noise for a real mechanism.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Shifted evaluation from unsupervised reconstruction-sparsity curves to standardized causal benchmarks (MIB Track 1/2, SAEBench, statistical estimation with held-out splits) and shifted decomposition from activation snapshots to direct weight-space parameter decomposition (APD, SPD, tPD).

**Why that mechanism works:** Benchmarking methods head-to-head on counterfactual interchange interventions and held-out prompt splits exposes when unsupervised dictionaries fail to beat raw neurons, while rank-1 weight decomposition isolates minimal causal submodels directly in parameters.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** Interpretability tooling faces an incentive or proxy gap: optimizing an unsupervised reconstruction proxy (L0 vs. MSE) or evaluating a circuit mask on its own discovery prompts rewards statistical artifacts and feature absorption rather than true causal alignment.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If a tool is trained directly to match swap tests on held-out examples, it can beat raw parts; optimizing neat reconstruction alone does not align with cause and effect.
- **Exact break test:** Compare unsupervised SAE latents, raw neurons, and supervised DAS on MIB Track 2 counterfactual interchange accuracy on held-out prompts: if unsupervised SAEs fail to beat raw neurons while supervised DAS wins, then unsupervised reconstruction sparsity is an insufficient proxy for causal variable localization.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **MIB (Mechanistic Interpretability Benchmark)** | a standardized causal scorecard across 2 tracks, 4 tasks, and 5 models comparing circuit and variable localization |
| **SAEBench** | a downstream task scorecard showing that neat reconstruction curves do not guarantee unlearning or prevent feature absorption |
| **SPD / tPD (Parameter Decomposition)** | splitting the weight blueprint directly into minimal rank-1 parts U_c V_c^T that sum back to the original weights |
| **Supervised DAS (Distributed Alignment Search)** | optimizing a rotated subspace directly on counterfactual swaps rather than relying on unsupervised snapshots |

- **Original Course Title:** Weight-Space Interpretability and Evaluation Benchmarks
- **Pinned Primary Source:** `research/deep-surveys/weight-space-interpretability-and-eval-benchmarks.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab12_weight_space_interpretability_and_eval_benchmarks.py`
