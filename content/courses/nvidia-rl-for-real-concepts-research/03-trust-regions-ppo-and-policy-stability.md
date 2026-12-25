# Why One Oversized Update Poisons Every Batch of Practice Data After It

> **Core Limit:** Hard Physical Boundary Law · **Course:** `nvidia-rl-for-real-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does one oversized change to a decision rule ruin all future learning instead of costing just one step?

When you train a static classifier on a fixed photo album, one bad weight update only hurts that single step. The photo album stays clean, so the next update can recover. In active trial-and-error learning, the current decision rule chooses which situations you visit next. One oversized update breaks the rule, which means the next batch of practice runs visits bad situations and feeds broken feedback back into training.

You cannot fix this just by shrinking raw weight changes. Where action probabilities change steeply, a tiny tweak in raw weights causes a huge jump in behavior. Where probabilities are flat, a tiny global step size makes training crawl. The safe limit must be measured in how much the rule's actual choices shift, not how far its internal weights move.

## Why raw weight steps and naive batch reuse break

To avoid throwing away expensive practice runs after a single weight-nudge step, learners reuse the same batch of runs across multiple passes. They score a candidate new rule by taking the ratio of the new choice probability to the old choice probability, multiplied by how much better each move turned out than expected.

That reuse shortcut only stays valid while the new rule stays close to the old rule that gathered the batch. Once the new rule moves far away, it would visit completely different situations than the ones recorded in the batch, so the reused score becomes fiction. Exact step-size methods solve this by computing curvature in choice-probability space, running about 10 inner step-by-step solves per update, and shrinking the step by halves until the average choice shift stays under a fixed budget (around 0.01). That exact procedure is slow, clashes with shared networks, and does not fit plain minibatch training.

## Why capping the choice-shift ratio fixes the boundary limit

The root limit is a **Hard Physical Boundary Law** in behavior space: a reused batch of runs only tells the truth inside a tight neighborhood around the rule that collected it. Lecture 04 and Exercise 1 show how modern step-limited updates respect that boundary using plain first-order training:

1. **Clip the probability ratio instead of solving curvature:** On a batch of 4,096 steps reused for 10 passes of 256-step minibatches, stop giving extra credit whenever a move's probability ratio leaves a tight band such as 0.8 to 1.2 (clip margin 0.2). This keeps updates fast and simple while preventing single-pass blowups.
2. **Track live health signals:** Healthy training keeps average behavior shift near 0.01 to 0.02, clipped steps around 10% to 30%, value-prediction fit moving toward 1, slow steady drop in randomness, falling value error, and rising episode return.
3. **Pair the cap with practical guards:** Published audits cited in Lecture 04 show that much of the practical stability comes from engineering guards around the cap—normalizing advantage scores, normalizing observations and rewards, capping overall update size at 0.5, separating time-limit stops from true task failures, and using separate actor and value networks.
4. **Adapt the same step-small rule across domains:** When thousands of parallel robot simulations run on one chip, huge batches make fresh-batch reuse fast enough to learn walking in minutes. In text-generation training, teams keep two separate tethers: a step-to-step tether so updates stay stable, and a tether back to a frozen starting model so writing stays sane. Group-based methods even drop the separate value network and compare a group of answers to the same prompt against their own group average.

## Where this stops working — and how to disprove it

**Ratio clipping is not a true hard fence.** Once a move's probability ratio crosses outside the 0.8 to 1.2 band, the clipped score goes flat and produces zero push. That means *nothing pulls the ratio back* if update momentum or 10 repeated passes carry the weights further away. If you do not monitor actual behavior shift and stop the pass loop early, the rule can still drift out of the safe zone and collapse. Likewise, exact curvature methods lose their strict step-by-step improvement guarantee once real estimated scores and average shift replace exact scores and worst-state shift.

**How to disprove this explanation:** Run multi-pass rule updates on CartPole or LunarLander with no choice-shift bound, no ratio clipping, and no tiny learning rate. If the rule grows its score steadily across runs without sudden collapse, this explanation is wrong. Likewise, if running many passes with ratio clipping alone never allows behavior shift to drift past the safe band, the zero-pull caveat is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| KL Divergence Trust Region (TRPO) | A hard step budget measured in action-probability shift rather than raw weight distance, solved via Conjugate Gradient and backtracking line search |
| Fisher Information Matrix / Natural Gradient | The curvature table that maps raw weight tweaks to actual shifts in action probabilities |
| Clipped Surrogate Objective (PPO) | A fast first-order cap that zeroes extra reward once the new-to-old probability ratio leaves $[1-\epsilon, 1+\epsilon]$ |
| Reference KL Regularization (RLHF / DPO) | A tether keeping a text model close to a frozen starting model so it stays sane, distinct from the step-to-step update tether |
| Group Relative Policy Optimization (GRPO) | Replacing a separate value network with the average score of a group of candidate answers to the same prompt |
| Soft Actor-Critic (SAC) / TD3 | Replay-buffer continuous control methods used when real interaction data is too costly for on-policy discard |

- **Survey Source:** `nvidia-rl-for-real-concepts-research/research/deep-surveys/03-trust-regions-ppo-and-policy-stability.md` (`sha256: 298228ad533904ca25de4ef6d73cbaa98972ab4ee296e86ad046a36ee9f2c39d`, `complete_source_read`)
- **Primary Lecture 04:** `raw-material/auto-ingested/04.txt` (`sha256: edb38e48786810c7417703fd609d2bfaa8f8a28e383dc5e5c559316beb164f62`, 29 pages)
- **Primary Exercise 1:** `raw-material/exercises/ex1-ppo-README.md` (`sha256: 9b87be06abf728bdb6f25b8b1baf4de76815634fc981ff38208ec4b346e6b753`, 129 lines)
- **Evidence Boundary:** Lecture 04 synthesizes published studies and diagnostic rules of thumb without raw run logs; Exercise 1 defines the coding progression and 8–15 minute CPU runtime without publishing final score tables.
