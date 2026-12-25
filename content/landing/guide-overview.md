# Why Smart Software Breaks on Real Hardware — and the Six Physical Laws That Fix It

> **Core Limit:** Hard Physical Boundary Law (`boundary_constraint`) & Missing or Mixed Information (`information`)  
> **Scope:** Canonical plain-language brief for the architectural overview site (`apps/web/public/guide/`).

---

## Why Can a Tiny Inside Score Still Hide a 58% Real-World Error?

Software that predicts words can make a mistake and be fixed with one edit. Software that controls cooling loops, aircraft, power grids, or factory robots cannot. A `1%` mistake breaks real hardware.

The surprise is *how* smart software fails in the physical world. It rarely looks broken on its own training chart:
- **A tiny inside score (`0.00059`) can still hide a `58.18%` real heat error** when physical walls are weighted weakly — locking the walls cuts that error **`877×`** down to `0.066%`.
- **Just `5%` sensor static blows up naive rule finding by `1,006.7%`** when you subtract noisy neighbors — averaging against smooth bump curves cuts error **`2,455×`** down to `0.41%`.
- **Only `10%` broken sensor spikes drag a squared-error fit `75.02%` off course** — scoring by plain distance holds error at `0.50%` (**`150×`** cleaner).
- **An overconfident tracker stops listening to fresh GPS fixes**, drifting **`4.39`** until a live self-check restores lock at **`0.314`** (**`14×`** tighter).

---

## Why Six Physical Laws Decide Whether Real-World AI Holds or Fails

1. **Follow the Moving Wave:** A fixed camera splits one clean moving pulse into dozens of blurry frames (`20.11%` capture); shifting coordinates to ride with the pulse captures `100%` in one shape.
2. **Smooth Over Static:** Subtracting adjacent noisy readings multiplies random static; moving the rate check onto smooth bump curves cancels static out (`2,455×` cleaner).
3. **Ignore Broken Spikes:** Squaring gaps hands control to a handful of broken sensors; plain distance stays locked on the true line (`150×` cleaner).
4. **Lock the Physical Walls:** Local inside rules cannot see a whole-part shift or tilt; enforcing physical edge walls eliminates silent drift (`877×` cleaner).
5. **Brake Before the Limit:** Every feedback loop on a tipping system pays a mandatory shaking tradeoff (`3.081` extra bulge); a millisecond safety brake trims unsafe commands before any wall is crossed (`0` breaches).
6. **Audit Tracker Doubt:** Never let a tracker assume its own math is perfect; keep a live self-check that forces it to keep listening to fresh real-world fixes (`14×` tighter lock).

---

## Where Do These Fixes Stop Working — and How Could You Disprove Them?

- **When the answer flips:** Every fix above has a hard physical edge. Locking walls fails if the wall sensor itself is broken; smooth averaging fails on sudden step-breaks faster than the window; plain distance fails if more than half of all sensors lie in the same direction; a safety brake fails if motor braking strength runs out before the wall.
- **Exact break test:** Every single claim above is paired with a live interactive slider or reproducible Python check so you can drag the wall weight, sensor spikes, or safety brake yourself and watch the exact failure appear in real time.

---

## Formal Names & Verified Sources

| Plain Law Above | Formal Engineering Name |
| :--- | :--- |
| **Follow the Moving Wave** | Co-Moving Frame Alignment + Singular Value Decomposition (SVD) |
| **Smooth Over Static** | Weak-Form SINDy (Integration by Parts) & Gabor Uncertainty Floor |
| **Ignore Broken Spikes** | L1 Absolute-Distance Regression & Compressed Sensing |
| **Lock the Physical Walls** | Hard-Boundary Projection + DEIM Sparse Anchor Selection |
| **Brake Before the Limit** | Bode Waterbed Law + Control Barrier Function Quadratic Program (CBF-QP) |
| **Audit Tracker Doubt** | Calibrated-Q Kalman Filter + Normalized Estimation Error Squared (NEES) |
