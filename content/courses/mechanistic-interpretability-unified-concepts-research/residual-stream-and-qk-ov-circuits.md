# The mismatch errors Stream, QK/OV Attention Circuits, Logit Lens, and Direct Logit Attribution

> **Core Limit:** Missing or Mixed Information  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? When dozens of workers keep adding notes onto one shared page, how can you tell which worker wrote the final answer?

Each layer reads the same shared notebook and adds its own note, so the final page is the sum of every note. A reader splits its job in two: one part decides where to look, and a second part decides what to copy into the notebook. Because the final score is a sum, we can measure each note's direct push toward the answer. This answer changes when an early worker only helps by steering where a later worker will look, leaving no direct push of its own.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Modeling a transformer as an additive mismatch errors stream read and written by factored QK (where-to-look) and OV (what-to-copy) attention circuits, then reading intermediate layers with Logit Lens and per-head writes with frozen-scale Direct Logit Attribution.

**Why that mechanism works:** Holding the final rescaling factor fixed turns the final logit difference into an exact sum of per-head writes, isolating which late heads write directly toward the answer and which earlier tokens they attend to.

**Why this hits a hard limit (Missing or Mixed Information):** Without decomposing the shared mismatch errors sum and separating where-to-look from what-to-copy, the 768-number state across 144 heads remains an unreadable information tangle.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** Direct note accounting fails to credit upstream components whose role is indirect: if an early block changes what a later block looks at without writing directly toward the final answer, its direct contribution reads near zero.
- **Exact break test:** If holding the final normalization scale fixed fails to make the sum of all block attributions plus the starting embedding equal the model's exact final logit difference, or if an early head with zero direct attribution still flips the answer when intervened on, direct attribution alone is proven incomplete.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Residual Stream** | the shared 768-number notebook at each token position that every layer reads and adds to |
| **QK Circuit (W_QK)** | the where-to-look part of an attention head that scores earlier words |
| **OV Circuit (W_OV)** | the what-to-copy part of an attention head that moves content into the notebook |
| **Logit Lens** | reading the shared notebook early after each layer to spot where the answer first appears |
| **Direct Logit Attribution (DLA)** | splitting the final score sum into each head's direct write with final rescaling held fixed |

- **Original Course Title:** The Residual Stream, QK/OV Attention Circuits, Logit Lens, and Direct Logit Attribution
- **Pinned Primary Source:** `research/deep-surveys/residual-stream-and-qk-ov-circuits.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_residual_stream_and_qk_ov_circuits.py`
