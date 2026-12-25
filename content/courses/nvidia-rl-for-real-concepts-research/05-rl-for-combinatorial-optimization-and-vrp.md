# Deep Survey 05: RL for Combinatorial Optimization and Vehicle Routing

> **Core Limit:** Waiting and Moving Data  
> **Course:** `nvidia-rl-for-real-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does handing a delivery planner a fast learned first draft beat both pure guessing and pure learned planning?

A classic planner starts from random routes and spends most of its time fixing obvious mistakes. A learned helper sketches a strong first draft in a fraction of a second, so the search starts close to the best answer. Charging a small fee for wasted truck space keeps routes compact and avoids an extra trip later. If the delivery map changes completely and the draft ignores local roads, the planner still needs extra search to undo a bad detour.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** EARLI replaces random initial populations in a Genetic Algorithm (GA) with routes constructed by a Policy-Gradient RL model (GNN/Attention) trained on real delivery distributions with an unused-capacity shaping penalty.

**Why that mechanism works:** Starting evolutionary search from distribution-aware RL tours skips hundreds of early generations spent repairing random crossings, while penalizing unused truck capacity gives dense step-level feedback before a sparse extra-vehicle depot penalty arrives.

**Why this hits a hard limit (Waiting and Moving Data):** It directly reduces the waiting_or_movement limit: trucks avoid wasted miles and extra depot returns, and the solver avoids burning wall-clock search time rediscovering basic geographic clusters from scratch on every 500-customer instance.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** When a new city map has routes completely unlike past delivery days, the learned first draft can place stops in the wrong order, forcing the search to spend extra time fixing the detour.
- **Exact break test:** If randomly initialized GA and RL-initialized GA (EARLI) reach the same total route cost in the same wall-clock time on held-out 500-customer delivery instances, or if removing the unused-capacity penalty does not worsen the vehicle-count versus distance tradeoff, the causal explanation is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Capacitated Vehicle Routing Problem (CVRP)** | planning delivery stops for trucks with fixed load limits to minimize vehicles first and distance second |
| **EARLI (Evolutionary Algorithm with RL Initialization)** | using a learned first draft to seed a classic route-swapping search |
| **Policy Gradient (REINFORCE / PPO / GRPO)** | adjusting the next-stop choice probabilities directly from route outcomes instead of estimating exact values for every possible tour |
| **Unused-Capacity Reward Shaping** | charging a small immediate fee for empty truck space so the planner does not trigger an extra truck hundreds of steps later |

- **Original Course Title:** Deep Survey 05: RL for Combinatorial Optimization and Vehicle Routing (VRP)
- **Pinned Primary Source:** `research/deep-surveys/05-rl-for-combinatorial-optimization-and-vrp.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab05_rl_for_combinatorial_optimization_and_vrp.py`
