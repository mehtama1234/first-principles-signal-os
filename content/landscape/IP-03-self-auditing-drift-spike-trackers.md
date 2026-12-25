# Self-Checking, Spike-Proof Sensor Blending for GPS-Free Navigation and Plants

> **Core Limit:** Missing or Mixed Information (`information`) & Few Measurements and Broken Readings (`sample_support`)  
> **Notice:** Technical invention brief and prior-art engineering analysis for patent counsel review; not legal advice. Every measured figure below is reproduced by `labs/lab08_observability_kalman_validation.py` and `labs/lab03_sparsity_compressed_sensing.py`.

---

## Why Do Trackers Ignore Fresh Sensor Readings Right When a Plant or Aircraft Needs Them Most?

Over **1,500 commercial flights every day** now face GPS jamming or spoofing, and factory sensors routinely fire sudden broken spikes. Standard position and machine trackers fail silently in two ways:

1. **Overconfidence makes a tracker go blind.** If a tracker assumes its own motion math is perfect (zero allowance for unexpected wind or wear), its internal doubt shrinks toward zero. Once it believes it has zero doubt, it ignores fresh real-world measurements. In `lab08`, that overconfidence lets position drift explode to **`4.39`** while its hidden self-check score blows up to **`409,373`** (compared to the healthy target of `2.0`).
2. **Squaring errors hands control to broken spikes.** Standard trend fitting squares every gap between the line and a reading. One reading that is `10` units wrong counts `100` times more than a `1`-unit error. With just **`10%`** broken spikes, a squared-error line gets dragged **`75.02%`** off the true slope (`lab03`).

---

## Why Live Self-Checking Plus Plain-Distance Spike Rejection Keeps the Lock

This sensor-blending engine prevents both silent failures inside one live loop:

1. **Continuously audit whether real errors match expected doubt.** At every step, the tracker compares how far fresh measurements actually land from its forecast against how confident it claims to be. When real errors run wider than expected, it automatically raises its uncertainty floor so it keeps listening to fresh fixes. In `lab08`, this cuts position drift **`14×`** (from `4.39` down to **`0.314`**) and brings the self-check score to **`1.78`**, right next to the ideal `2.0`.
2. **Score sensor mismatches by plain distance instead of squared distance.** Using plain absolute distance stops `10%` gross sensor spikes from pulling the fit off course — cutting slope error **`150×`** (from `75.02%` down to **`0.50%`** in `lab03`).
3. **Check whether the active sensors can actually see every motion direction.** When switching from GPS to magnetic maps or motion sensors, the engine checks in real time whether any direction has gone blind and flags it immediately instead of silently guessing.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** Plain-distance rejection fails if more than half of all active sensors are spoofed in the exact same coordinated direction at once, and live self-checking cannot recover a direction that no remaining sensor can physically measure.
- **Exact break test:** Run `labs/lab08_observability_kalman_validation.py` and `labs/lab03_sparsity_compressed_sensing.py`. If an overconfident zero-allowance tracker matched the calibrated tracker under unexpected wind, or if squared-error fitting resisted `10%` broken spikes as well as plain distance, this explanation would be disproved.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Calibrated-Q Kalman Filter** | Sensor-blending tracker that keeps a realistic floor on unexpected motion noise so it never ignores fresh measurements. |
| **Normalized Estimation Error Squared (NEES)** | Live self-check score comparing actual forecast error against the tracker's claimed uncertainty (ideal value matches dimension `2.0`). |
| **L1 Residual Rejection** | Scoring mismatches by plain absolute distance rather than squared distance so gross sensor spikes cannot pull the estimate. |
| **Observability Rank Monitor** | Real-time check confirming that the currently active sensors can mathematically distinguish every motion direction. |

- **Target Patent Classes:** `G01C 21/16` (inertial/hybrid navigation), `G01S 19/49` (GPS-denied fusion), `G05B 23/02` (fault diagnostics), `G06N 7/01` (probabilistic estimation).
- **Prior Art Reviewed:** Classical fixed-setting trackers (such as `US5051751A`) assume steady, clean bell-curve noise and break silently under unmodeled disturbances or spoofing bursts.
- **Commercial Fit:** GPS-free aviation and drone navigation, autonomous ships and defense craft, and live vibration monitoring across power plants and factories.
