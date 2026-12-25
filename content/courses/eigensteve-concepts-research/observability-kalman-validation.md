# Why an Overconfident Tracker Stops Listening to Fresh GPS Readings

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `eigensteve-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why do overconfident state trackers ignore fresh evidence and why do leaky validation scores collapse in real deployment?

We rarely see every hidden gear inside a machine, so a tracker blends its model guess with noisy sensor readings. If you tell the tracker its model is flawless, its trust in the model grows until it ignores fresh readings and drifts far from reality. The same trap hits data science when a model memorizes training quirks or leaks test clues into its check score. Keeping honest uncertainty and strict held-out checks prevents false confidence.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Paired ability to tell what is happening inside from outside readings verification and disciplined non-zero process-noise tuning (Q > 0) in sensor-blending filtering with strict held-out cross-validation and ensemble uncertainty quantification (BOP-step-by-step pattern tracking) in data science.

**Why that mechanism works:** Injecting realistic process noise keeps the filter's covariance floor open so fresh measurements continue correcting unmodeled drift, while strict held-out splits and bagging expose memorized noise before deployment.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It closes an incentive-or-proxy gap: both a zero-Q filter's tiny covariance and a leaked training score act as flattering internal proxies that look tiny even as real-world error diverges.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Run a position-only sensor-blending filter on a target with unmodeled acceleration drift using Q=0 versus tuned Q>0; if Q=0 maintains consistent covariance (self-check score near 2.0) and matches tuned-Q tracking error without diverging, process-noise discipline is unnecessary.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Observability & Kalman Filter** | reconstructing hidden states by blending model guesses with noisy sensor readings |
| **Process Noise Tuning (Q) & NEES** | keeping honest model uncertainty so a tracker never becomes overconfident and ignores new data |
| **Cross-Validation & Bagging (BOP-DMD)** | strict held-out checks and resampling bands that catch overfitting before deployment |

- **Original Course Title:** Why an Overconfident Tracker Stops Listening to Fresh GPS Readings
- **Pinned Primary Source:** `research/deep-surveys/observability-kalman-validation.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab08_observability_kalman_validation.py`
