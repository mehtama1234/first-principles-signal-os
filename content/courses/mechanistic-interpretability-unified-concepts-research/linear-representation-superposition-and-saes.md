# Linear Representation, Superposition, and Sparse Autoencoders

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a small bundle of shared wires hold thousands of separate ideas without mixing them into noise?

A small bundle of wires stores extra ideas by pointing each idea along its own slanted directions instead of giving each idea a private wire. Because most ideas are rare on any single sentence, slight overlap between slanted directions stays quiet after a simple cutoff filter. This packing breaks down whenever two overlapping ideas fire at the same time and their signals collide.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Trained an overcomplete sparse dictionary (Sparse Autoencoder) with a plain-distance sparsity penalty and unit-norm decoder columns to unpack dense activations into many rarely firing linear directions, instead of reading individual MLP neurons directly.

**Why that mechanism works:** Individual neurons participate in multiple overlapping concept directions at once, so reading raw neuron values mixes unrelated triggers. Expanding activations into a wider sparse code isolates directions that fire only when a single coherent concept is present.

**Why this hits a hard limit (Hard Physical Boundary Law):** A transformer layer faces a strict channel-width boundary constraint (for example, 768 numbers per position in GPT-2 Small for hundreds of thousands of concepts). Unpacking overlapping directions reveals the stored concepts that were compressed inside that fixed width.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If overlapping ideas fire together frequently instead of staying rare, their signals collide and the cutoff filter can no longer separate them.
- **Exact break test:** If an SAE dictionary fails to reduce activation reconstruction error without losing causal behavior—or if concepts such as days of the week lie on a curved loop where no sparse linear sum reproduces causal interventions—then linear sparse unpacking is insufficient for that concept.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Linear Representation Hypothesis** | storing concepts as fixed slanted directions summed across shared wires |
| **Polysemanticity** | one wire responding to several unrelated ideas because directions overlap |
| **Superposition** | packing more rare ideas than available wires using nearly perpendicular directions and a cutoff filter |
| **Sparse Autoencoder (SAE)** | an extra wide translator trained to rebuild activations using only a few active directions per input |
| **Dark Matter & Feature Absorption** | leftover signal the translator misses or a narrow label swallowing a broader one |

- **Original Course Title:** Linear Representation, Superposition, and Sparse Autoencoders
- **Pinned Primary Source:** `research/deep-surveys/linear-representation-superposition-and-saes.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab05_linear_representation_superposition_and_saes.py`
