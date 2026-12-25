# Why Separating Natural Drift From Motor Push Fixes Forecasts on New Commands

> **Core Limit:** Missing or Mixed Information  
> **Course:** `eigensteve-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can you predict a curving or actively steered system with simple linear steps without confusing outside pushes for natural motion?

Fitting a simple straight-line step rule to snapshots reveals how patterns grow, shrink, and swing over time. If someone is actively pushing the system, ignoring those pushes tricks the fit into blaming the system itself for the steering. Even a curved nonlinear rule can become completely straight if you lift your measurements by adding the right extra combinations, like squares or time delays. This breaks down when you pick lifted features that fail to stay closed over future steps.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Extended standard Dynamic Mode Decomposition (step-by-step pattern tracking) in two directions: jointly regressing state and control inputs (step-by-step pattern tracking) to separate natural drift from forcing, and lifting raw states into nonlinear observable functions (EDMD / lifted straight-line) so curved dynamics evolve linearly.

**Why that mechanism works:** Separating the control matrix B from the natural reusable mapping rules A prevents forcing signals from biasing stability estimates, while lifting into a lifted straight-line-invariant observable subspace converts polynomial or nonlinear state updates into exact matrix multiplication.

**Why this hits a hard limit (Missing or Mixed Information):** It resolves a core information bottleneck in modeling and control: raw state coordinates mix forcing with natural motion and hide global linear structure behind nonlinear curves.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Fit naive step-by-step pattern tracking versus step-by-step pattern tracking on a forced linear system and test on a new control sequence, and fit linear step-by-step pattern tracking versus quadratic-lifted EDMD on a system with a known finite lifted straight-line subspace; if step-by-step pattern tracking fails to separate A and B or EDMD fails to cut nonlinear forecast error by orders of magnitude, the lifting and disambiguation mechanisms fail.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Dynamic Mode Decomposition with Control (DMDc)** | separating natural step dynamics from active external pushes |
| **Koopman Operator / Extended DMD (EDMD)** | lifting raw states into extra observables so curved motion follows a straight-line matrix rule |
| **HAVOK (Hankel Alternative View of Koopman)** | using time-delay stacks to isolate a linear backbone plus intermittent chaotic forcing |

- **Original Course Title:** Why Separating Natural Drift From Motor Push Fixes Forecasts on New Commands
- **Pinned Primary Source:** `research/deep-surveys/dmd-koopman-linear-lifting.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab05_dmd_koopman_linear_lifting.py`
