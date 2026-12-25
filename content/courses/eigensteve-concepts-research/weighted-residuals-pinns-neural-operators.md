# Why a Near-Zero Interior Physics Score Can Still Hide a 58% Real Temperature Error

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `eigensteve-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a physics-trained neural network report an almost-zero equation error inside a domain while giving the wrong answer everywhere, and how do neural reusable mapping rules avoid retraining for each new input?

Every physics solver checks a guess by measuring its equation mismatch and forcing weighted averages of that mismatch to zero. A physics-trained network squares that mismatch at sample spots, which makes training stiff and lets the whole curve tilt away if the wall anchors carry too little weight. Learning a reusable map instead of one curve avoids retraining for every new heat pattern, because it blends learned basis shapes the way classical expansions do.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Silva & Coutinho (arXiv:2612.17513) derive soft-penalty physics models and neural reusable mapping rules (DeepONet, FNO, PINO) from one classical root—the method of weighted mismatch errors—showing soft-penalty physics models as discrete least squares with a neural trial space and neural reusable mapping rules as learned basis expansions.

**Why that mechanism works:** Tracing soft-penalty physics models failures to classical least squares explains why squaring a differential reusable mapping rules squares its condition number (64 to 4096 in Lab 09) and why a tiny interior mismatch errors (0.000589) can hide a 58.18% true error when boundary weights are weak, guiding engineers toward weak forms, hard boundary anchoring, or reusable mapping rules maps.

**Why this hits a hard limit (Hard Physical Boundary Law):** It exposes a hard boundary_constraint limit: interior differential equations ignore constant or linear boundary shifts, so minimizing an unweighted mismatch errors norm does not control the true physical solution norm without anchored boundaries.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Solve -u''(x) = pi^2 sin(pi*x) with u(0)=u(1)=0 via discrete least squares under weak vs. strong boundary weights (lab09); if strong-form least squares kept the same condition number as smooth-average smooth-average or weak boundary weights prevented large true squared-distance error despite tiny interior mismatch errors, this explanation would fail.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Method of Weighted Residuals (MWR)** | forcing weighted averages of an equation mismatch to zero across a domain |
| **Physics-Informed Neural Network (PINN)** | discrete least squares using a nonlinear neural network as the trial guess |
| **DeepONet / Fourier Neural Operator (FNO)** | learned reusable maps mirroring classical basis and frequency expansions |

- **Original Course Title:** Why a Near-Zero Interior Physics Score Can Still Hide a 58% Real Temperature Error
- **Pinned Primary Source:** `research/deep-surveys/weighted-residuals-pinns-neural-operators.md` (`sha256: pinned-in-course...`)
