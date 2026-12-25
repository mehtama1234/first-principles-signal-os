# Why Pushing a Feedback Controller Harder Forces Extra Shaking Elsewhere

> **Core Limit:** Feedback and Delay  
> **Course:** `eigensteve-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can no feedback controller crush disturbances at every speed at once, and how do safety filters keep hard limits intact?

A feedback loop constantly compares where a machine is to where it should be, then pushes back against errors. Crushing slow disturbances requires strong reactions, which automatically lets fast sensor noise sneak through. Even worse, squashing wobbles in one band of speeds forces sensitivity to bulge upward at higher speeds, like pressing down on a waterbed. Unstable systems make that bulge strictly bigger, so safety filters must guard hard walls directly.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Framed feedback design around exact conservation laws (S + T = 1 and tradeoff's sensitivity integral) paired with optimal LQR cost balancing and Control Barrier Function (hard safety-brake) safety filters at hard physical boundaries.

**Why that mechanism works:** Respecting S + T = 1 and tradeoff's integral prevents engineers from chasing impossible zero-sensitivity loops that explode at high frequency, while hard safety-brake intercepts unsafe commands with minimal override right before a boundary violation.

**Why this hits a hard limit (Feedback and Delay):** It exposes an inescapable feedback-or-delay limit: every causal linear feedback loop trades low-frequency disturbance rejection against high-frequency noise and sensitivity peaks, and tipping instability strictly raises the integral floor.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Integrate ln|S(jw)| over frequency for a stable relative-degree-2 loop and an unstable-pole loop (p=1), and test a reckless nominal controller against a hard safety-brake wall filter; if S+T deviates from 1, the unstable integral falls below pi*p, or hard safety-brake crosses the feasible safety wall, the laws fail.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Sensitivity & Complementary Sensitivity (S + T = 1)** | exact conservation balancing disturbance rejection against sensor noise blocking |
| **Bode Sensitivity Integral (Waterbed Effect)** | law forcing error suppression in one band to bulge up elsewhere, worsened by unstable poles |
| **Control Barrier Function (CBF-QP)** | minimal-override safety filter keeping trajectories inside hard walls |

- **Original Course Title:** Why Pushing a Feedback Controller Harder Forces Extra Shaking Elsewhere
- **Pinned Primary Source:** `research/deep-surveys/feedback-control-waterbed-limits.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_feedback_control_waterbed_limits.py`
