# Activation Patching, Causal Mediation, and Causal Abstraction

> **Core Limit:** Feedback and Delay  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can you prove which inner part of a machine actually carries a decision rather than merely moving in step with it?

Take a pair of normal inputs that differ in one detail and lead to opposite answers. Run one input, swap in a single inner value from the other run, and check how much the final answer shifts back. Tracking where that swap restores the answer maps the true path of the decision through layers and positions. This answer changes when a swap tests the wrong spot or when a backup part cancels the shift downstream.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Replacing crude zero-ablation with counterfactual activation patching (interchange interventions) normalized by recovered fraction R, paired with formal causal abstraction alignment and three-criterion counterfactual design.

**Why that mechanism works:** Swapping an activation from a valid minimal-contrast run keeps every number inside the model's real operating range and isolates the exact causal mediator carrying the single differing variable from its source token to the final prediction.

**Why this hits a hard limit (Feedback and Delay):** In deep multi-layer networks, a signal can sit at one token for seven layers before moving to the output position and passing through nonlinear feedback; without targeted swaps at each layer and position, we cannot trace when and where causal influence actually propagates.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** A single-site swap reads zero whenever you patch the wrong token position (such as checking the final token for an early-token detector) or when downstream nonlinear interactions or backups absorb the edit.
- **Exact break test:** If swapping the proposed causal variable between base and source inputs that satisfy all three counterfactual criteria fails to match the high-level algorithm's predicted output shift (low Interchange Intervention Accuracy), the proposed causal alignment is disproven.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Activation Patching (Interchange Intervention)** | swapping one internal activation from a valid paired run to measure causal shift |
| **Recovered Fraction (R)** | the fraction of the full clean-to-counterfactual answer gap restored by a swap |
| **Attribution Patching** | a fast linear approximation to all swaps at once that must be checked by exact patching near sharp switches |
| **Causal Abstraction** | checking whether swapping a neural subspace matches swapping a variable in a clear step-by-step rule |
| **Distributed Alignment Search (DAS)** | finding a rotated internal direction whose swaps match the target rule while keeping model weights frozen |

- **Original Course Title:** Activation Patching, Causal Mediation, and Causal Abstraction
- **Pinned Primary Source:** `research/deep-surveys/activation-patching-and-causal-abstraction.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab03_activation_patching_and_causal_abstraction.py`
