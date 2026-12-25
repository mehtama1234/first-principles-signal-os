# Why a Model Can Obey the Heat Law Inside and Still Get Every Temperature Wrong

- **Primary Source:** Romulo M. Silva & Alvaro L. G. A. Coutinho, *Physics-Based Machine Learning: Lecture Notes* (`arXiv:2612.17513v1`, submitted 10 Dec 2026; verified metadata mirror: `https://dimensionlab.org/papers/2612.17513`).
- **Fundamental Limit:** Hard Boundary Law (`boundary_constraint`) & Missing Data Coverage (`sample_support`)
- **Verification Scripts:** `labs/lab09_weighted_residuals_pinn_residual_gap.py`
- **Inspection Scope:** `selected_sections_read` (verified abstract and metadata, paired with repeatable local verification).
- **Review Gate:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why Local Neighbor Bends Cannot See a Whole-Bar Shift Until the Ends Are Pinned

Consider a straight metal bar with both ends clamped to ice blocks at zero degrees and a heater warming the middle. At every interior spot, heat obeys one local rule: if a spot is hotter than its left and right neighbors, heat flows out; if colder, heat flows in. That local rule checks only how sharply temperature bends.

When engineers train a neural network to obey that local bend rule, two puzzles appear:

1. Why can the computer report a tiny 0.000589 interior physics mismatch while missing the true temperature by 58.18%?
2. Why does squaring local bend mismatch make training 64× stiffer than averaged smooth balance?

---

## How Pinning Both Ends and Choosing Smooth Weighting Stops Whole-Bar Drift and Stiff Training

### Why do classical physics solvers and physics neural networks share one core idea?

You cannot check infinitely many points along the metal bar one by one. Every solver plugs a candidate temperature curve into the local physical rule, measures where it fails to balance, and forces chosen weighted averages of that mismatch to zero.

Changing only how you weight that mismatch yields four classical methods: cell-by-cell heat balance, isolated spot checking, smooth averaged balance, and squared local mismatch. Physics neural networks belong to the squared local mismatch family.

### Why can a 0.000589 interior mismatch hide a 58.18% real temperature error?

Take the true temperature curve and add 50 degrees everywhere, or tilt it smoothly from left to right. Does the local bend between any spot and its two neighbors change? Not at all.

Every interior spot still satisfies the local bend rule with 0.000589 mismatch. Yet the whole curve floats far away from the true temperature because the two clamped ice ends were given too little weight. Enforcing strong end-clamp weights pins the curve down and cuts true error 877× from 58.18% to 0.0663%.

### Why does squaring the local bend make training 64× stiffer?

Squaring magnifies sharp, fast wiggles vastly more than slow, broad temperature curves. Across 8 wave shapes, averaged smooth balance gives a 64× pull ratio between the fastest wiggle and the slowest curve. Squaring the local bend squares that ratio to 4,096× (64× stiffer). Fast wiggles dominate every training step while broad boundary errors barely move.

### How do reusable physics maps avoid retraining from scratch?

A single physics network solves for one fixed heater setting. Newer reusable maps learn a rule that converts any new heater pattern into its temperature curve in one pass. Some blend learned spatial shapes, others multiply repeating wave speeds directly, and hybrid versions check both examples and the physical balance rule.

---

## Where Wall Pinning Fails If Edge Sensors Lie or Sharp Jumps Break Local Bends

Squared local-mismatch training fails whenever boundary walls carry weak weight or sharp jumps make local bends ill-defined. Even strong wall enforcement fails when the measured wall readings themselves are wrong. Purely example-trained reusable maps also fail on brand-new heater patterns far outside their training examples unless checked by the physical rule.

---

## Measured Heated-Bar Error: Weak Wall Weights vs. Pinned Ends

| What Was Tested on the Heated Bar | Weak / Naive Setup | Fixed Setup | Measured Result |
| :--- | :--- | :--- | :--- |
| **Fast-vs-Slow Pull Ratio (8 wave shapes)** | Averaged smooth balance **64.0×** | Squared local bend **4,096.0×** | **64.0×** stiffer to train |
| **Weak End-Clamp Weight (0.005)** | Interior mismatch **0.000589** | Real temperature error **58.18%** | Tiny mismatch hides huge real error |
| **Strong End-Clamp Weight (100.0)** | Real error starts at **58.18%** | Real error drops to **0.0663%** | **877×** lower real error |

---

## Five-Step Cause Chain: From Tiny Inside Mismatch to Whole-Bar Temperature Drift

1. *Why did a 0.000589 interior mismatch allow a 58.18% temperature error?* Local bend rules cannot see a constant shift or straight tilt across the whole bar.
2. *Why did raising the end-clamp weight cut real error 877× down to 0.0663%?* Pinning both ends removes the free shift and tilt, forcing the unique true temperature curve.
3. *Why did squaring the local bend jump the pull ratio from 64.0× to 4,096.0×?* Squaring a second-difference rule squares its spread between fast wiggles and slow curves.
4. *Why does 64.0× higher stiffness stall training on broad errors?* Updates spend almost all their effort chasing tiny fast wiggles while slow boundary errors barely budge.
5. *What bottom limit does this hit?* Hard Boundary Law — local interior laws leave global solutions undetermined until boundary constraints are strictly enforced.

---

## Exact Disproof Test for Weak Wall Weights and Stiff Squared Training

Run the heated-bar verification comparing averaged smooth balance against squared local mismatch, and weak versus strong end-clamp weights. If squaring local bends keeps the same 64.0× pull ratio, or if a 0.000589 interior mismatch guarantees low real error under weak wall weights, this explanation is wrong.

---

## Formal Names & Pinned Sources

- **Primary source:** Silva & Coutinho, *Physics-Based Machine Learning: Lecture Notes* (`arXiv:2612.17513v1`, 10 Dec 2026; verified abstract via `https://dimensionlab.org/papers/2612.17513`).
- **Cross-links:** `research/deep-surveys/svd-low-rank-coordinates.md`, `research/deep-surveys/fourier-wavelets-multiscale.md`, `research/deep-surveys/sindy-governing-equations.md`, `research/deep-surveys/observability-kalman-validation.md`.
- **Verification script:** `labs/lab09_weighted_residuals_pinn_residual_gap.py` and `analysis/signals/academia/silva-coutinho-weighted-residuals-pinns-operators.json`.

> **Paper names (optional reference):** Method of Weighted Residuals (MWR), Galerkin Method, Collocation, Subregion / Finite Volume, Physics-Informed Neural Network (PINN), Condition Number (κ), DeepONet, Fourier Neural Operator (FNO), Physics-Informed Neural Operator (PINO).
