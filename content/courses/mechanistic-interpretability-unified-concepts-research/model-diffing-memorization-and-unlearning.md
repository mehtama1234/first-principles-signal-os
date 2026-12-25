# Model Diffing, Memorization, and Unlearning

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can patching a single wrong fact or checking a few replies still leave old memorized habits hidden inside a tuned model?

A single fact or memorized passage rarely lives in just one neat box. When you patch one phrasing, related clues stay spread across other pathways, so a slightly different trigger still wakes up the old copy. To see what truly changed after tuning, you must compare both models side by side rather than trusting one prompt.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Combined joint base-vs-chat sparse crosscoder diffing (using plain-distance sum of per-model decoder norms) with counterfactual paraphrase tests and weight-space surgical ablation (tPD) instead of relying solely on local rank-one edits (ROME) or single-layer linear erasure (INLP/LEACE).

**Why that mechanism works:** Reading both models through one shared sparse dictionary separates shared knowledge from fine-tuning-specific additions, while paraphrase and multi-hop ripple checks expose where local edits failed to update related pathways.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Auditing fine-tuning, memorization, and unlearning hits a sample support limit: behavioral tests only probe a tiny slice of triggers, and local edits modify only one narrow cue while leaving correlated pathways and nonlinear encodings untouched.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If a memorized line depends on one narrow trigger and you cut out its exact pathway, rephrasing will not bring it back; if clues are spread widely, local edits fail.
- **Exact break test:** Apply a local fact edit (such as ROME) or linear erasure (LEACE/INLP), then test multi-hop follow-up questions, paraphrases, and nonlinear readouts: if the edited prompt flips while related inferences still recall the old fact, the edit was purely local.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Sparse Crosscoder Model Diffing** | comparing a base model and a tuned model through one shared dictionary to separate shared habits from newly added ones |
| **ROME (Rank-One Model Editing)** | a localized weight patch at one memory site that flips a single fact phrasing without updating related inferences |
| **LEACE / INLP Concept Erasure** | projecting out linear directions so linear alarms stop firing, even if nonlinear pathways still hold the copy |
| **Counterfactual Memorization** | measuring how much a verbatim continuation relies on an exact rare trigger rather than general reasoning |

- **Original Course Title:** Model Diffing, Memorization, and Unlearning
- **Pinned Primary Source:** `research/deep-surveys/model-diffing-memorization-and-unlearning.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab10_model_diffing_memorization_and_unlearning.py`
