# Why Separating Natural Drift From Motor Push Fixes Forecasts on New Commands

- **Fundamental Limit:** Hidden Information (`information`)
- **Verification Scripts:** `labs/lab05_dmd_koopman_linear_lifting.py`, `scripts/disproof_lab/exp_02_dmdc_control_disambiguation.py`, `scripts/disproof_lab/exp_03_koopman_lifted_linearization.py`
- **Review Gate:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why Mixing Motor Push Into Natural Motion Breaks Forecasts on New Commands

Straight-line systems are easy to forecast hundreds of steps ahead. Yet real machines rarely move in straight proportions. Worse, motors, valves, or heaters usually push the machine while you record it.

This raises two practical questions:

1. Why does a predictor trained on a heated room fail the instant you change the heater setting?
2. How can tracking one extra number turn a curved physical rule into exact straight-line steps?

---

## How Splitting Natural Drift From Motor Push Turns Curved Motion Into Straight Steps

### Why does ignoring your own control knob ruin forecasts?

Suppose a heater runs while you log room temperature every minute. A predictor that ignores the heater knob blames the warming on the room itself. It learns the false rule that an empty room heats itself up automatically.

The instant you turn the heater off or pick a new setting, that forecast collapses. Natural cooling and heater push were blended into one wrong decay number. Fitting both effects separately fixes the mix-up: next state equals natural drift times current state plus push effect times control knob.

### How does tracking one extra number turn curved motion into straight steps?

Suppose a two-number system updates its second number using the square of its first number. Because of that square, no two-number straight-line rule can match it.

Now add one extra tracked quantity equal to the first number squared. That squared quantity obeys its own exact straight-line step rule. The expanded three-number list now advances in exact straight steps without faking the physics.

### What if you only have one sensor?

Stacking recent readings of a single sensor into a short history column reconstructs hidden variables. Even chaotic motion often behaves smoothly most of the time, interrupted by brief bursts that act as outside pushes.

---

## Where Straight-Step Lifting Fails When New Forces Hit Outside Past Data

Most curved systems do not have a tiny list of extra features that stays closed forever. Picking the wrong extra features makes long-range forecasts drift. Also, if your control knob always copies the current state with no independent test nudges, no fit can separate natural drift from knob push.

---

## Measured Forecast Drift: Mixing Motor Push vs. Separating Drift From Push

| What Was Tested | Naive Baseline | First-Principles Fix | Measured Result |
| :--- | :--- | :--- | :--- |
| **Natural Drift vs. Control Push** | Mixed fit estimates drift **0.8031** vs. true **0.85**; new-input error **1.6163** | Separated fit recovers exact **0.85**; new-input error **9.43 × 10⁻¹⁶** | Exact separation on new commands |
| **Control Disambiguation Check** | Single mixed predictor fails on new inputs | Two-part drift + push predictor tracks cleanly | Verified clean forecast |
| **Lifted Straight-Line Rule** | Raw 2-number straight fit misses squared coupling | Adding first number squared makes step update exact | Zero step error |

---

## Five-Step Cause Chain: From Hidden Motor Push to Forecast Divergence

1. *Why did the mixed predictor estimate natural drift as 0.8031 instead of 0.85?* Without seeing the control input, it folded the external push into the natural decay rate.
2. *Why did that mixed predictor hit 1.6163 error on a brand-new control input?* A new command breaks the old correlation between state and push, exposing the wrong drift number.
3. *Why did separating drift and push drop error to 9.43 × 10⁻¹⁶?* Estimating natural drift and push gain simultaneously recovers the exact true dynamics for any future command.
4. *Why did adding one squared feature remove curved step error completely?* The squared feature closes the straight-line update loop, eliminating approximation drift.
5. *What bottom limit does this hit?* Hidden Information — unrecorded inputs or missing coordinates disguise simple dynamics as unpredictable error.

---

## Exact Disproof Test for Separating Natural Drift From Motor Push

Train a mixed predictor and a separated drift-plus-push predictor on forced data, then test both on a brand-new control command. If ignoring the control knob matches the separated predictor on new inputs, this explanation is wrong.

---

## Formal Names & Pinned Sources

- **Transcript corpus:** `raw-material/youtube/transcripts/data-driven-science-and-engineering/clean/` (24 lectures).
- **Validated lecture briefs:** `analysis/why-ladder/dmd.md`, `analysis/why-ladder/koopman.md`, `analysis/why-ladder/ddse-007-dmd-examples.md`, `analysis/why-ladder/ddse-013-koopman-representations.md`, `analysis/why-ladder/ddse-017-koopman-observable-subspaces.md`, `analysis/why-ladder/ddse-021-havok-short.md`, `analysis/why-ladder/ddse-022-havok-chaos-examples.md`.
- **Verification scripts:** `labs/lab05_dmd_koopman_linear_lifting.py`, `scripts/disproof_lab/exp_02_dmdc_control_disambiguation.py`, `scripts/disproof_lab/exp_03_koopman_lifted_linearization.py`.

> **Paper names (optional reference):** Dynamic Mode Decomposition (DMD), DMD with Control (DMDc), Koopman Operator Theory, Koopman Observable Subspaces, Time-Delay Embedding (HAVOK).
