# Deep Survey 04: Policy Function Approximations and Policy Search

> **Core Limit:** Feedback and Delay  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## A grid battery must decide in milliseconds whether to buy or sell power, so why does a simple price cutoff rule beat a giant future planner?

A cutoff rule reads today's price and acts right away without solving a big math puzzle on the spot. You tune the cutoff offline through repeated trial runs that nudge the numbers up or down after seeing the delayed score. If you had plenty of time and many tangled limits to juggle at once, then a full planner would beat a simple rule.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Using Policy Function Approximations (direct state-to-action rules such as buy/sell price thresholds) tuned offline via simulation-based finite differences or SPSA instead of solving an embedded optimization at every step.

**Why that mechanism works:** Direct lookup or threshold evaluation executes in microseconds at runtime while offline policy search absorbs the delayed episode feedback through common random numbers and two-point SPSA perturbations.

**Why this hits a hard limit (Feedback and Delay):** Bypasses runtime solver latency and handles delayed, noisy episode payoffs when tuning low-dimensional control rules.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare a tuned threshold PFA against a multi-variable optimization solver on a fast low-dimensional battery arbitrage task; if the PFA cannot match runtime speed or if SPSA with tuned stepsizes fails to improve the cutoff over random guessing, the mechanism fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Policy Function Approximation (PFA)** | a direct state-to-action rule with no embedded optimization solver |
| **Simultaneous Perturbation Stochastic Approximation (SPSA)** | nudging all rule parameters together in two opposite trials to estimate the slope |
| **Common Random Numbers (CRN)** | testing two nearby cutoffs against the exact same sequence of random prices |

- **Original Course Title:** Deep Survey 04: Policy Function Approximations (PFAs) and Policy Search
- **Pinned Primary Source:** `research/deep-surveys/04-policy-function-approximations-and-policy-search.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_policy_function_approximations_and_policy_search.py`
