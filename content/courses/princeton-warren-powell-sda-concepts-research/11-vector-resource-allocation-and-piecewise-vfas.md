# Deep Survey 11: Vector Resource Allocation, Piecewise-Linear VFAs & Benders Cuts

> **Core Limit:** Waiting and Moving Data  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? A blood bank manages eight blood types across forty-two days of shelf life and many hospitals. How can a planner decide which bags to ship or hold without enumerating astronomical inventory combinations?

Each extra bag on the shelf helps less than the one before it, so its value follows a gently flattening curve. Instead of scoring every possible combination of stock, the planner learns one simple slope per step for each blood type and age. Those slopes plug straight into a fast solver to weigh holding a bag against shipping it today. However, if two blood types interact strongly in ways separate curves miss, cutting planes are needed.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Powell replaces lookup-table value functions over high-dimensional resource vectors R_t with separable piecewise-linear concave VFAs (SPWL) maintained via CAVE/Leveling, or regularized Benders cuts (SDDP), embedded directly inside linear programs.

**Why that mechanism works:** Diminishing marginal returns in physical resource pools make the post-decision value function concave in each attribute count, so learning ordered marginal slopes (or linear cutting planes) lets a standard LP solver evaluate all feasible allocations in polynomial time without enumerating states.

**Why this hits a hard limit (Waiting and Moving Data):** Quantifies the exact future opportunity cost of holding vs. moving each marginal unit of expiring blood or fleet capacity across large networks.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a separable piecewise-linear concave VFA fails to outperform a myopic (zero-future-value) LP on a multi-period perishable blood or fleet allocation benchmark, the value of concave marginal slopes is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Separable Piecewise-Linear VFA (SPWL)** | Approximating future value as a sum of diminishing-slope curves, one per stock bucket |
| **CAVE / Leveling** | Rules that keep updated marginal slopes decreasing so the value curve stays concave |
| **Regularized SDDP (Benders Cuts)** | Building linear ceiling planes for future value while penalizing wild jumps from prior stock |

- **Original Course Title:** Deep Survey 11: Vector Resource Allocation, Piecewise-Linear VFAs & Benders Cuts
- **Pinned Primary Source:** `research/deep-surveys/11-vector-resource-allocation-and-piecewise-vfas.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab11_vector_resource_allocation_and_piecewise_vfas.py`
