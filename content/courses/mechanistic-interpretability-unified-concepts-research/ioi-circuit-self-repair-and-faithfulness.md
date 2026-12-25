# The IOI Circuit, Direct vs. Total Effects, Self-Repair, and Circuit Faithfulness

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a part that pushes strongly toward the right answer show almost zero change when you swap or remove it?

A single knockout looks silent whenever a backup part steps in or a later part adjusts to cancel the edit. Because that hidden offset hides an active worker, a zero effect does not mean the part is unused. To tell a backup from a later offset, you freeze downstream parts while editing one route at a time, and you test where the rule should break. This answer changes when a system has no parallel backup and no downstream feedback, so every active part shows up on a single knockout.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Comparing Direct Logit Attribution against single-head patching to uncover the Head 9.6 paradox (+1.18 direct logits vs R = -0.03 total), then adding path patching, distribution-shift failure prediction, and Wang et al.'s three circuit criteria (faithfulness, completeness, minimality).

**Why that mechanism works:** Separating direct effects from total effects exposes backup heads and downstream self-repair that mask active components, while testing a predicted failure mode (repeating both names shrinks the margin from 3.72 to 1.28) verifies that the circuit relies on the exact cue claimed.

**Why this hits a hard limit (Hard Physical Boundary Law):** Over-parameterized networks contain redundant backup paths and self-repairing downstream heads that impose a strict boundary constraint on single-site ablation: any circuit claim that ignores completeness, minimality, or failure prediction will misclassify active components or miss hidden backups.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** In a strictly feed-forward pipeline with no redundant parallel branches and no downstream compensating heads, single-component patching matches direct attribution directly.
- **Exact break test:** If isolating the proposed circuit while mean-ablating everything outside fails to reproduce the model's score gap (low faithfulness), or if knocking out a subset hurts the isolated circuit much more than the full model (low completeness), or if removing the supposed cue fails to weaken the margin under distribution shift, the circuit claim is disproven.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Direct Effect vs. Total Effect** | a part's own direct write versus the net output change after later parts offset or cancel it |
| **Self-Repair (Hydra Effect)** | downstream components reading a perturbation and adjusting to cancel its effect |
| **Path Patching** | editing one component while freezing chosen downstream routes to isolate a single pathway |
| **Faithfulness, Completeness, and Minimality** | three ablation checks testing whether a circuit alone reproduces the task, misses no backups, and contains no dead weight |
| **Induction Head** | a two-layer head pair that copies the token after an earlier match (A B ... A -> B) |

- **Original Course Title:** The IOI Circuit, Direct vs. Total Effects, Self-Repair, and Circuit Faithfulness
- **Pinned Primary Source:** `research/deep-surveys/ioi-circuit-self-repair-and-faithfulness.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_ioi_circuit_self_repair_and_faithfulness.py`
