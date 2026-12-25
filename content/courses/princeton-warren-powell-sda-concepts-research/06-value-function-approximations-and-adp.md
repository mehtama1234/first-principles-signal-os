# Deep Survey 06: Value Function Approximations & Approximate Dynamic Programming

> **Core Limit:** Waiting and Moving Data  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? A ride-hail dispatcher must decide right now whether to send a driver to a distant rider or hold the driver in a busy downtown area. How can a system estimate the value of waiting or moving without checking every possible tomorrow?

Instead of checking every possible tomorrow, the system learns a simple score for each landing spot right after a choice is made. That score estimates the future value of waiting or moving from that spot. When the score respects natural patterns—like more battery charge always being worth more—it learns fast, though too many variables still overwhelm lookup tables.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Approximate Dynamic Programming replaces exact backward expectation over all future states with a value function approximation evaluated at the post-decision state, updated forward along simulated paths and often constrained to be monotonic.

**Why that mechanism works:** Evaluating the approximation at the post-decision state eliminates the expectation over random outcomes inside the decision optimization, while monotonicity shares information across neighboring states instead of learning every cell from scratch.

**Why this hits a hard limit (Waiting and Moving Data):** Quantifies the future opportunity cost of waiting or moving (holding energy or positioning a vehicle) without paying exponential compute across states, outcomes, and actions.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If enforcing post-decision state evaluation and monotonicity fails to reduce runtime or sample error compared to unguided lookup-table Q-learning on a multi-period storage or dispatch problem, the structural VFA claim is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Value Function Approximation (VFA)** | A learned score estimating the future value of being in a position |
| **Post-Decision State** | The exact landing spot right after your move, before tomorrow's surprise arrives |
| **Max-Operator Bias** | Overestimating the best score when picking the maximum of noisy guesses |

- **Original Course Title:** Deep Survey 06: Value Function Approximations (VFAs) & Approximate Dynamic Programming
- **Pinned Primary Source:** `research/deep-surveys/06-value-function-approximations-and-adp.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab06_value_function_approximations_and_adp.py`
