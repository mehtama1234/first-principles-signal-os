# Hard-Wall Fast Physics Models with Live Error Bounds

> **Core Limit:** Hard Physical Boundary Law (`boundary_constraint`) & Waiting and Moving Data (`waiting_or_movement`)  
> **Notice:** Technical invention brief and prior-art engineering analysis for patent counsel review; not legal advice. Every measured figure below is reproduced by `labs/lab09_weighted_residuals_pinn_residual_gap.py` and `labs/lab06_reduced_order_models_fluids.py`.

---

## Why Can a Clean Inside Score Still Allow a Whole-Part Error in Fast Physics Models?

Engineers build fast learned physics models to replace slow step-by-step grid runs that take hours. Most teams train these models by adding two soft penalty scores together: one score checks whether the inside of a metal part or airflow obeys the local physical rule, and a second score gently penalizes error along the outer walls.

That shortcut breaks silently. You can shift an entire temperature curve upward by 50 degrees without changing how sharply it bends between neighboring inside spots. Because the local inside rule only checks bends between neighbors, the inside score can look nearly perfect (`0.000589`) while the real temperature everywhere along the part is off by **`58.18%`** when wall weights are weak (`0.005`). At the same time, squaring local bends magnifies fast wiggles **`64×`** more harshly than averaged balances (`4,096×` vs. `64×` pull ratio across 8 wave shapes), making training slow and fragile.

---

## Why Enforcing Walls Inside the Model and Checking 8 Smart Anchor Spots Fixes Both Limits

Instead of hoping a soft training penalty keeps a fast model pinned to physical walls, this design changes three concrete steps:

1. **Build the wall rule into the model's structure.** A hard wall layer locks every prediction to the known edge temperatures, pressures, or speeds before the answer leaves the model. The curve cannot float away from the physical boundary.
2. **Check curved physical forces at only a handful of smart anchor spots.** Full grids waste time recalculating smooth regions at hundreds of points. Picking `8` high-signal anchor spots out of `200` cuts spatial work **`25×`** while holding full-field error to **`0.6273%`** on unseen cases.
3. **Attach a live inside-versus-wall check to every answer.** Before an engineer or controller trusts a fast prediction, a dual check scores both the inside balance and the wall match, flagging unfamiliar shapes immediately.

In repeatable verification (`lab09`), enforcing hard wall weight cuts true temperature error **`877×`** — from `58.18%` down to **`0.0663%`**.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** Hard-wall enforcement only locks predictions to the wall readings you supply. If the wall temperature sensor itself is broken, or if a sharp shock wave breaks smoothness across the anchor spots, the bound loses accuracy and must trigger fallback to a full grid check.
- **Exact break test:** Run `labs/lab09_weighted_residuals_pinn_residual_gap.py` and `labs/lab06_reduced_order_models_fluids.py`. If weak wall weight (`0.005`) with a `0.000589` inside score prevented large real error, or if `8` smart anchor spots could not hold full-field error under `1%`, this mechanism would be disproved.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Physics-Informed Neural Network (PINN)** | A neural network trained with soft penalty scores on local physical equation mismatches. |
| **Hard-Boundary Projection / Distance Lift** | A structural layer that forces predicted fields to match known wall values identically. |
| **DEIM Anchor-Spot Hyper-Reduction** | Greedy selection of a tiny subset of grid points (`8 / 200`) to evaluate nonlinear terms `25×` faster. |
| **Dual-Residual Runtime Certificate** | Independent live scoring of interior equation mismatch and boundary mismatch on every call. |

- **Target Patent Classes:** `G06F 30/27` (ML-assisted engineering simulation), `G06N 3/04` (network architectures), `G06F 17/13` (differential equation solving).
- **Prior Art Reviewed:** PatSnap Sep 2026 fluid-AI dataset (`81` published records; `G06F` `86.4%`, `G06N` `85.2%`) focuses on unconstrained soft-penalty training over fixed meshes. Siemens Industry Software (`WO2025023920A1`, Jan 30, 2025) feeds boundary conditions as *inputs* to a turbulence model rather than structurally locking zero boundary drift with anchor-spot hyper-reduction and live dual error certification.
- **Commercial Fit:** Aerospace and automotive heat/airflow design, chip-package and server-hall cooling models, and live plant twins.
