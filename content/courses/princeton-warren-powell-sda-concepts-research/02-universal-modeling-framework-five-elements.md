# Deep Survey 02: Universal Modeling Framework — Five Elements

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? A battery reusable mapping rules, a delivery dispatcher, and a medical researcher use completely different math terms, so how can one small checklist describe all three?

Every ongoing decision problem boils down to five pieces: your current snapshot, your allowed move, the fresh news that arrives next, the step that updates the snapshot, and the final score. Different fields just rename these same five pieces. If a decision happens only once with no follow-up step, then you do not need the update piece.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Separating the problem model (five universal elements: state S_t, decision x_t, exogenous info W_{t+1}, transition S^M, and objective) from the solution policy X^pi(S_t | theta).

**Why that mechanism works:** Factoring state S_t into physical resources R_t, information I_t, and beliefs B_t while enforcing explicit feasibility bounds x_t in X_t(S_t) keeps physical limits, forecasts, and learning in one consistent boundary contract.

**Why this hits a hard limit (Hard Physical Boundary Law):** Prevents teams from violating hard boundary constraints or dropping belief and forecast metadata when switching between rules, planners, and learning algorithms.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Find a sequential decision problem under uncertainty that cannot be written using (S_t, x_t, W_{t+1}, S^M, objective) or show a production failure where explicit state and feasibility boundaries were satisfied yet impossible actions still occurred.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **State variable S_t = (R_t, I_t, B_t)** | the current snapshot split into physical resources, known facts, and uncertain beliefs |
| **Feasible region X_t(S_t)** | the hard boundary rules on what moves are allowed from the current snapshot |
| **Policy X^pi(S_t | theta)** | any rule or planner that turns the current snapshot into an allowed move |

- **Original Course Title:** Deep Survey 02: Universal Modeling Framework — Five Elements
- **Pinned Primary Source:** `research/deep-surveys/02-universal-modeling-framework-five-elements.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_universal_modeling_framework_five_elements.py`
