# Why Giving a Classic Route Planner a Learned First Draft Cuts Search Time Tenfold

> **Core Limit:** Waiting and Moving Data · **Course:** `nvidia-rl-for-real-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does handing a delivery planner a fast learned first draft beat both random search and pure learned route building?

U.S. freight transportation costs over \$1,000 billion a year, so even a 1% drop in delivery distance is worth more than \$10 billion. Every morning, logistics teams must assign hundreds of customer stops to trucks with fixed cargo limits, minimizing the number of trucks first and total driving distance second.

Classic route-swapping search engines find strong final routes, yet they suffer from amnesia: they start from random stop orders every single morning, even when a city's delivery map looks much like yesterday's. Meanwhile, a pure learned route builder produces a full tour in under a second, yet a single misplaced stop across a 500-customer day can trigger an extra cross-city detour or an extra truck. Combining both fixes the flaw in each.

## Why standalone learned route builders and cold-start search both break

Lecture 09 and the 2024–2026 frontier studies show why neither side wins alone on large real-world delivery maps:
1. **Cold-start search wastes early clock time:** Classical evolutionary search engines start from random routes on every fresh instance and burn early search rounds untangling obvious geographic crossings. General-purpose classical solvers can still leave gaps above 5% on standard delivery-map tests under a 1-minute budget.
2. **Value-table shortcuts collapse on route planning:** Trying to learn the exact best value of every partial route is as hard as solving the entire route-planning problem itself. Tiny value-estimate errors between two close stops flip the chosen stop suddenly, and errors compound across 500 sequential picks.
3. **Delayed truck penalties hide early packing mistakes:** In sequential route building, the big penalty for sending out an extra truck arrives only when a truck fills up and heads back to the warehouse—hundreds of stops after loose early packing wasted cargo room.
4. **Synthetic maps and single-rule models break in real cities:** Models trained on 50-to-100-stop uniform random dots degrade on real urban clusters with asymmetric street distances and shifting rules like time windows or open routes.

## Why learned first drafts plus unused-space penalties fix the movement limit

The root limit is **Waiting and Moving Data**: trucks waste miles and depot trips when packing is loose, while search engines burn dispatch time rediscovering basic neighborhood clusters from scratch. Four verified design changes fix this:

1. **Seed classical search with a learned first draft:** Train a sequential move-picking network directly on real delivery data (such as routes derived from Rio de Janeiro) to sketch a diverse set of valid starting tours in parallel. Hand those drafts to a classical route-swapping search engine to polish local stop orders and repair any single-stop detour. On **256 real-world 500-customer instances in Brazil**, this hybrid reaches the **same route cost up to 10 times faster** than randomly started evolutionary search, improves multiple search engines, and generalizes to new map distributions even from few training instances.
2. **Charge an immediate fee for unused truck space:** Instead of waiting for a delayed extra-truck penalty hundreds of steps later, penalize empty cargo room whenever a truck closes its loop back to the warehouse. This gives immediate step-level feedback that improves both truck count and total distance.
3. **Verify on a repeatable zero-chip lab:** On a 36-customer, 6-cluster city test (truck capacity 20, extra-truck penalty 25.0), unshaped standalone learned route building scored **421.69**, unused-space shaping improved it to **419.76**, random-start evolutionary search beat both at **415.05** (taking **174.5** search rounds to reach target quality), and seeding that same search with learned drafts reached **390.80** in just **11.2** rounds—a **15.51 times** speedup.
4. **Apply the same hybrid pattern inside exact planners and multi-rule fleets:** Inside exact integer planners, a small learned rule that prunes outdated constraints beat expert hand-written rules on 4 of 5 test suites and generalized to problems about 50% larger than training size. For shifting business rules, split-expert route networks generalized zero-shot across **10 unseen delivery-rule variants**.

## Where this stops working — and how to disprove it

When asked whether a standalone learned router beats a leading classical solver, Lecture 09 answers bluntly: **"No. But sometimes it does."** Standalone learned rules mainly win on smaller maps, ultra-short time budgets, or unusual custom constraints. Even in the hybrid setup, if a new deployment city has road layouts and demand patterns completely unlike past training days, the learned first draft can misplace stops and force the search engine to spend extra time undoing bad detours.

**How to disprove this explanation:** Run randomly started evolutionary search and learned-draft evolutionary search head-to-head on held-out 500-customer city delivery instances under identical wall-clock budgets. If random starts reach equal route cost in the same time, or if removing the unused-space penalty does not worsen the truck-count versus distance tradeoff, this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Capacitated Vehicle Routing Problem (CVRP) | Assigning delivery stops to trucks with fixed cargo capacity to minimize truck count first and distance second |
| EARLI (Evolutionary Algorithm with RL Initialization) | Using a learned policy to generate a strong starting population of tours for a Genetic Algorithm (such as NVIDIA `cuOpt`) |
| Unused-Capacity Reward Shaping | Charging an immediate penalty for empty cargo room when a route closes, replacing delayed extra-truck feedback |
| Policy Gradient (REINFORCE / PPO / GRPO) | Adjusting next-stop choice probabilities directly instead of estimating fragile exact values for every partial tour |
| MVMoE (Multi-Task Mixture-of-Experts VRP Solver) | Routing network with gated expert blocks that generalizes across 10 unseen delivery constraint variants |
| Learned ILP Cut Removal | Using a lightweight learned model inside exact branch-and-cut solvers to prune low-impact constraints |

- **Survey Source:** `nvidia-rl-for-real-concepts-research/research/deep-surveys/05-rl-for-combinatorial-optimization-and-vrp.md` (`sha256: 6f67261d5b5617d32062844b0c734c5bc988e5ebc379449ef93a9bdac64da053`, `complete_source_read`)
- **Primary Lecture 09:** `raw-material/auto-ingested/09.txt` (`sha256: 832ea109a8dafb39e199eaada22d8559414dddd30398806442aa3aed9cdfb9db`, 17 pages)
- **Primary Frontier Note:** `raw-material/frontier-sources/mvmoe-combinatorial-vrp-and-ilp-rl.md` (`sha256: 93c034fe0a93e08c5356c5e427d50df79719dabfe3acf379ba8de25bbdff60ce`)
- **Verification Lab:** `labs/lab05_rl_for_combinatorial_optimization_and_vrp.py` (`15.51x` speedup, `390.80` vs. `415.05` final cost)
- **Evidence Boundary:** Industrial speedup (`10x` on 256 x 500-customer Brazil instances) and `$1,000B` freight figures come from Lecture 09; no proprietary `cuOpt` binary was executed locally.
