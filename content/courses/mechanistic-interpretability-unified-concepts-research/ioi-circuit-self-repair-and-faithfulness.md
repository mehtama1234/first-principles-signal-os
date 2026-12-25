# Why Removing an Active Internal Unit Can Leave the Final Answer Unchanged

> **Core Limit:** Hard Physical Boundary Law · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can a Part That Pushes Strongly Toward the Right Answer Look Silent When You Remove It?

In a 12-layer language model solving a name-tracking sentence, one specific reader unit (unit `9.6`) writes `+1.18` raw score points directly toward the right name—the third largest direct push in the entire model. Between a clean sentence and its swapped twin, its direct write swings by roughly `2.4` points.

Yet when you swap unit `9.6` alone at the final word, the model's final answer barely budges: the recovered share is `-0.03`. That does not mean unit `9.6` is idle. It means other internal parts either step in as backups or push back downstream to cancel the edit.

## Why Single-Part Knockouts Hide Active Workers and Backup Paths

The usual shortcut is to knock out one internal unit at a time and label any unit with near-zero output change as dead weight. That shortcut breaks in two distinct ways inside large networks:

1. **Parallel backup:** Several units perform the same job in parallel. If you knock out one primary unit alone, reserve units—such as backup name-copying units `9.7`, `10.6`, `10.10`, and `11.2`, each moving the score by less than `0.08` alone—activate and carry the task. Only knocking out both primary and backup units together makes the answer fail.
2. **Downstream self-repair:** Later layers read the edited numbers and adjust their own outputs in the opposite direction, offsetting the change so the net output shift is much smaller than the unit's direct write.

Because either mechanism makes a strong worker look silent on a single-unit knockout, single-site testing alone cannot separate unused parts from backed-up or self-repaired parts.

## Why Freezing Selected Routes, Testing Failure Boundaries, and Checking Three Circuit Rules Fix the Gap

Over-parameterized networks impose a strict **Hard Physical Boundary Law** on single-part edits: parallel redundancy and downstream cancellation prevent any one-unit knockout from telling the full causal story.

In the 12-layer name-tracking model, the full circuit spans `26` units across `7` functional groups: early units flag the repeated name, middle units carry that inhibition signal to the final word, name-copying units write the unrepeated name, negative units (`10.7` at `-0.49` and `11.10` at `-0.23`) dampen overconfidence, and backup units stand in reserve. To pin down this wiring honestly, researchers combine three tools:
- **Route-isolated swaps:** Edit one unit while holding chosen downstream units frozen so you measure one pathway at a time and separate parallel backup from downstream cancellation.
- **Predicted failure tests:** If the circuit really depends on suppressing the repeated name, repeating *both* names should strip away its cue. Across `80` both-repeated prompts versus `80` standard controls, right-name wins drop from `100%` to `86%` and the average raw score margin collapses by roughly two-thirds, from `3.72` down to `1.28` (a `65.6%` drop).
- **Three circuit checks:** Test whether the proposed circuit alone reproduces the score gap (**faithfulness**), whether knocking out subsets hurts the isolated circuit the same amount as the full model (**completeness**), and whether every included unit matters under at least one subset knockout (**minimality**).

## Where This Stops Working — and How to Disprove a Circuit Claim

In a strictly single-path network with no parallel backups and no downstream compensation, single-unit swaps already match direct writes. Even when a circuit passes faithfulness, completeness, and minimality on one sentence template, those three checks do not prove the same wiring holds on different sentence templates, training runs, or model families. Single-head measurements also leave open whether unit `9.6`'s cancellation comes from backup or downstream offset until route-isolated swaps are run.

**Disproof test:** Replace everything outside the proposed circuit with dataset averages; if the circuit fails to reproduce the full model's score gap, faithfulness fails. Knock out matching subsets in both the isolated circuit and the full model; if the isolated circuit collapses while the full model holds up, the circuit missed active backups (completeness fails). Remove the cue the circuit supposedly relies on; if the score margin does not drop, the mechanism claim is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Direct Effect vs. Total Effect** | A unit's own direct score write versus the net output change after later layers offset or cancel it |
| **Self-Repair (Hydra Effect)** | Downstream units reading an internal perturbation and adjusting to cancel its effect |
| **Path Patching** | Editing one unit while freezing chosen downstream routes to isolate a single pathway |
| **Faithfulness, Completeness, and Minimality** | Three checks testing whether a circuit alone reproduces the task, misses no backups, and holds no dead weight |
| **Induction Head** | A two-layer pair that copies the token after an earlier matching token |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/ioi-circuit-self-repair-and-faithfulness.md`
- **Source SHA-256:** `82c9e282a3c13e10d4ae29e46f777bafa6e8318d6b2cd9218d1df252f793ee57`
- **Verification Lab:** `mechanistic-interpretability-unified-concepts-research/labs/lab04_ioi_circuit_self_repair_and_faithfulness.py`
