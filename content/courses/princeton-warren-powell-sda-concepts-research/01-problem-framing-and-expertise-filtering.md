# Why Picking Your Favorite Math Tool First Breaks Real-World Decisions

> **Core Limit:** Missing or Mixed Information · **Course:** `princeton-warren-powell-sda-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does choosing a favorite math solver before listening to the manager produce bad plans?

Suppose a warehouse manager has to book delivery trucks every morning before knowing exact afternoon orders. An analyst who loves static linear tables immediately writes a single fixed-day plan using average demand. Another analyst who loves trial-and-error learning builds a massive simulator for a power microgrid where a simple threshold rule already works.

Both teams fall into the same trap: they pick their favorite math tool first and bend the real operation to fit it. When you start with a tool instead of the real workflow, you silently drop decision delays, hard capacity limits, and the exact moment new facts arrive.

## Why tool-first framing breaks live operations

Across energy grids, drug discovery, materials testing, e-commerce, battery trading, and fleet dispatch, the Princeton course notes show that tool-first habits distort problems before any calculation even starts:
1. **Static plans ignore late-arriving facts:** Forcing a fixed one-shot plan onto a dynamic dispatch problem assumes tomorrow's orders and prices are already known today. When unexpected orders or weather arrive later, the plan violates real-time capacity limits or leaves value on the table.
2. **Sample-hungry learners waste effort where simple rules win:** Forcing a data-hungry trial-and-error learner onto a constrained power grid ignores hard physical limits that a rolling planner or threshold rule handles cleanly.
3. **Solver jargon blocks domain experts:** When analysts ask questions shaped by a solver template instead of plain operational English, warehouse managers and grid staff never mention key timing lags, partial deliveries, or hidden risk tradeoffs.

## Why plain-English framing before picking a solver fixes the information limit

The root bottleneck is **Missing or Mixed Information**: choosing a solver too early discards critical facts about what is known, what is controlled, and what arrives unpredictably. Powell's fix is a five-step plain-English conversation with the domain manager *before* any solver is chosen:

1. **Plain-English story:** Write a short description of the real operation with zero solver jargon.
2. **Score and tradeoffs:** Name exactly what you want to raise or cut over time, and how you weigh cost against risk or missed service.
3. **Controllable choices:** List what you actually control at each step—whether a single number or a whole schedule, and whether it takes effect right away or after a lag.
4. **Late-arriving surprises:** List every outside fact you learn for the first time *after* locking in a choice, such as customer orders, spot prices, weather, or equipment failures.
5. **Minimum snapshot and update rule:** List only the facts needed right now to make the choice and compute how today's choice and surprise produce tomorrow's starting point.

Once those five plain-English pieces are written down cleanly, the real structure of the operation tells you which decision rule or planner actually fits.

## Where this stops working — and how to disprove it

If a decision happens only once and every number is fixed and known before you act, then skipping sequential framing and jumping straight to a static one-shot solver causes no structural harm. Plain-English framing also prevents missing pieces, yet it does not by itself compute the best tuning numbers once a solver is chosen.

**How to disprove this explanation:** Take a daily dispatch operation where customer orders arrive after trucks are booked. Compare a static one-shot plan built directly in a pre-selected solver against a sequentially framed decision rule that accounts for late-arriving orders. If the static plan matches both service level and hard capacity feasibility without re-framing, picking the tool first caused no harm.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Expertise Filtering | Picking a favorite math tool first (such as static LP, MDP, or model-free RL) and bending the real problem to fit it |
| Sequential Decision Analytics | Framing ongoing decisions around metrics, controllable choices, late-arriving facts, and state updates before choosing a policy |
| Exogenous Information ($W_{t+1}$) | Outside facts—such as demand, prices, or weather—learned for the first time after a decision is locked in |
| Transition Function ($S^M$) | The exact rule turning today's snapshot, decision, and outside surprise into tomorrow's snapshot |

- **Survey Source:** `princeton-warren-powell-sda-concepts-research/research/deep-surveys/01-problem-framing-and-expertise-filtering.md` (`sha256: c50b5b012b6e3d382c431ad22bc403c362c5f51f91a1d5d03ce836db21a38831`, `complete_source_read`)
- **Primary Course Notes:** `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (Pages 1–4), `orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 55–57, 71–73), `orf-544-week-1-introduction-and-overview.txt` (Pages 4–23)
- **Frontier Note:** `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`
- **Evidence Boundary:** Conceptual modeling framework; plain-English framing prevents structural omissions but does not by itself compute optimal policy parameters.
