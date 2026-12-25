# Modern Optimization from SGD & AdamW to Matrix-Orthogonalized Muon

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does equalizing movement across every coupled direction in a weight table reach low error in half the work of tuning each knob alone?

Training a large model is like walking down a steep, narrow valley where one wall drops sharply while the floor slopes gently. Tuning each knob alone still lets strong directions drown out weak ones and causes bounce across the walls. Reshaping the whole update table puts every direction in balance, though this only pays off when the table is big enough that extra math stays cheap.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Muon replaces scalar coordinate rescaling (AdamW) on 2D weight layers with fast Newton-Schulz matrix orthogonalization plus explicit weight decay and per-parameter update-scale matching.

**Why that mechanism works:** Orthogonalizing the momentum matrix maps all nonzero pattern strength scores toward one, so updates move equally along rare, low-curvature feature directions instead of being dominated by a few high-variance singular vectors.

**Why this hits a hard limit (Hard Physical Boundary Law):** It overcomes ill-conditioned curvature boundaries in coupled matrix layers, cutting required training compute by roughly 2x compared to AdamW in scaling-law runs (arXiv:2502.16982).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Optimize an ill-conditioned matrix regression loss whose pattern strength scores span 1000x using SGD, AdamW, and Newton-Schulz-orthogonalized Muon at matched step budgets; if Muon fails to equalize progress across small and large singular modes relative to diagonal AdamW, the matrix-geometry explanation is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Condition Number / Ill-Conditioned Landscape** | a stretched valley where one direction is far steeper than another, causing bounce |
| **AdamW (Diagonal Preconditioning + Decoupled Weight Decay)** | tuning each knob's step size one by one while shrinking weights steadily |
| **Muon (Newton-Schulz Matrix Orthogonalization)** | reshaping a whole 2D update table so every coupled direction moves in balance |
| **Spectral / Operator-Norm Steepest Descent** | choosing the best step when the largest combined directional push of the table is capped |

- **Original Course Title:** Modern Optimization from SGD & AdamW to Matrix-Orthogonalized Muon
- **Pinned Primary Source:** `research/deep-surveys/modern-optimization-from-sgd-to-muon.md` (`sha256: pinned-in-course...`)
