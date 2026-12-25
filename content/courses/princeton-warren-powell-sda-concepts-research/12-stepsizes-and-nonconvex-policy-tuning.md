# Deep Survey 12: Stepsize Policies & Nonconvex random-jitter Policy Tuning

> **Core Limit:** Feedback and Delay  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## A pricing system updates its estimate every day using a shrinking step size 1/n. After a year, customer demand jumps, yet the estimate barely budges—why did it stall, and how can a smart step size adapt?

A fixed shrinking step treats every new clue as weaker than all past clues combined. After many days, the step becomes so tiny that the system will stall right through a real shift in demand. An adaptive rule watches whether errors keep pointing the same way or flip back and forth. It keeps the step large during a steady shift and shrinks it only when errors flip around noisy equilibrium. However, if random noise looks like a brief streak, the adaptive step can temporarily overreact.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Powell treats the stepsize alpha_n as a sequential decision policy—contrasting deterministic harmonic rules a/(a+n) with state-dependent adaptive rules (Kesten's sign-flip rule and the Bias-Adjusted sensor-blending Filter BAKF)—while Ghadimi analyzes O(1/epsilon^4) stationary-point complexity and 2-RSG selection for nonconvex policy tuning.

**Why that mechanism works:** Harmonic stepsizes decay monotonically with iteration count n regardless of error structure, whereas Kesten and BAKF measure gradient sign persistence or bias-to-variance ratio so alpha_n stays near 1 during transient shifts and decays toward 1/n only under stationary noise.

**Why this hits a hard limit (Feedback and Delay):** Resolves the tension between delayed adaptation to new regime feedback and excessive noise amplification during stationary averaging.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a deterministic harmonic stepsize a/(a+n) tracks a mid-run regime shift with lower mean-squared error than Kesten or BAKF adaptive stepsizes without manual resets, the adaptive tracking advantage is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Harmonic Stepsize a/(a+n)** | A fixed schedule that shrinks strictly with time n, guaranteeing settling to the right answer on stationary targets but stalling on shifts |
| **Kesten / BAKF Adaptive Stepsize** | State-dependent stepsize rules that stay large during consistent drift and shrink only when updates flip back and forth |
| **Randomized Stochastic Gradient (RSG / 2-RSG)** | Ghadimi's nonconvex tuning method that stops at a random step and picks the flattest candidate across runs |

- **Original Course Title:** Deep Survey 12: Stepsize Policies & Nonconvex Stochastic Policy Tuning
- **Pinned Primary Source:** `research/deep-surveys/12-stepsizes-and-nonconvex-policy-tuning.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab12_stepsizes_and_nonconvex_policy_tuning.py`
