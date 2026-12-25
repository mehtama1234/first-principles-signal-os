# Why Smooth Weighted Averages Cancel Noise Before Finding Physical Laws

> **Core Limit:** Missing or Mixed Information  
> **Course:** `eigensteve-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can you uncover a short, true equation from noisy motion data when taking raw slopes blows up the static?

Most physical rules use only two or three active terms out of dozens of guesses, so pruning weak terms leaves a clean sparse law. The catch is that measuring a slope by subtracting shaky neighboring points magnifies tiny noise into wild spikes. Shifting those slopes onto a smooth test window lets you average away random static while keeping the exact true weights. This fails if the real active term is missing from your list of candidate terms.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Combined sequentially thresholded sparse regression (sparse rule finding) with smooth-average integration by parts against smooth, compactly supported bump test functions so derivatives act on exact analytic test functions rather than noisy data.

**Why that mechanism works:** Pointwise finite differences amplify high-frequency noise by O(1/dt) and O(1/dx^2), corrupting regression targets and library columns, whereas integrating noisy fields against smooth vanishing-boundary test functions averages out zero-mean noise before sparse pruning.

**Why this hits a hard limit (Missing or Mixed Information):** It removes a crippling information bottleneck in data-driven discovery: noisy sensors destroy raw derivative estimates long before sparse regression can distinguish real physics terms from spurious correlations.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Add 10% Gaussian noise to 1D Burgers wave snapshots and run both pointwise neighbor-subtraction sparse rule finding and Weak sparse rule finding on the same candidate library; if Weak sparse rule finding fails to recover exact equation support or fails to cut coefficient error by >5x relative to neighbor-subtraction sparse rule finding, the derivative-shifting explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **SINDy (Sparse Identification of Nonlinear Dynamics)** | pruning a candidate library down to the few active terms driving motion |
| **Weak SINDy** | shifting derivatives onto smooth vanishing-boundary test windows via integration by parts |
| **STLSQ (Sequentially Thresholded Least Squares)** | iteratively zeroing small weights and refitting the remaining active terms |

- **Original Course Title:** Why Smooth Weighted Averages Cancel Noise Before Finding Physical Laws
- **Pinned Primary Source:** `research/deep-surveys/sindy-governing-equations.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_sindy_governing_equations.py`
