# Transcoders, Crosscoders, and Attribution Graphs

> **Core Limit:** Waiting and Moving Data  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can we map which early hidden clues actually feed into later clues across layers during a single answer?

A snapshot of one layer shows active clues, but not how they move forward. Replacing each hidden block with a sparse bridge maps input clues directly to output clues so we can trace a clear path of steps across layers. This traced path stays reliable only if leftover unmapped gaps do not carry the real answer.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Trained sparse transcoders to map each MLP block's input to its output through a sparse feature code, then stacked them across layers to build prompt-specific attribution graphs.

**Why that mechanism works:** Standard SAEs only reconstruct activations at one point, leaving the nonlinear MLP transition opaque. Mapping MLP input directly to MLP output through sparse codes exposes explicit linear weights from earlier features to later features.

**Why this hits a hard limit (Waiting and Moving Data):** Multi-hop reasoning and forward planning depend on waiting and movement of intermediate information across layers (such as computing 'Texas' before 'Austin' or activating a rhyme word before the line ends). Attribution graphs trace that cross-layer movement directly on a single prompt.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If leftover unmapped gaps or shifting attention routes carry most of the signal, the traced feature path misses the real cause of the output.
- **Exact break test:** Intervene directly on the traced intermediate feature (for example, suppress or swap the 'Texas' feature in the real model): if the final output ('Austin') does not shift as predicted by the attribution graph, then the traced edge was an artifact and the real computation traveled through unmodeled mismatch errors error.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Transcoder** | a sparse bridge trained to imitate an MLP block by mapping its input to its output |
| **Attribution Graph** | a prompt-specific map of which earlier clues drive later clues and final outputs |
| **Causal Mediation Analysis** | swapping an intermediate clue between paired prompts to measure how much output shifts |
| **Dark Matter Error Node** | the unmodeled leftover gap between the sparse bridge output and the real MLP output |

- **Original Course Title:** Transcoders, Crosscoders, and Attribution Graphs
- **Pinned Primary Source:** `research/deep-surveys/transcoders-crosscoders-and-attribution-graphs.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab06_transcoders_crosscoders_and_attribution_graphs.py`
