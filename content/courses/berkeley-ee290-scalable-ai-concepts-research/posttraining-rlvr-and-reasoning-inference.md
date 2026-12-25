# Why Teaching a Model to Reason Is Mostly a Serving Speed Problem

> **Core Limit:** Feedback and Delay · **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does training a model to think step by step spend most of its time just waiting on slow answers?

Pre-training teaches a text model to predict the next word across books, code, and web pages. Turning that base model into a step-by-step problem solver requires a different loop: for every question, the model writes a group of long reasoning drafts, and an automated checker grades whether each final answer is right.

Surprisingly, the weight-update math takes only a small slice of the clock. Most wall-clock time goes into generating those long drafts one word-piece at a time—meaning reasoning training is fundamentally limited by live word-generation speed and waiting for the slowest draft to finish.

## Why Slow Outlier Drafts and All-Fail Batches Stall Learning

Generating reasoning drafts hits three concrete delays that standard training never faced:

- **Word-by-word generation bottlenecks:** Each training step asks the model to write many multi-thousand-word reasoning chains—often **4,000 to 32,000 word-pieces** each. Generating one word-piece at a time is limited by chip memory speed, making draft creation far slower than reading a batch of fixed text.
- **The slowest-draft trap:** In synchronized training batches, the entire chip cluster must wait until the single longest draft finishes before the checker grades the batch and updates weights. When most drafts finish quickly while a rare outlier runs ten times longer, almost every chip sits idle waiting on that one straggler.
- **Delayed, sparse grading signal:** The checker scores only the final answer after thousands of steps. Discovering rare winning moves—sometimes rated **1-in-10,000** by the starting model—takes many tries. Whenever every draft in a group fails (or every draft passes), the group produces zero contrast and teaches the model nothing.

Because of these demands, post-training compute has grown rapidly—jumping from roughly **0.2%** of pre-training (**5,000 out of 2.788 million chip-hours**) in one frontier release to **more than 10%** of pre-training cost in its follow-up.

## Why Exact Checkers, Length Caps, and Asynchronous Refilling Fix the Root Limit

Modern reasoning pipelines attack the core limit—**Feedback and Delay** (`feedback_or_delay`)—on two fronts:

- **Exact programmatic checkers:** Replacing noisy human-preference models with deterministic tests—unit tests for code, exact math checkers, and sandboxed desktop environments—eliminates grading tricks and supplies clean pass-or-fail feedback. Using this verified loop in sandboxed software tasks lifted one desktop-control model's score from **11.1 to 47.4**.
- **Length caps and asynchronous serving:** Instead of freezing the whole cluster for one runaway draft, teams cap maximum draft length and decouple fast draft-writing engines from training clusters, streaming fresh prompts into idle chips and syncing updated weights on the fly.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Verified group training only works in domains where a fast, cheat-proof automated checker exists—such as math, code, or sandboxed computer tasks—and where problem difficulty sits in the informative middle range so neither 0% nor 100% of drafts pass. Open-ended writing or subjective judgment without an exact checker still falls back on noisy stand-in graders.

**How to disprove this explanation:** Run a reasoning training loop where every draft has identical short length and word-by-word generation runs as fast as parallel prompt reading. If draft generation still consumes most of the training clock under those conditions—or if exact verified training works directly on domains with no automated checker—then this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| RL with Verifiable Rewards (RLVR / GRPO) | Sampling a group of $G$ reasoning drafts per prompt, grading each with a deterministic checker, and reinforcing winners without a learned critic |
| Autoregressive Rollout Straggler Tail | The single longest sequential reasoning draft stalling all synchronized GPUs until `<EOS>` |
| Zero-Advantage Group Collapse | Wasted training batches where all $G$ sampled rollouts pass or all fail, yielding zero relative learning signal |
| NeMo RL & NeMo Gym (OSWorld Benchmark) | NVIDIA's verifiable post-training stack and sandboxed GUI checker that lifted Nemotron 3 Nano Omni from 11.1 to 47.4 |
| Asynchronous Inference-Training Sync | Decoupling vLLM/SGLang rollout engines from FSDP training clusters to prevent straggler idle time |

- **Primary Source:** `research/deep-surveys/posttraining-rlvr-and-reasoning-inference.md`
- **Source SHA-256:** `69de355e12dc3ca2a2dcce8a5ce42d666bfbbf9605bc5b6fd645371ca36fa83d`
- **Citations:** UC Berkeley EE 290/194 Fall 2026 (`raw-material/auto-ingested/lecture13.txt`, `lecture14.txt`), DeepSeek-V3 / V3.2 post-training budget (`raw-material/frontier-sources/02-deepseek-v3-mla-moe-fp8.md`), NVIDIA Nemotron 3 Nano & NeMo RL/Gym (`raw-material/frontier-sources/05-nemotron-nemo-rl-posttraining.md`).
