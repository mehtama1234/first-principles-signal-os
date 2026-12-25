# Deep Survey 05: Post-Training Data, RLVR & Why Reasoning RL Is a live answering Problem

> **Core Limit:** Feedback and Delay  
> **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does training a model to think step by step spend most of its time just waiting on slow answers?

To learn reasoning, a model must write many long drafts and wait for a checker to grade the final answer. While the slowest long draft is still being written, every faster worker sits idle, and if every guess fails, the whole batch teaches nothing. This slows down far less once you cap draft length or refill idle workers with fresh prompts instead of waiting.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** RL with Verifiable Rewards (RLVR / GRPO via NeMo RL + NeMo Gym) replaces learned reward models with programmatic verifiers over groups of G sampled reasoning rollouts, paired with asynchronous or length-capped rollout serving.

**Why that mechanism works:** Deterministic verifiers eliminate preference-proxy hacking on math, code, and GUI tasks, while capping heavy-tailed rollout lengths and decoupling rollout workers prevents 99th-percentile long sequences from stalling the entire AI chips training batch.

**Why this hits a hard limit (Feedback and Delay):** Directly confronts the feedback_or_delay limit: delayed end-of-trajectory grading requires generating long sequential chains before any learning signal arrives, and synchronous batch barriers magnify tail delay.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If every reasoning rollout had identical short length and autoregressive word-by-word writing matched training prompt-reading throughput, rollout generation would stop dominating RL wall-clock time; and if a domain lacks an automated verifier, RLVR cannot run without reintroducing a noisy reward proxy.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **RL with Verifiable Rewards (RLVR / GRPO)** | grading groups of sampled drafts with an automated checker and reinforcing winners |
| **Rollout Straggler Tail** | the slowest outlier draft that forces all other AI chips to sit idle in synchronous batches |
| **Zero-Advantage Group Collapse** | wasted batches where every guess fails or every guess passes, giving zero learning contrast |

- **Original Course Title:** Deep Survey 05: Post-Training Data, RLVR & Why Reasoning RL Is an Inference Problem
- **Pinned Primary Source:** `research/deep-surveys/posttraining-rlvr-and-reasoning-inference.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab05_posttraining_rlvr_and_reasoning_inference.py`
