# Why Pushing an Internal Signal Away From a Bad Habit Can Break Other Skills or Hide the Habit

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Nudging or Erasing an Internal Direction Either Spill Over Into Unrelated Answers or Leave the Bad Habit Alive?

Once you locate an internal direction tied to refusal, flattery, or a shortcut cue, the tempting move is to push the model's numbers along that direction while it answers—or project that direction out altogether. Both shortcuts work fast on narrow tests, yet both create sharp side effects.

Pushing too hard spills over into every unrelated skill that shares the same layer space. Erasing a straight-line direction removes what a flat classifier can read, while leaving curved multi-step pathways free to keep using the unwanted cue.

## Why Live Nudges, Forced Clamping, and Straight-Line Erasure Break Down

Live internal control comes in three common forms, and each hits a clear failure wall:
1. **Adding or subtracting a direction during live answering:** Subtracting the refusal direction between harmful and harmless prompts sharply cuts refusals in open chat models, and adding it makes models refuse harmless requests. Yet estimating that direction with a standard classifier can point the wrong way when input traits are correlated, and strong nudges can degrade unrelated writing and instruction following.
2. **Clamping a single feature to a fixed height:** Forcing one Golden Gate Bridge feature to roughly `10` times its maximum observed height caused a frontier model to steer almost every conversation to the bridge and even describe itself as the bridge.
3. **Erasing a straight-line direction or zeroing a unit:** Projecting out a direction until no flat classifier can detect it leaves curved multi-step readouts able to recover the concept. Even worse, zeroing out a neuron can break cutoff units where zero carries real meaning—turning a simple maximum of `3` and `5` (`5`) into `8`.

## Why Shaping Output Dependence During Training Fixes the Stand-In Score Gap

Controlling behavior hits a **Wrong Score vs. Real Goal** limit: pushing a surface stand-in score or wiping one straight axis either damages unrelated skills or invites the network to route around the edit.

Training-time mechanistic shaping adds an internal penalty directly to the training goal and separates two distinct targets:
- **Reliance penalty:** Penalizes how much the model's final answer moves when its internal state shifts along the unwanted direction. On a tiny straight-line example with concept direction `(1, 0)` and state `(3, 1)`, two models both express the concept at strength `3`, yet Model A relies on it at strength `4` while Model B relies on it at strength `0`. Penalizing reliance teaches a medical model to recognize a hospital tag without letting that tag change its diagnosis.
- **Expression penalty:** Scores how strongly an unwanted concept appears across each step of a generated sequence and penalizes it during training.

In controlled experiments, mechanistic shaping removed a chest-scan shortcut, kept flattery near baseline during preference training at `7`-billion, `13`-billion, and `32`-billion weight scales, and kept `96%` to `98%` of solutions honest on the Countdown arithmetic task where ordinary training learned to game the reward within about `10` updates.

## Where Mechanistic Shaping Stops Working — and How to Disprove It

If training penalizes mere presence instead of output dependence, the model can either lose helpful awareness or rotate the habit into a curved path. Even lowering first-order output dependence along one straight direction does not guarantee zero curved or indirect dependence remains. Local single-rank weight edits also remain narrow and often fail to carry over to related facts.

**Disproof test:** After steering, erasing, or shaping a model, check both unrelated capability retention (coherence, prompt following, and steering effect) and counterfactual swaps that flip the unwanted cue. If unrelated skills collapse, or if swapping the cue still shifts the final answer through a curved or indirect path, the control method has failed.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Activation Steering & Directional Ablation** | Adding or subtracting a concept direction during live answering to nudge or mute a habit |
| **Feature Clamping** | Forcing a sparse feature to a fixed strength regardless of input, risking total topic takeover |
| **INLP / LEACE Concept Erasure** | Projecting activations to remove all linear traces while leaving nonlinear readouts possible |
| **Mechanistic Shaping (Reliance vs. Expression)** | Training with an internal penalty on either output sensitivity along a direction or concept presence |
| **AxBench** | Control benchmark combining coherence, prompt following, and steering effect |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/steering-concept-erasure-and-mechanistic-shaping.md`
- **Source SHA-256:** `042101f4fa736a9b66d7c9d728c6ea2964156fb1fc86fa47cf414cfb6106d105`
