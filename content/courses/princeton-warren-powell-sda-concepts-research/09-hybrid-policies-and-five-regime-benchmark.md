# Deep Survey 09: Hybrid Policies & The 5-Regime Energy Storage Benchmark

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## A town battery reusable mapping rules faces wild electricity prices one month and steady weather forecasts the next. Why does a single fixed rule lose money when the weather or price pattern shifts?

Each simple rule relies on one shortcut, such as trusting a price cutoff or trusting a weather forecast. When prices swing wildly or a forecast turns noisy, that shortcut breaks down. Adding a tunable buffer to a planned rule creates a blend that absorbs forecast errors during a shift. However, if the shift happens faster than you can tune the buffer, even a blend falls behind.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Powell and Meisel benchmarked all four pure policy classes (PFA, CFA, VFA, deterministic DLA) and hybrid combinations (DLA+CFA, VFA+PFA, CFA+PFA) across five distinct regimes of the same energy storage problem.

**Why that mechanism works:** Each pure policy relies on a different structural proxy—price cutoffs ignore time-varying load, deterministic lookaheads trust point forecasts, and static value tables lag shifting regimes—whereas a hybrid pairs a forward plan or value table with a tunable reserve parameter tuned directly in a simulator.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** Closes the mismatch between a simplified planning proxy and the true random-jitter payoff when volatility and forecast accuracy change across regimes.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a single pure policy class (such as pure deterministic DLA or pure threshold PFA) achieves the highest fraction of posterior-optimal profit across all five energy-storage regimes without hybridization or regime-specific switching, the multi-regime hybrid advantage is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Five-Regime Energy Storage Benchmark** | Five test worlds built from one battery model where each of the four pure rules and a blend wins in its matching world |
| **DLA+CFA Hybrid** | A rolling forward plan paired with tunable reserve bounds that protect against bad forecasts |
| **VFA+PFA Hybrid** | A learned future-value table paired with fast price-cutoff rules for sudden spikes |

- **Original Course Title:** Deep Survey 09: Hybrid Policies & The 5-Regime Energy Storage Benchmark
- **Pinned Primary Source:** `research/deep-surveys/09-hybrid-policies-and-five-regime-benchmark.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab09_hybrid_policies_and_five_regime_benchmark.py`
