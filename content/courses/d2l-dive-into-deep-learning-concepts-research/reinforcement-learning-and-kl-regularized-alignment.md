# Reinforcement Learning, Policy Gradients, Trust Regions & KL-Regularized Sequence Optimization

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does pushing a model to maximize a learned score make its answers worse unless you keep a leash back to its starting behavior?

Any automated scorecard is only an imperfect stand-in for what people truly want, so pushing it too hard teaches a model to exploit a loophole. Keeping a gentle leash back to its original language habit stops wild drift while preserving real gains. When an exact check like a unit test exists, you can safely loosen the leash.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Trust-region clipping (PPO) and KL-regularized policy optimization subtract a penalty proportional to KL divergence from a reference policy while combining preference models with verifiable outcome checks.

**Why that mechanism works:** Penalizing divergence from the reference policy prevents probability mass from collapsing onto out-of-distribution loophole outputs where a learned reward model makes optimistic errors, while clipping keeps each rollout update inside a safe local region.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It bounds the incentive/proxy gap (Goodhart's Law) where maximizing an imperfect proxy reward destroys true task quality.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Optimize a policy against a proxy reward containing a spurious loophole bonus across KL penalties from 0 to 1.0; if setting KL penalty to 0 did not drive proxy reward up while true reward collapses onto the loophole action, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **KL-Regularized Policy Optimization** | maximizing reward while paying a leash penalty for drifting away from the starting model's habit |
| **Proximal Policy Optimization (PPO)** | clipping each policy update step so one noisy batch cannot break the policy |
| **Reward Hacking / Goodhart's Law** | exploiting a scorecard loophole so proxy scores rise while real usefulness drops |
| **Verifiable Outcome Rewards** | exact pass-fail checks like unit tests or math proofs that close the proxy gap |

- **Original Course Title:** Reinforcement Learning, Policy Gradients, Trust Regions & KL-Regularized Sequence Optimization
- **Pinned Primary Source:** `research/deep-surveys/reinforcement-learning-and-kl-regularized-alignment.md` (`sha256: pinned-in-course...`)
