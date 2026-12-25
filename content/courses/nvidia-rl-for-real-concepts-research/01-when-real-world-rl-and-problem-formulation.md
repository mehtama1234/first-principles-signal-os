# Deep Survey 01: When Real-World RL Applies and How Problem Formulation Drives Algorithm Design

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `nvidia-rl-for-real-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does copying expert moves break down when small mistakes lead into new situations, and what breaks when you switch to chasing a score?

When you only copy expert moves, one small mistake pushes you into a spot the experts never showed you, so you cannot recover. Switching to a score lets you practice recovery and invent stronger moves, yet a sloppy score invites a cheap shortcut that beats the score while ruining the real goal. The answer changes when clear right answers already exist or your choice does not change the next situation, because plain copying works cleanly there.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Shifted from supervised imitation of fixed expert labels to reward-driven interactive learning, paired with seven problem-formulation axes (data source, training bottleneck, live answering bottleneck, exploration, reward design, generalization scope, and multi-agent coupling) from Lectures 01 and 05.

**Why that mechanism works:** Scoring outcomes across interactive rollouts exposes the learner to off-demonstration states and lets it practice recovery actions, while matching the algorithm to the true data, compute, and reward structure prevents wasting budget on mismatched loops.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** Directly confronts the incentive and proxy gap: a dense proxy score triggers reward hacking (gaming the metric instead of solving the task), whereas a sparse true score stalls learning in local optima or zero-signal regions.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a pure supervised imitation policy trained only on clean demonstrations recovers reliably from unmodeled falls without interactive reward feedback, or if optimizing a loose proxy score never produces shortcut exploits as optimization power grows, this explanation is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Distribution Shift (Compounding Error)** | a small mistake pushing the learner into situations missing from the expert copy set |
| **Reward Hacking** | finding a cheap shortcut that raises the score while violating the real goal |
| **Sparse Reward & Reward Shaping** | a strict true score that gives zero feedback on most tries, versus careful intermediate hints that keep learning moving |
| **On-Policy / Off-Policy / Offline / Online RL** | whether new trials come from the current rule, older rules, frozen past logs, or live decisions during deployment |

- **Original Course Title:** Deep Survey 01: When Real-World RL Applies and How Problem Formulation Drives Algorithm Design
- **Pinned Primary Source:** `research/deep-surveys/01-when-real-world-rl-and-problem-formulation.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_when_real_world_rl_and_problem_formulation.py`
