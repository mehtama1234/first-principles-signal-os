# Why Central Planners Get Fooled by Padded Field Requests and Blind-State Puzzles

> **Core Limit:** Missing or Mixed Information · **Course:** `princeton-warren-powell-sda-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a central supply planner over-order when field warehouses send honest-looking requests?

Suppose a regional warehouse sees local demand and sends a restock request to central headquarters, which decides how much to ship. The field team pays a heavy penalty of **10** per missed unit if it runs dry, and only **2** per extra leftover unit. Headquarters pays an even **5** for shortages and **5** for leftovers. Because running short hurts the field team five times more than leftover stock, the field team systematically pads its requests upward.

Meanwhile, even a single controller—such as a public-health team managing a flu outbreak—never sees the exact hidden state of the world. Treating field requests as unbiased truth or assuming the controller's simplified equations match reality breaks allocation across the entire chain.

## Why classical belief-tree methods and unadjusted requests both break

The Princeton course notes and Chapter 20 show why classic hidden-state methods and naive central planning fail in real networks:
1. **Exact hidden-state probability trees explode:** Classical hidden-state solvers try to track an exact probability distribution over every hidden world state and solve backward equations over that entire belief space. Beyond tiny toy problems, that math cannot run.
2. **Real controllers face equation mismatch, not just unknown numbers:** In the **Flu Mitigation** problem, the environment's true infection dynamics differ structurally from the controller's simplified regression equations. Classical hidden-state solvers assume you already know the exact equations and only lack a few parameter values.
3. **Hidden bias and shipping delays amplify into wild swings:** In the multi-stage **Beer Game** supply chain (retailer, wholesaler, distributor, factory), physical order and shipment delays paired with local adjustment habits turn tiny retail bumps into massive upstream factory order swings. Treating padded field requests as ground truth compounds that waste.

## Why modeling each side's separate view, beliefs, and message bias fixes the information limit

The root bottleneck is **Missing or Mixed Information**: a controlling decision-maker cannot see the environment's true state or another team's private penalties directly, so every decision rides on incomplete, delayed, and slanted signals. Powell's multi-side framework fixes this by separating what each party actually owns, sees, and believes:

1. **Treat the environment itself as Agent 0:** Even in a single-controller task, separate the true physical world (Agent 0, holding exact hidden states and true dynamics) from the controller (Agent `q`, holding only partial readings and its own belief state). This exposes structural equation mismatch cleanly instead of hiding it.
2. **Give every decision-maker its own three-part snapshot:** Each side tracks its own physical stock, local readings, and current beliefs about hidden conditions and other sides' behavior.
3. **Model message lags and systematic bias explicitly:** Write down each request between sides along with its travel delay, reliability, and systematic upward or downward slant. In the two-side inventory game, once central command tracks a belief about the field team's upward padding and compares requests against actual post-event demand, it can filter out the slant and stop over-shipping.

Keeping the multi-side model separate from the solution algorithm lets teams run fast rules, buffered schedules, or rolling planners over realistic partial information instead of choking on impossible belief-space equations.

## Where this stops working — and how to disprove it

Separating each side's view and message bias gives you the right modeling language and simulator, yet it does not automatically compute game-theory equilibria in adversarial competitions. And if both sides truly share the exact same shortage and leftover penalties along with direct, unlagged sensor readings, strategic padding disappears and bias filtering is unnecessary.

**How to disprove this explanation:** Run the two-side inventory game where the field team faces shortage cost **10** and leftover cost **2** while central command faces **5** and **5**. Compare a central planner that trusts raw field requests against one that estimates and filters out field request padding. If raw unadjusted requests yield the same total cost, modeling inter-side bias was unnecessary.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Multiagent UMF ($S_t^q = (R_t^q, I_t^q, B_t^q)$) | Assigning Agent $q=0$ to the true environment and giving each decision-maker its own resources, readings, and belief state |
| POMDP Intractability | Why exact Bayesian belief updates over high-dimensional latent states paired with Bellman equations fail beyond tiny toys |
| Specification Error (Section 20.2) | Structural mismatch between the controller's simplified equations and the environment's true dynamics (illustrated on Flu Mitigation) |
| Strategic Information Flow & Bias ($\delta^{q q' i}$) | Systematic request inflation caused by asymmetric shortage/overage costs (Two-Agent Newsvendor: $c^u=10, c^o=2$ vs. $c^u=5, c^o=5$) |
| Bullwhip Effect (Beer Game) | Upstream amplification of small retail swings across multi-echelon supply chains with order and shipment lags |

- **Survey Source:** `princeton-warren-powell-sda-concepts-research/research/deep-surveys/10-multiagent-umf-and-partial-observability.md` (`sha256: 221dd0127e3f5141c6313f2e277937eacd488928af02b97af7c8df453038f16c`, `selected_sections_read`)
- **Primary Course Source:** `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-second-half.txt` (`sha256: ae49dcc0d08a79f77a19cc8e221b4b139e160125fd3d05a1598a2e6c83c4d902`, Pages 115–136)
- **Frontier Source:** `raw-material/frontier-sources/multiagent-umf-and-pomdp-critique.md` (`sha256: 9b62a1d34f4cabda09eed781588e4bac7f760cb61a6c6b91b4ba7eb8e4f10554`)
- **Evidence Boundary:** UMF provides the modeling contract for partial observability, specification error, and bias; it does not prove Nash equilibrium convergence across arbitrary multi-echelon networks.
