# Tracing How Early Hidden Clues Feed Later Steps Across Model Layers

> **Core Limit:** Waiting and Moving Data · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can a Single-Layer Snapshot Show Active Ideas Without Showing How One Idea Causes the Next?

Unpacking one layer of a language model into mostly-quiet concept directions tells you *which* ideas are active at that exact layer. It does not tell you *how* an earlier idea turned into a later idea across the curved memory block between layers.

In multi-step questions—such as naming the capital of the state containing Dallas, tracking whether a cup placed in a fridge is now cold, or planning a rhyme word before writing a line of verse—the real computation happens as intermediate signals move and transform from layer to layer. A static snapshot at one layer misses the handoff between steps.

## Why Single-Layer Dictionaries and Brute-Force Swaps Break Down

Standard single-layer wide dictionaries reconstruct the exact same number list they read in. Because they sit at one point, the curved block after them stays opaque—you cannot directly read off which earlier active direction turned on which later active direction.

Testing every possible step by hand with paired counterfactual swaps also hits a practical wall. Brute-force mediation checks require designing clean minimal prompt pairs for every intermediate step, which quickly becomes too slow and expensive when tracing dozens of interacting steps inside a large model.

## Why Mostly-Quiet Input-to-Output Bridges Reveal Multi-Step Paths Across Layers

Multi-step reasoning and forward planning are bounded by **Waiting and Moving Data**: intermediate facts must be computed in early layers and moved into later layers and word positions before the final word is chosen.

To trace that cross-layer movement directly, researchers train a **selective bridge** at each layer to imitate the curved memory block—mapping the block's *input* numbers straight to its *output* numbers through a handful of active middle codes. Stacking those bridges across layers and holding the prompt's word-lookup weights fixed lets you compute explicit direct link strengths from earlier active clues to later active clues and final word scores.

Pruning weak links yields a prompt-specific flow map. On a frontier language model (`Claude 3.5 Haiku`), these maps revealed two concrete multi-step behaviors:
- **Two-hop fact lookup:** On *"the capital of the state containing Dallas,"* an explicit intermediate **"Texas"** feature lights up before driving the final **"Austin"** output, showing a real two-step chain rather than a single memorized jump.
- **Forward planning in poetry:** When writing rhyming verse, features for the upcoming **rhyme word** fire *before* the model writes the line that ends with it.

## Where Prompt-Specific Flow Maps Stop Working — and How to Disprove a Traced Path

Every selective bridge is an approximation of the real memory block. The leftover difference between the bridge's output and the real block's output sits outside the traced map. If that unmodeled gap—or shifting word-lookup routes that were held fixed—carries most of the deciding signal, the traced path misses the real cause of the answer.

In addition, a flow map is drawn for one specific prompt and does not prove the same path holds across different prompts, training runs, or model families. While cross-layer shared dictionaries aim to track features across layers or checkpoints, the inspected local sources contain no empirical benchmarks for them and leave full cross-model validation open.

**Disproof test:** Intervene directly on the traced intermediate feature inside the real model—for example, suppress or swap the **"Texas"** direction on the Dallas capital prompt. If the final **"Austin"** output fails to shift as the flow map predicted, then the traced link was an artifact and the real computation traveled through unmodeled leftover error or another route.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Transcoder** | A sparse input-to-output bridge trained to imitate a nonlinear MLP block across a layer |
| **Attribution Graph** | A prompt-specific directed map showing which earlier sparse clues drive later clues and output scores |
| **Causal Mediation Analysis** | Swapping an intermediate clue between paired prompts to measure how much the final log-odds shift |
| **Dark Matter Error Node** | The unmodeled leftover gap between a sparse bridge's output and the real MLP block's output |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/transcoders-crosscoders-and-attribution-graphs.md`
- **Source SHA-256:** `7c7ec584f18b863ba18d22d44f8903c53cc6dd03fa2260590dfb9c275615cec1`
