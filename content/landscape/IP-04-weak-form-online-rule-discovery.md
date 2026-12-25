# Noise-Proof Live Rule Finding via Smooth Weighted Averages

> **Core Limit:** Missing or Mixed Information (`information`) & Few Measurements and Broken Readings (`sample_support`)  
> **Notice:** Technical invention brief and prior-art engineering analysis for patent counsel review; not legal advice. Every measured figure below is reproduced by `labs/lab04_sindy_governing_equations.py` and `labs/lab02_fourier_wavelets_multiscale.py`.

---

## Why Does Just 5% Sensor Static Blow Up Live Rule Finding by Over 1,000%?

Factory operators want short, human-readable physical rules pulled directly from live turbine, battery, pump, and robot readings so they can spot wear early without trusting unexplained software. To find a physical rule, you need to know how fast a quantity is changing from moment to moment.

The naive shortcut is subtracting each sensor reading from the one right before it and dividing by the tiny time step. That single division amplifies rapid random static enormously: because the time step is tiny, dividing noisy differences by a tiny number turns harmless `5%` factory jitter into massive fake spikes. In `lab04`, that neighbor-subtraction shortcut blows up the discovered rule's numbers by **`1,006.67%`**, making live rule finding useless on real noisy machines.

---

## Why Moving Rate-of-Change Checks Onto Smooth Bump Averages Cuts Error 2,455×

Instead of subtracting raw noisy readings at single instants, this design shifts the rate-of-change calculation onto smooth, gentle curves:

1. **Average against smooth bump curves that fade to zero at both ends.** Using an exact math identity, you multiply the noisy sensor stream by the *slope of a smooth test curve* and add it up over a short window. Because the smooth curve has zero noise of its own, adding across the window cancels out random up-and-down static before rule selection ever begins. In `lab04`, this cuts rule error **`2,455×`** — from `1,006.67%` down to **`0.41%`** under the exact same `5%` static.
2. **Use smooth fade-in windows instead of sharp cliff cuts.** Slicing a signal with a sharp on/off window splatters fake ripples across tones (`6.882` blur). Smooth bell-shaped windows hit the exact **`0.500`** sharpness floor (**`13.7×`** cleaner in `lab02`).
3. **Run in sliding windows on edge hardware.** By checking successive windows continuously, the system tracks real physical wear — such as rising friction, pump fouling, or battery aging — as plain readable numbers.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** Smooth-window averaging cancels random jitter, not systematic sensor bias or sudden step-change breaks (such as a snapped shaft) that happen faster than the window width. If a true wear term is missing from the candidate rule list, no averaging can discover it.
- **Exact break test:** Run `labs/lab04_sindy_governing_equations.py` and `labs/lab02_fourier_wavelets_multiscale.py`. If subtracting noisy neighbors achieved under `1%` error under `5%` static, or if sharp box cuts matched smooth bell windows in time-tone sharpness, this explanation would be disproved.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Weak-Form SINDy** | Finding sparse physical equations by multiplying noisy data against smooth test curves instead of differentiating raw data. |
| **Integration by Parts** | Exact math rule that moves a rate-of-change calculation off noisy sensor data and onto a known smooth curve. |
| **Gabor Uncertainty Floor (`0.500`)** | Hard physical limit on how sharply you can pin down both *when* a tone happens and *what pitch* it has; achieved by smooth Gaussian windows. |
| **Sliding-Window Online System Identification** | Repeating sparse rule discovery over moving time windows to measure physical wear coefficients live. |

- **Target Patent Classes:** `G06F 17/18` (statistical/sparse regression), `G05B 13/04` (model-based adaptive system identification), `G05B 23/02` (predictive maintenance diagnostics).
- **Prior Art Reviewed:** Classical equation discovery relies on clean simulation data or heavy pre-filtering that introduces lag and distorts timing. Almost no filings cover sliding-window smooth-average sparse discovery running live on noisy factory sensors for wear tracking.
- **Commercial Fit:** Predictive maintenance for turbines, pumps, and cooling loops; battery health tracking; and live robot friction and load recalibration.
