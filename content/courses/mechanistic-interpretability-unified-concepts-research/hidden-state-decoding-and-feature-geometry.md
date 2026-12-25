# Why Single-Word Readouts Miss Rich and Circular Internal States

> **Core Limit:** Missing or Mixed Information · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does Forcing a Middle Layer to Guess One Next Word Hide What the Model Knows?

When researchers want to see what a language model is thinking at a middle layer, the classic shortcut is to pass that middle list of numbers straight into the final word-picking table. That forces the entire internal state through a single next-word guess.

That shortcut throws away most of what the layer is holding. A middle layer often stores multi-word facts, intermediate reasoning steps, or repeating cycles like days of the week and months of the year. Squeezing all of that into one single word—or onto one straight measurement line—either garbles the reading or merges distinct states together.

## Why Fixed Word Projections and Straight-Line Readouts Break Down

Fixed word-table readouts fail for two concrete reasons. First, a single next-word guess has too narrow an output channel to express a multi-word description, a hidden goal, or an intermediate step in a multi-hop question. Second, early and middle layers store their numbers in rotated internal coordinate systems that do not line up with the final word-picking table yet. Because of that rotation, a direct word-table check safely shows *where* an answer starts to appear, not *how strong* the internal signal truly is.

Straight-line one-dimensional readouts hit a second failure on cyclic concepts. Models often arrange repeating concepts—such as days of the week, months of the year, or clock-like remainder numbers—around a two-dimensional circle inside their middle layers. Projecting a circle onto one straight axis folds opposite points on the ring onto the exact same number, erasing half of the cycle.

## Why Model-Based Decoding and Two-Dimensional Readouts Recover the Hidden Structure

This problem is governed by a **Missing or Mixed Information** limit: a narrow one-word projection or one-axis measurement discards multi-word structure, rotated coordinates, and two-dimensional ring geometry.

Two changes widen the readout channel:
1. **Using a full language model as the translator:** Instead of multiplying a middle state by a fixed word table, researchers copy that internal state into a placeholder spot inside a target inspection prompt—or pass it into a dedicated trained translator model—so full multi-step curved layers can describe the state in multi-word plain English.
2. **Reading cyclic concepts with two axes instead of one:** Decoding both horizontal and vertical coordinates on a two-dimensional plane recovers the exact angle around the ring, separating opposite months or days that a one-dimensional straight line collapses together.

## Where Natural-Language Translators Stop Working — and How to Disprove a Reading

If a concept is already lined up as a single next word, a fixed word-table readout still tells you which layer brings it forward. Once you switch to a full language-model translator to read rich multi-word states, a new danger enters: the translator has strong language habits of its own. It can produce fluent, confident descriptions driven by the wording of the inspection prompt rather than by the copied internal numbers.

**Disproof test:** Copy a random or zeroed-out number list into the exact same inspection prompt and compare the translator's output against the real internal state. If the translator still generates confident, specific descriptions from the prompt wording alone, the reading is translator guesswork rather than real stored information. Every decoded claim also requires a causal edit in the source model to confirm the model actually uses it.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Logit Lens / Tuned Lens** | Projecting middle-layer numbers onto the final word table, optionally after a learned linear alignment |
| **Patchscopes** | Copying a hidden state into a target inspection prompt so a language model translates it into multi-word text |
| **LatentQA / Activation Oracles / PatchLens** | Trained natural-language decoders and contextual patching checks that answer open questions about hidden states |
| **2D Circular Feature Manifold** | A ring-shaped arrangement of cyclic concepts whose full angle is lost if squashed onto one straight line |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/hidden-state-decoding-and-feature-geometry.md`
- **Source SHA-256:** `1821990ed21bfef8a365227ba3c85628ef8a4aea578adaaba5b4ab0cf2efa5d9`
