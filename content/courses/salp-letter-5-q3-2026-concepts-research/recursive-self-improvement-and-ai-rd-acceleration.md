# Recursive Self-Improvement, Automated AI R&D & Compute vs. Experiment Bottlenecks

> **Core Limit:** Feedback and Delay  
> **Course:** `salp-letter-5-q3-2026-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can faster AI code writing accelerate research only up to a hard ceiling unless AI also shrinks physical experiment wait times?

Research needs both writing new ideas and waiting for physical training runs to finish in the oven. Speeding up ideas a hundredfold still hits a hard ceiling if the oven wait stays fixed. Self-improvement only bends progress sharply upward when AI discovers a shortcut that shrinks the oven wait itself.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** AI R&D automation speeds up cognitive research tasks (coding, experiment scripting, idea ranking) while physical compute runs and integration tests remain serial bottlenecks (arXiv:2603.03992).

**Why that mechanism works:** Separating cognitive labor time T_cog from physical experiment time T_exp under Amdahl's Law shows that cognitive speedups alone cap total loop acceleration at 1 / f_exp, whereas algorithmic shortcuts that cut T_exp enable genuine compounding.

**Why this hits a hard limit (Feedback and Delay):** It distinguishes real feedback-loop acceleration from hype-driven extrapolations that ignore compute queues and reliability thresholds (METR 50% vs 80% horizons).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Model an R&D loop with 40% physical experiment wait as cognitive speed scales 1x to 100x; if speeding up cognitive labor 100x broke past a 2.5x loop speedup without shrinking physical experiment time, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Recursive Self-Improvement (RSI) / AI R&D Automation** | using AI models to speed up the ideas and shortcuts that build the next AI model |
| **Amdahl's Law Compute Bottleneck (arXiv:2603.03992)** | the hard ceiling when faster ideas still wait on fixed physical oven time |
| **METR 50% vs. 80% Task Time Horizon** | the gap between completing half of long tasks versus running reliably without human rescue |
| **Algorithmic Efficiency Multiplier** | shortcuts that cut the physical compute needed to test or train a new capability |

- **Original Course Title:** Recursive Self-Improvement (RSI), Automated AI R&D & Compute vs. Experiment Bottlenecks
- **Pinned Primary Source:** `research/deep-surveys/recursive-self-improvement-and-ai-rd-acceleration.md` (`sha256: pinned-in-course...`)
