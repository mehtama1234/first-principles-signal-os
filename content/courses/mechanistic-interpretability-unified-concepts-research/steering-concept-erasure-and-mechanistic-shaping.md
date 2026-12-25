# Steering, Concept Erasure, and Mechanistic Shaping

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can nudging or erasing an internal signal either spill over into unrelated answers or leave the unwanted habit alive?

A strong nudge along one internal direction can steer a habit fast, yet cause spillover when other skills share that space. Trying to erase a concept linearly only hides it from flat detectors while curved paths still read it. Teaching the model not to depend on that direction during training keeps the fact visible without letting it drive the answer.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Moved from live answering-time activation steering, directional ablation, and linear concept erasure (INLP/LEACE) to training-time mechanistic shaping that penalizes either concept expression or output reliance along a concept direction.

**Why that mechanism works:** live answering-time nudges and clamping can hijack unrelated text (as in Golden Gate Claude at 10x activation), and linear erasure leaves nonlinear readouts intact. Penalizing output reliance directly reduces the gradient of the model's answer with respect to the unwanted direction without deleting awareness of the concept.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** Behavior control suffers from an incentive or proxy gap: penalizing a surface proxy or zeroing a single axis breaks unrelated skills or invites bypasses, whereas targeting causal reliance aligns the training signal with whether the output actually uses the shortcut.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If training penalizes mere presence instead of output dependence, the model may either lose useful awareness or rotate the habit into a curved path.
- **Exact break test:** After shaping or erasing a concept, test both capability retention on unrelated benchmarks (like AxBench coherence and prompt following) and nonlinear or counterfactual reliance tests: if swapping the concept still shifts the output or unrelated skills collapse, the control method failed.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Activation Steering & Directional Ablation** | adding or subtracting a concept direction during live answering to nudge or mute a habit |
| **Feature Clamping** | forcing a sparse feature to a fixed strength regardless of input, risking total topic takeover |
| **LEACE / INLP Concept Erasure** | projecting activations to erase all linear traces while leaving nonlinear readouts possible |
| **Mechanistic Shaping (Reliance vs. Expression)** | training with an internal penalty on either whether a concept is present or whether the output depends on it |

- **Original Course Title:** Steering, Concept Erasure, and Mechanistic Shaping
- **Pinned Primary Source:** `research/deep-surveys/steering-concept-erasure-and-mechanistic-shaping.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_steering_concept_erasure_and_mechanistic_shaping.py`
