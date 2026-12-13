# RFC-001: North Star Extensions for First-Principles Signal OS

> **Status:** Accepted & Implemented in v1.0 · **Scope:** All 5 Products (`apps/web` + `services/api`)

## 1. Why Extend Beyond a Static Signal Browser
The baseline 5-product spec establishes a strong verifiable foundation: pinned Signal Atoms, a Trends Radar, a Bottleneck Advisor, an Executable Disproof Lab, a Learning Academy, and a Meaning-Review Queue. To make **First-Principles Signal OS** a genuine *research instrument* rather than a catalog, v1.0 adds four architectural extensions that compound across all five products:

### Extension A — Cross-Domain Limit Bridge Graph (`/radar` & `GET /api/v1/trends/bridges`)
Instead of only listing themes in a table, expose a structured **Bipartite Limit Bridge Graph** connecting the **6 Fundamental Limits** → **11 Themes** → **10 Repositories** with arena breakdowns. Clicking any limit (e.g., `boundary_constraint`) surfaces how *SVD alignment*, *Gabor uncertainty*, *CBF-QP safety*, *SpaceX convexification*, *GPS relativity*, and *Quantum Surface Codes* share the exact same structural barrier.

### Extension B — Interactive Break-Point Phase-Transition Sweeps (`/lab` & `POST /api/v1/disproof/sweep`)
Single-point runs show *whether* a mechanism passed at one default parameter; **Break-Point Sweeps** run a deterministic multi-point parameter sweep (e.g., noise `0% → 25%`, outlier fraction `0% → 45%`, DEIM anchor points `4 → 20`, Kalman `q_acc` `0.0 → 0.20`) and return paired Baseline vs. Method curves so engineers see the exact phase transition where naive methods collapse—and where the SOTA method itself eventually breaks.

### Extension C — Coupled-Limit Tradeoff Diagnosis (`/advisor` & `POST /api/v1/advisor/diagnose`)
Fixing one fundamental limit almost always introduces a secondary risk (e.g., solving `waiting_or_movement` with a neural surrogate or ROM introduces `sample_support` / `boundary_constraint` extrapolation risk; tightening `feedback_or_delay` triggers `boundary_constraint` actuator saturation). The Advisor explicitly surfaces **Primary Limit + Secondary Tradeoff Limit + Safe 2-Step Adoption Plan**, while enforcing a **DB-sourced citation guard** (`ungrounded_citations_blocked`; citations are drawn from the retrieved rows, so it is always 0 today).

### Extension D — Falsification-Aware Meaning Review (`/review` & `POST /api/v1/reviews`)
Reviewers can inspect the live Disproof Lab receipt right beside the 5-Rung Why-Ladder and 3-Layer MML packet, filter by `Disproof-Lab Verified First`, and optionally attach a failing `disproof_run_id` when flagging a Signal Atom as `needs_revision`.

## 2. Preserved Hard Invariants
- PostgreSQL / SQLite `CHECK (NOT claims_allowed OR review_status = 'verified')` enforced at the database engine level.
- Zero ungrounded citations in `/advisor/diagnose`.
- SHA-256 allowlist on every `/disproof/run` execution (`/disproof/sweep` checks the experiment id only).
- All frontend components, tokens, charts, and boards built on **`@mehtama1234/signal-desk-ui` (v0.4.0)**.
