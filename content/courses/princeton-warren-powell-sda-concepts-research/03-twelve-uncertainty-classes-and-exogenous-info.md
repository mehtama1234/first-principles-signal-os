# Deep Survey 03: Twelve Uncertainty Classes and Exogenous Information

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## A store tests a new discount rule using last year's sales log and sees huge profits on paper, so why does the rule flop when launched live?

A past record only shows what happened under old choices, not how customers or rare shocks react to a new guess. When your own choice shifts demand or when rare spikes matter, a replay test lacks real examples of those new outcomes. If outside events never reacted to your choices and never held rare spikes, then a plain past record test would be enough.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Classifying uncertainty into twelve distinct mechanisms (including observation noise, forecast evolution, control errors, rare tails, and decision-dependent arrivals) rather than treating randomness as one static historical trace.

**Why that mechanism works:** Separating purely passive shocks from state-dependent arrivals and rare tails forces evaluation simulators to generate missing live feedback outcomes and tail scenarios instead of replaying fixed logs.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Exposes where finite historical records lack sample support for new policies, preventing over-optimistic backtests from shipping into live operations.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Run a policy tuned on static historical replay in a live feedback simulator where demand responds to price or where rare tail shocks occur; if static replay predicts the same live payoff within sampling error, sample support gaps did not matter.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Exogenous information W_{t+1}(S_t, x_t)** | new outside events that can still depend on your current state and choice |
| **Control (implementation) uncertainty** | the gap between the amount you ordered and what actually arrived |
| **Prognostic uncertainty** | how much a guess about tomorrow shifts as new facts come in |

- **Original Course Title:** Deep Survey 03: Twelve Uncertainty Classes and Exogenous Information
- **Pinned Primary Source:** `research/deep-surveys/03-twelve-uncertainty-classes-and-exogenous-info.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab03_twelve_uncertainty_classes_and_exogenous_info.py`
