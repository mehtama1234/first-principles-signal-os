# Why a Steadily Shrinking Learning Step Freezes Up When the World Shifts

> **Core Limit:** Feedback and Delay · **Course:** `princeton-warren-powell-sda-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does an estimator that weights new data by `1/n` freeze in place when customer demand suddenly jumps?

Suppose an airport ride-sharing app estimates average pickup wait time by blending every new reading with weight `1/n`, where `n` is the total number of rides so far. After 10,000 rides, a brand-new terminal opens and true wait times double. On ride 10,001, the weight on the new reading is only `0.0001`. The estimate barely moves, leaving dispatchers stuck on outdated numbers for thousands of rides.

Choosing how much weight to give each new observation is not a throwaway detail—it is its own ongoing decision problem. Shrinking the step too fast freezes you in the past during a real shift; keeping the step too large makes your estimate bounce wildly around random daily noise.

## Why textbook `1/n` schedules and single-valley bounds break in live policy tuning

Week 3 of the Princeton course and Ghadimi's non-single-valley optimization lecture pinpoint two reasons why textbook step-size rules break in real operations:
1. **`1/n` and harmonic schedules assume a frozen world:** Weighting new readings by `1/n` or `a / (a + n)` is ideal only when estimating one fixed, unchanging average. In value-function updates (where the target itself moves as the decision rule improves) and live markets (pricing, ad bidding, seasonal demand), data is *inherently shifting*. Once `n` grows large, a fixed shrinking schedule stalls completely.
2. **Bumpy policy landscapes have no global speed guarantee:** When tuning rule thresholds, safety buffers, or neural policies through simulation, the payoff surface has multiple hills and valleys. Unlike smooth single-valley problems—where reaching within `epsilon` of the best score takes `O(1 / epsilon^2)` steps—no general rate can guarantee finding the single global peak on a bumpy noisy surface.

## Why feedback-driven step sizes and multi-run flat-spot selection fix the delay limit

The root bottleneck is **Feedback and Delay**: every update trades slow reaction to real shifts against overreacting to random noise. Two verified mechanisms manage that tradeoff directly from observed feedback:

1. **Shrink the step only when errors flip direction:** Instead of shrinking the step on every clock tick, watch consecutive update directions. When errors keep pointing in the same direction (all positive after the new airport terminal opens), the system is in a real shift—keep the step large to catch up quickly. Only when consecutive updates flip back and forth between positive and negative (signaling oscillation around a steady target) shrink the step size.
2. **Track bias versus noise automatically:** A single-parameter adaptive filter estimates how much of the current error comes from real drift versus random jitter. It stays near `1` during rapid shifts or low noise and naturally drops toward `1/n` (never below `1/n`) once the target settles into noisy balance. Per-coordinate adaptive scaling also adjusts each knob by its own history of squared updates.
3. **Stop at a random step and pick the flattest candidate across runs:** On bumpy noisy policy landscapes, Ghadimi's randomized gradient method stops at a randomly chosen step and reaches an `epsilon`-flat spot in `O(1 / epsilon^4)` noisy slope calls. Running multiple independent or warm-started trajectories and picking the candidate with the smallest measured slope delivers high-probability flat-spot reliability in `O(log(1 / failure_chance) / epsilon^4)` calls.

## Where this stops working — and how to disprove it

Adaptive step sizes still face a fundamental tradeoff when a real shift is smaller than daily observation noise, or when a freak streak of random noise mimics a brief shift and causes temporary overreaction. On bumpy policy landscapes, multi-run randomized tuning guarantees reaching a *local flat spot* rather than proving you found the single best global peak.

**How to disprove this explanation:** Run a mid-stream regime shift (such as doubling true wait times after 10,000 observations) and compare a fixed shrinking schedule `a / (a + n)` against a sign-flip or bias-variance adaptive step size with zero manual resets. If the fixed shrinking schedule tracks the shift with lower squared error than the adaptive rules, this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Harmonic Stepsize $\alpha_n = a/(a+n)$ & Robbins–Monro | Fixed time-decaying weight optimal for stationary averages, but stalls on nonstationary ADP targets and regime shifts |
| Kesten's Rule | Adaptive stepsize that shrinks only when consecutive stochastic gradients flip sign, staying large during persistent drift |
| Bias-Adjusted Kalman Filter (BAKF) & AdaGrad | State-dependent adaptive stepsizes balancing estimated drift bias against noise variance (BAKF stays between $1/n$ and $1$) |
| Randomized Stochastic Gradient (RSG / 2-RSG / 2-RSPG-V) | Ghadimi's nonconvex tuning methods achieving $\epsilon$-stationarity in $O(1/\epsilon^4)$ and high-probability $(\epsilon, \Lambda)$-stationarity in $O(\log(1/\Lambda)/\epsilon^4)$ calls |

- **Survey Source:** `princeton-warren-powell-sda-concepts-research/research/deep-surveys/12-stepsizes-and-nonconvex-policy-tuning.md` (`sha256: 3f424cbc5ac1283c33e52d534797122b0a24a4cfb460d22222f33c0acd36d2e6`, `selected_sections_read`)
- **Primary Course Notes:** `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt` (`sha256: beec5b421a1992d0a91a9c9f09fa29911888cae6273414de067fa619174abcfd`, Pages 53–54, 87–114) and `ghadimi-stochastic-optimization-for-nonconvex-problems-feb-25.txt` (`sha256: 822082e0863f78ef367a1871c746811fbf8fca22abd52318a3e98310f3fbc3b8`, Pages 1–15)
- **Frontier Source:** `raw-material/frontier-sources/rlso-20-chapter-architecture-and-convex-adp.md` (`sha256: 199b073eb66072e137a278a1ead41df0cb6f047e2c8feaada73751fff9130ae4`)
- **Evidence Boundary:** Nonconvex RSG/2-RSG establishes local stationary-point complexity, not a finite-time global optimality rate; heavy-tailed outliers can still trigger adaptive stepsizes briefly.
