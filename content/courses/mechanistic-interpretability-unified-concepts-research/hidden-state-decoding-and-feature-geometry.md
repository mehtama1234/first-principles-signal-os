# Hidden-State Decoding and Feature Geometry

> **Core Limit:** Missing or Mixed Information  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can forcing a middle state to guess one next word hide rich ideas and circular patterns stored inside?

Checking only the next predicted word is like looking through a tiny peephole. Rich ideas and multi-word facts get squeezed into a single word guess, and ideas arranged in a circle cast a flat shadow that merges opposite points. Letting a model translate the hidden state into full sentences reveals far more, if we test against blind guessing.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Replaced fixed single-token unembedding readouts (Logit Lens / Tuned Lens) with model-as-decoder contextual patching (Patchscopes, LatentQA, Activation Oracles, PatchLens) and multi-dimensional subspace readouts for circular curved surfaces.

**Why that mechanism works:** Using the model itself (or a trained activation decoder) to verbalize patched hidden states expands readout bandwidth from one vocabulary token to full natural-language descriptions, while 2D subspace readouts preserve cyclic angles that 1D linear projections collapse.

**Why this hits a hard limit (Missing or Mixed Information):** Hidden-state inspection faces an information limit: projecting high-dimensional intermediate states through a fixed 1D linear axis or single-token vocabulary readout discards multi-token structure, coordinate-frame rotations, and 2D circular geometry.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If an idea is already lined up as one simple next word, the peephole works; when ideas span many words or sit on a circle, richer translation is needed.
- **Exact break test:** Patch a random or null vector into the exact same inspection prompt and compare decoder outputs against the real activation: if the decoder still produces confident descriptions from the prompt template alone, the reading is decoder hallucination rather than genuine internal information.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Logit Lens / Tuned Lens** | a single-word peephole that projects middle states onto the output vocabulary, optionally after a learned linear alignment |
| **Patchscopes** | patching a hidden state into a target inspection prompt so the model translates it into multi-word plain language |
| **LatentQA / Activation Oracles / PatchLens** | trained natural-language decoders and contextual patching checks that answer open questions about hidden states |
| **2D Circular Feature Manifold** | a ring-shaped arrangement of cyclic concepts whose full angle is lost if squashed into a 1D linear shadow |

- **Original Course Title:** Hidden-State Decoding and Feature Geometry
- **Pinned Primary Source:** `research/deep-surveys/hidden-state-decoding-and-feature-geometry.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab11_hidden_state_decoding_and_feature_geometry.py`
