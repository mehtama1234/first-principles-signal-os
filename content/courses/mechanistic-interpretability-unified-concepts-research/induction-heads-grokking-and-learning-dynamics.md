# Induction Heads, Grokking, and Learning Dynamics

> **Core Limit:** Feedback and Delay  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can test scores stay flat for a long time after practice answers are memorized, and then jump all at once?

At first, the learner chooses to cram every practice answer by memory, which fails on new questions. Underneath, a simple rule is quietly taking shape, even though it stays hidden behind the louder memorized answers. A steady pull to shrink heavy memory habits slowly clears them away, so the rule takes over after a long delay.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Tracked internal progress measures—repeating-wave frequency restricted/excluded loss, weight-norm concentration, two-layer induction-head attention scores, and Singular Learning Theory Local Learning Coefficients (LLC)—across training checkpoints instead of watching only external validation accuracy.

**Why that mechanism works:** Measuring internal circuit strength directly separates fast high-norm memorization from slow low-norm rule formation, exposing continuous structural growth while external test scores remain flat.

**Why this hits a hard limit (Feedback and Delay):** Training dynamics hit a feedback or delay limit: external validation accuracy lags behind internal circuit formation because oversized memorizing weights mask the emerging generalizing subnetwork until weight decay or loss-landscape volume tips the balance.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If nothing rewards simpler habits over heavy memorization, the learner can stay stuck on crammed answers and never make the jump.
- **Exact break test:** Track restricted repeating-wave loss (keeping only key frequencies) and weight norms during modular-addition training: if restricted loss drops smoothly long before test accuracy jumps and removing weight decay prevents the jump, then the delay came from cleanup rather than a sudden epiphany.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Grokking** | a long delay after cramming training answers where test scores suddenly jump once a compact rule takes over |
| **Fourier Multiplication Algorithm** | the trigonometric wave rule that adds angles on circles to compute modular sums with small weights |
| **Induction Head** | a two-step copying rule that looks for an earlier matching cue and repeats what followed it |
| **Local Learning Coefficient (RLCT / LLC)** | a geometric complexity score from Singular Learning Theory measuring how compact and favored a hidden rule basin is |

- **Original Course Title:** Induction Heads, Grokking, and Learning Dynamics
- **Pinned Primary Source:** `research/deep-surveys/induction-heads-grokking-and-learning-dynamics.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab09_induction_heads_grokking_and_learning_dynamics.py`
