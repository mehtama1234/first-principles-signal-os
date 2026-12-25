# Path Dependence, 67% Drawdowns & Non-Ergodic Survival Risk

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `salp-letter-5-q3-2026-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does borrowing too much on a winning, high-volatility bet turn positive average returns into single-path ruin?

Compounding wealth happens along one real path, not across a thousand parallel universes. On a wild ride, using borrowed money creates heavy volatility drag and puts a hard cliff right underneath you—one sudden drop wipes you out before the winning trend returns. Sizing without borrowed money lets you survive brutal swings, unless the underlying bet itself has negative value.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Non-ergodic Kelly sizing (arXiv:0902.2965) and fully-paid-for portfolio governance replace ensemble-return maximization and leveraged concentration after a 67% drawdown.

**Why that mechanism works:** Maximizing single-path time-average growth (l*mu - 0.5*l^2*sigma^2) caps using below the Kelly peak l* = mu/sigma^2 and eliminates forced-liquidation margin cliffs, turning violent volatility from an existential killer into a survivable detour.

**Why this hits a hard limit (Hard Physical Boundary Law):** It removes the absorbing solvency boundary constraint that destroys directionally correct investors during correlated market shocks ('to finish first, you must first finish').

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Simulate 200 paths of a winning high-volatility asset (drift 35%, vol 65%) over 10 years at using 0.5x, 0.83x (Kelly), 2.0x, and 3.0x with an 80% drawdown liquidation cliff; if 3.0x using achieved higher median terminal wealth and survival than unlevered/fractional Kelly, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Non-Ergodicity (Ensemble vs. Time Average, arXiv:0902.2965)** | why average outcomes across parallel worlds diverge sharply from one real compounding path |
| **Kelly Criterion & Volatility Drag (-0.5 l^2 sigma^2)** | the exact using limit beyond which extra borrowed money shrinks real long-term growth |
| **Absorbing Ruin / Forced-Liquidation Boundary** | a margin-call cliff that ends compounding permanently at the trough |
| **Second-Line Risk Governance & Fully-Paid-For Book** | removing borrowed money and adding independent risk checks to survive brutal swings |

- **Original Course Title:** Path Dependence, 67% Drawdowns & Non-Ergodic Survival Risk (Kelly Criterion)
- **Pinned Primary Source:** `research/deep-surveys/convex-volatility-drawdowns-and-survival-risk.md` (`sha256: pinned-in-course...`)
