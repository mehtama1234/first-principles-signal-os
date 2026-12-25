# Deep Survey 07: Direct Lookahead Approximations & Rolling Forecasts

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## A microgrid controller plans battery charging for the next 24 hours, executes only the first hour, and then throws away the rest of the plan to re-solve from scratch an hour later. Why do reusable mapping rules keep re-planning instead of trusting one long schedule?

A forecast cannot predict every surprise, so a long plan quickly drifts off course. By planning over a short moving window and only taking the first step, the controller can adjust as fresh weather and price news arrive while respecting hard physical limits. However, if the window cutoff ignores what happens right after the horizon ends, the plan may drain the battery dry.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Direct Lookahead Approximations solve a simplified, finite-horizon lookahead model (via horizon truncation, stage/outcome aggregation, or MCTS rollouts) at each step, implement only the immediate decision, and re-solve on a rolling horizon as new information arrives.

**Why that mechanism works:** Solving an explicit multi-period model enforces coupled physical and operational boundary constraints across time, while rolling re-planning incorporates fresh observations without needing a full-horizon random-jitter tree.

**Why this hits a hard limit (Hard Physical Boundary Law):** Prevents violating hard physical boundaries (battery capacity, grid limits, crew schedules) while keeping lookahead computation tractable over a truncated window.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a rolling-horizon lookahead with horizon truncation and point forecasts incurs fewer boundary violations and lower cost than both an open-loop static plan and a reserve-adjusted lookahead under forecast errors, the point-forecast warning is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Direct Lookahead Approximation (DLA)** | Solving a simplified model of a future window and taking only the first step |
| **Horizon Truncation** | Cutting off the planning window after a fixed number of hours |
| **Monte Carlo Tree Search (MCTS)** | Sampling promising branches of a discrete future tree using fast default rollouts |

- **Original Course Title:** Deep Survey 07: Direct Lookahead Approximations (DLAs) & Rolling Forecasts
- **Pinned Primary Source:** `research/deep-surveys/07-direct-lookahead-and-rolling-forecasts.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_direct_lookahead_and_rolling_forecasts.py`
