# Deep Survey 02: Foundations of RL, step-ahead value Equations, and Value/Policy Approximation

> **Core Limit:** Feedback and Delay  
> **Course:** `nvidia-rl-for-real-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a learner credit an early decision when rewards arrive many steps later and there are too many situations to list in a table?

When a final score arrives after a long delay, waiting until the end fills your feedback with later luck and noise, hiding which early move deserves credit. Instead, you keep a running guess of how good each situation is and compare what happened next against that guess. The answer changes when your running guess is very wrong, because relying too heavily on a bad guess trades away late noise for steady bias.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Moved from tabular step-ahead value dynamic programming and Q-learning to neural value/policy approximation with reward-to-go, baselines, 1-step advantage, and Generalized Advantage Estimation (GAE) across Lectures 02 and 03.

**Why that mechanism works:** Passing value estimates one step backward via step-ahead value backups and subtracting a state baseline removes irrelevant past rewards and averages out downstream random events, shrinking the variance of each parameter update.

**Why this hits a hard limit (Feedback and Delay):** Directly addresses the feedback-or-delay limit: delayed outcomes entangle an early action with every subsequent action and random event, while finite tables cannot store values when state spaces explode.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If full-episode undiscounted returns without baselines or temporal-difference bootstrapping consistently match or beat baseline-subtracted GAE updates on long-horizon noisy tasks with equal sample budgets, this causal account is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Bellman Contraction Operator** | the step-by-step rule that pulls running guesses closer to the true long-term score at rate gamma |
| **Reward-to-Go (REINFORCE)** | giving credit only from future scores after a move, ignoring past scores |
| **Actor-Critic Baseline** | comparing each outcome against the average guess for that state so mediocre moves are not praised |
| **Generalized Advantage Estimation (GAE)** | a dial that blends short-horizon guess comparisons with longer delayed outcomes to trade noise against bias |

- **Original Course Title:** Deep Survey 02: Foundations of RL, Bellman Equations, and Value/Policy Approximation
- **Pinned Primary Source:** `research/deep-surveys/02-foundations-bellman-and-value-approximation.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_foundations_bellman_and_value_approximation.py`
