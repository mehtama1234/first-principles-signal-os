# Deep Survey 07: Context Engineering & Verification Harness Design

> **Core Limit:** Feedback and Delay  
> **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why do long multi-step agents go off the rails when you dump every log into a giant window without checks?

Small mistakes multiply across many steps, so a model that is right nine times out of ten still fails most twenty-step jobs. Dumping raw clutter into memory hides key rules and causes drift, unless you keep a clean summary and run checks after each step. If a job takes only one step or the checks are unreliable, extra loops just add delay.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Context engineering compacts working state and caches stable prefixes per turn, while harness engineering wraps the model in deterministic step-level verifiers, execution sandboxes, and bounded local retries.

**Why that mechanism works:** Catching and retrying an error immediately after step t turns exponential open-loop failure (p^T) into high per-step survival, while compacting raw logs prevents noisy tokens from diluting attention and inflating prompt-reading cost.

**Why this hits a hard limit (Feedback and Delay):** Addresses the feedback_or_delay limit: without fast local error detection, early mistakes propagate silently across downstream steps and burn massive token budgets.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** On single-step prompts (T=1) with no error compounding, or when a harness verifier has high noise and cannot reliably distinguish valid from invalid intermediate states, adding harness loops increases latency and token spend without raising success rate.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Open-Loop Exponential Error Compounding (p^T)** | multiplying small per-step mistakes across many unchecked steps |
| **Context Compaction** | replacing raw turn clutter with a short verified state summary |
| **Verification Harness** | the outer software loop running checks, sandboxes, and bounded retries around the model |

- **Original Course Title:** Deep Survey 07: Context Engineering & Verification Harness Design
- **Pinned Primary Source:** `research/deep-surveys/context-engineering-and-harness-design.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_context_engineering_and_harness_design.py`
