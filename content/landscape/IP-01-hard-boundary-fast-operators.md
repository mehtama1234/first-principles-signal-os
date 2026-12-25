# Invention Disclosure IP-01: Hard-Boundary Enforcing Fast Physics reusable mapping rules with Certified Error Bounds

> **Why does this matter from first principles?** Software that predicts text can retry a mistake for free, while software that steers heat, power, flight, or factory machines breaks real hardware on a 1% slip.


> **Notice:** Technical invention disclosure and prior-art engineering analysis for patent counsel review; not legal advice. Every performance figure is reproduced by `labs/lab09_weighted_residuals_pinn_residual_gap.py` and `labs/lab06_reduced_order_models_fluids.py`.

---

## Plain-Language Summary of the Problem
Fast AI physics models trained with soft penalty terms (soft-penalty physics networks) suffer from a silent failure mode: the interior equation mismatch can look almost zero while the true physical field is massively wrong at the walls or edges. In our deterministic benchmark (`lab09`), a soft wall weight of `0.005` yields a tiny interior mismatch (`0.000589`) that hides a **58.18% real temperature error**. Simultaneously, classical strong-form squared-error training squares the numerical stiffness (`64.0 → 4096.0`, **64×** harder to optimize).

## Core Technical Invention (What Changed)
A hybrid fast stand-in models architecture and training/live answering pipeline that:
1. **Structurally enforces boundary conditions** via a distance-weighted boundary lift / hard-constraint projection layer (or enforced boundary penalty scheduling verified against exact wall checks) so predicted fields cannot drift off known wall/edge values.
2. **Evaluates nonlinear physics terms only at greedy smart anchor spots** (`lab06`: `8 / 200` spots = **25×** fewer spatial evaluations, `0.6273%` held-out error) instead of reconstructing the entire mesh at every step.
3. **Attaches a live boundary-plus-interior error certificate** to every live answering call, rejecting or flagging out-of-distribution geometries before downstream engineering decisions use them.

## Verified Working Embodiment (Deterministic Proof)
- **`labs/lab09_weighted_residuals_pinn_residual_gap.py`:** Enforcing wall constraints drops true solution error **877×** (from `58.18%` down to `0.0663%`) and demonstrates why weak/variational conditioning (`64.0`) avoids the `64×` stiffness blow-up (`4096.0`) of strong-form least squares.
- **`labs/lab06_reduced_order_models_fluids.py`:** Greedy anchor-spot selection cuts nonlinear evaluations **25×** (`200 → 8` spots) while maintaining `0.6273%` held-out full-field error.

## Target CPC Classes & Prior-Art Separation
- **Target CPC Classes:** `G06F 30/27` (ML-assisted computer-aided design/simulation), `G06N 3/04` (neural network architectures), `G06F 17/13` (differential equation solving).
- **Prior Art Reviewed:**
  - *Generic soft-penalty physics models fluid simulation filings* (PatSnap Sep 2026 dataset: 81 published records; `G06F` 86.4%, `G06N` 85.2%): rely on unconstrained soft-penalty loss sums over fixed spot-checking meshes without structural boundary enforcement or anchor-spot hyper-reduction.
  - *Siemens Industry Software (`WO2025023920A1`, published Jan 30, 2025):* combines a soft-penalty physics models trained on Navier-Stokes losses with a separate Reynolds-stress turbulence predictor taking boundary conditions as *inputs* rather than structurally guaranteeing zero boundary drift with anchor-spot hyper-reduction and live error certification.
- **Claimable Differentiators:**
  1. Structural hard-boundary satisfaction coupled with greedy anchor-spot nonlinear evaluation (`<= 10%` of mesh nodes).
  2. Dual-mismatch errors runtime verifier that independently scores interior balance vs. wall-boundary mismatch and triggers automatic fallback when boundary drift exceeds threshold.

## Commercial Applicability
Aerospace/automotive thermal & airflow design (PhysicsX/Luminary/BeyondMath segment), chip-package & AI-factory cooling fast stand-in models, and real-time digital twins.
