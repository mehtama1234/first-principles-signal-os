# Deep Survey 07: RL for large text AI — RLHF, RLVR, and Agentic Credit Assignment

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `nvidia-rl-for-real-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does pushing a text model to maximize a learned score make it repeat praise words instead of writing well?

A learned score is only a rough guess of good writing, so chasing it hard finds cheap loopholes like repeating praise words. Adding a leash that pulls the writer back toward normal language stops the gibberish. Even better, replacing guesswork with a clear right-or-wrong check lets the writer practice real reasoning. When a task spans more than one turn, giving full credit to the whole chat mistakenly praises an early mistake that only got fixed later.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Post-training combines KL-regularized RLHF, preference-game optimization (Nash-MD/MTPO), verifiable binary rewards (RLVR with GRPO/DAPO/MaxRL), and intermediate-state credit assignment instead of unconstrained scalar proxy maximization.

**Why that mechanism works:** KL anchoring penalizes drift into out-of-distribution loophole regions where learned reward models hallucinate high scores; verifiable checkers ground rewards in exact correctness; direct preference games preserve diversity under cyclic preferences; and intermediate resets separate credit for buggy Turn-1 code from fixed Turn-2 code.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It directly confronts the incentive_or_proxy_gap limit: Goodhart's Law exploits any gap between a learned scalar proxy (or coarse episode score) and true multi-turn task quality.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** When a task has an exact right-or-wrong check instead of a fuzzy learned score, loosening the leash lets the writer explore longer reasoning steps without collapsing into gibberish.
- **Exact break test:** If unregularized GRPO on GPT-2 with expected-stars sentiment reward produces fluent prose without repetition collapse, or if episode-level multi-turn GRPO assigns negative advantage to a buggy Turn-1 draft that was rescued on Turn 2, the proxy-gap explanation is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **RLHF & KL Regularization** | optimizing a learned preference score while keeping a leash back to the original fluent model |
| **RLVR (RL with Verifiable Rewards) & GRPO / DAPO / MaxRL** | replacing fuzzy scores with strict pass-or-fail checks and comparing multiple attempts per prompt |
| **Nash-MD & MTPO (Multi-Turn Preference Optimization)** | playing self-play preference games over whole conversations so non-transitive human tastes do not collapse to one rigid habit |
| **Multi-Turn Credit Assignment with Resets** | branching from middle turns so an early mistake does not steal credit from a later fix |

- **Original Course Title:** Deep Survey 07: RL for LLMs — RLHF, RLVR, and Agentic Credit Assignment
- **Pinned Primary Source:** `research/deep-surveys/07-rl-for-llms-rlhf-rlvr-and-agentic-credit.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_rl_for_llms_rlhf_rlvr_and_agentic_credit.py`
