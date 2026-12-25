# Compute Price Indices, Re-Leasing Risk, and Thin-Market Settlement

> **Core Limit:** Missing or Mixed Information  
> **Course:** `gpu-compute-financing-neoclouds-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can't lenders safely settle hedges or trigger loan margin calls using today's public AI chips rental price charts?

A rental chart built from menu prices can be nudged without a single real trade, while a trade chart in a thin market can be shifted by one small loss-making deal. Worse, live charts still rewrite past numbers after printing. The answer changes only with deep, locked volume rules.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Empirical market-structure researchers audited live AI chips rental indices (Silicon Data, Ornn, AI chips Rental Prices) for retroactive revisions, formula drift, and manipulation cost.

**Why that mechanism works:** Separating posted rate-card indices from thin transaction indices exposes the exact rules—volume thresholds, participant share caps, multi-day windows, and revision policies—needed before tying financial contracts to a benchmark.

**Why this hits a hard limit (Missing or Mixed Information):** Without an immutable, manipulation-resistant price signal, lenders lack reliable market information to price re-leasing risk, mark collateral to market, or settle compute derivatives.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Audit daily captures of public AI chips rental indices over 60 days; if past daily values never revise by more than 0.1% and moving the settlement print requires more capital than the derivative payoff, the thin-index claim is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Re-Leasing Risk** | the exposure a lender faces when an initial contract ends and aging hardware must rent at market rates |
| **Posted-Price vs Transaction-Index Manipulation** | nudging a menu chart for free versus moving a thin trade chart with a small loss-making deal |
| **Retroactive Index Restatement** | rewriting previously printed daily benchmark numbers after contracts referenced them |

- **Original Course Title:** Compute Price Indices, Re-Leasing Risk, and Thin-Market Settlement
- **Pinned Primary Source:** `research/deep-surveys/compute-price-indices-and-market-risk.md` (`sha256: pinned-in-course...`)
