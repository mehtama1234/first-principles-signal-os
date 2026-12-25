# Why Patching One Wrong Fact Still Leaves Old Memorized Habits Alive

> **Core Limit:** Few Measurements and Broken Readings · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does Erasing One Memorized Answer Still Leave the Old Habit Running on Other Prompts?

When a developer edits a wrong fact inside a language model—or tries to erase a copyrighted passage after fine-tuning—testing the exact edited sentence often appears completely successful. Ask the model *"The Eiffel Tower is in..."* after a local weight edit, and it answers *"Seattle"*.

Ask a slightly different follow-up question—such as *"What country is the Eiffel Tower in?"*—and the model still answers *"France"*. A single fact or memorized passage rarely lives in one isolated box. Related clues stay spread across other layers and wording triggers, so a local patch only changes the narrow phrasing you checked.

## Why Prompt-Only Audits, Local Edits, and Single-Layer Erasure Break Down

Auditing what changed between a base model and a fine-tuned chat model through prompt tests alone misses hidden habits that only wake up on untested inputs. Training two separate wide dictionaries—one on the base model and one on the chat model—also fails because their learned feature lists do not line up with each other.

Local weight edits and single-layer straight-line erasure hit a related wall:
- **Local weight edits** locate one middle-layer block that recalls a factual pair and apply a single-rank weight patch. That flips the exact edited sentence, yet leaves surrounding multi-hop facts and paraphrases untouched.
- **Single-layer straight-line erasure** removes every straight-line direction that a simple flat classifier could read at one layer. Even then, curved multi-step readouts or later layers can still recover or route around the erased signal.

## Why Shared Two-Model Dictionaries and Multi-Trigger Audits Fix the Blind Spot

This problem hits a **Few Measurements and Broken Readings** limit: behavioral tests probe only a tiny slice of possible wording triggers, and local patches touch only one narrow association while leaving distributed pathways intact.

Three concrete methods close this gap:
1. **Joint two-model comparison:** Instead of two separate translators, train one shared wide dictionary that keeps only a handful of entries active while reading and rebuilding both the base model and the fine-tuned model at the same time. Using a plain sum of each model's column lengths—rather than a squared combination—lets shared habits keep balanced strength in both models while newly added chat habits (such as refusal or persona cues) concentrate almost entirely in the fine-tuned model.
2. **Paraphrase and multi-hop ripple checks:** Test whether a memorized sequence relies on one narrow rare prefix or survives rewording, and verify every fact edit on related follow-up questions rather than only the exact patched sentence.
3. **Weight-space surgical removal:** Instead of suppressing only surface scores, isolate and remove the specific single-rank weight subcomponents tied to memorized sequences—demonstrated in `12`-block transformers—while keeping general language ability intact.

## Where This Stops Working — and How to Disprove an Unlearning Claim

If a memorized line truly depends on one narrow prefix trigger and you cut out its exact weight pathway, rephrasing will not bring it back. Whenever clues are spread across many layers and related facts, local edits fail. Even in a shared two-model dictionary, separating a chat-specific direction only flags a candidate; you still need a causal knockout to prove it drives refusal or persona behavior. Surgical weight-space unlearning is also demonstrated up to `12`-block models rather than frontier `70`-billion-weight models.

**Disproof test:** After applying a local fact edit or straight-line concept erasure, test paraphrased prompts, shifted prefixes, multi-hop follow-up questions, and curved multi-step readouts. If the exact edited prompt flips while related questions still recall the original fact or passage, the claim of complete unlearning is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Sparse Crosscoder Model Diffing** | Comparing a base model and a fine-tuned model through one shared dictionary to separate shared habits from newly added ones |
| **ROME (Rank-One Model Editing)** | A localized middle-layer weight patch that flips one fact phrasing without updating related multi-hop facts |
| **INLP / LEACE Concept Erasure** | Projecting out linear directions so linear classifiers stop firing, even when nonlinear paths still hold the signal |
| **Targeted Parameter Decomposition (tPD)** | Isolating and ablating rank-1 weight subcomponents tied to memorized sequences inside a `12`-block transformer |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/model-diffing-memorization-and-unlearning.md`
- **Source SHA-256:** `a59c32a7f79c95fb87ec5313445e64eb2406e3cfa985bc65be1d3c9e222a03ed`
