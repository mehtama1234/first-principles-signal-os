# A Model Can Obey the Heat Rule Inside and Still Be Wrong Everywhere

> **Core Limit:** Hard Physical Boundary Law (`boundary_constraint`) & Missing or Mixed Information (`information`)  
> **Scope:** Canonical plain-language source for the architectural overview landing pages (`apps/web/public/guide/`).

---

## Why Does Adding Fifty Degrees Everywhere Leave Every Local Bend Unchanged?

Software that predicts text can make a mistake and fix it on the next try. Software that runs cooling loops, aircraft, power grids, or factory robots cannot. One small slip breaks real hardware.

The surprise is *how* smart software fails in the physical world. It rarely looks broken on its own training chart:

- **Local inside checks miss a whole-bar shift:** Raising a heated metal bar by fifty degrees everywhere leaves every neighbor-to-neighbor temperature bend identical. Only pinning the physical walls locks the true temperature curve to reality.
- **Raw neighbor subtraction magnifies sensor static:** Dividing small random jitter between adjacent readings by a tiny time step blows up fake acceleration spikes. Averaging against smooth bump curves cancels static before fitting the rule.
- **Squared error obeys the worst broken sensor:** Squaring gaps hands control of the whole line to a handful of glitched readings. Scoring by plain distance lets honest readings win.
- **Overconfident trackers stop listening to fresh fixes:** Telling a tracker its motion rule has zero uncertainty shrinks its doubt to zero, so it ignores live GPS right when wind hits. Keeping a live self-check preserves lock.

---

## Six Physical Laws That Decide Whether Real-World Software Holds or Fails

1. **Ride with the moving wave** (`content/whitepapers/svd-low-rank-coordinates.md`): A fixed camera splits one clean moving pulse into dozens of blurry frames; shifting coordinates to travel with the pulse collapses it back into a single clean shape.
2. **Average static away** (`content/whitepapers/sindy-governing-equations.md`): Dividing noisy neighbor differences by a tiny time step blows up static; moving the rate check onto smooth bump curves cancels static before fitting.
3. **Ignore broken spikes** (`content/whitepapers/sparsity-compressed-sensing.md`): Squaring gaps gives one bad reading ten times off a hundred times more pull; scoring by plain distance lets honest readings win.
4. **Pin the physical walls** (`content/whitepapers/weighted-residuals-pinns-neural-operators.md`): Local inside heat rules cannot see a whole-part shift or tilt; locking physical edge walls pins the entire curve to reality.
5. **Brake before the limit** (`content/whitepapers/feedback-control-waterbed-limits.md`): Pushing down slow wobble on a tipping machine forces faster shaking elsewhere; a millisecond safety brake trims unsafe commands before any wall is crossed.
6. **Keep trackers honest** (`content/whitepapers/observability-kalman-validation.md`): Telling a tracker its motion math is exact shrinks its doubt to zero, making it ignore fresh GPS; keeping realistic doubt preserves lock.

---

## Where Even These Physical Fixes Stop Working — and How to Break Them Live

Every fix above has a hard physical edge where the answer flips:

- **Broken wall sensors:** Pinning physical walls locks the curve to bad edge readings if the wall sensor itself is broken.
- **Sudden step breaks:** Smooth bump averaging blurs a sharp cliff that happens faster than the averaging window.
- **Majority corruption:** Plain distance fails if more than half of all sensors lie in the same direction at the same time.
- **Unmeasured blind spots:** When no remaining sensor can physically see a motion direction, no software math can invent what was never measured.
- **Saturated brakes:** A millisecond safety brake cannot stop a machine if motor braking force runs out too late before the wall.

**Exact break test:** Every single claim above is paired with a live interactive browser sandbox or repeatable Python check so you can drag wall weights, inject broken sensor spikes, or weaken the safety brake yourself and watch the failure appear live.

---

## Formal Names & Verified Sources

| Plain Law Above | Formal Engineering Name |
| :--- | :--- |
| **Ride with the moving wave** | Co-Moving Frame Alignment + Singular Value Decomposition (SVD) |
| **Average static away** | Weak-Form SINDy (Integration by Parts) & Gabor Uncertainty Floor |
| **Ignore broken spikes** | L1 Absolute-Distance Regression & Compressed Sensing |
| **Pin the physical walls** | Hard-Boundary Projection + DEIM Sparse Anchor Selection |
| **Brake before the limit** | Bode Waterbed Law + Control Barrier Function Quadratic Program (CBF-QP) |
| **Keep trackers honest** | Calibrated-Q Kalman Filter + Normalized Estimation Error Squared (NEES) |
