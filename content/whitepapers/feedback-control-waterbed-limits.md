# Why Pushing a Feedback Controller Harder Forces Extra Shaking Elsewhere

- **Fundamental Limit:** Feedback Delay (`feedback_or_delay`)
- **Verification Scripts:** `labs/lab07_feedback_control_waterbed_limits.py`, `scripts/disproof_lab/exp_10_bode_waterbed.py`, `scripts/disproof_lab/exp_12_cbf_safety_filter.py`
- **Review Gate:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why Quieting Slow Shaking Always Pushes Extra Shaking Into Another Speed

Suppose you tune a drone autopilot to fight slow wind gusts. You turn up the correction strength, and slow drifting vanishes. Suddenly, mid-speed vibrations from the drone's own gyro sensors blow up violently.

This raises two sharp questions:

1. Why can no autopilot block wind gusts and sensor static at the exact same speed?
2. How can you guarantee a robot never crosses a safety wall even if the autopilot asks it to?

---

## How Hard Tradeoffs Across Speeds Force Controllers to Pair Feedback With a Fast Safety Brake

### Why can you never block wind and sensor static at the same speed?

A feedback controller reads one combined number: real position plus sensor static. It cannot tell whether a sudden wiggle came from a wind gust or from noisy electronics.

At every vibration speed, two fractions lock together by exact arithmetic: wind fraction leaking through plus sensor static fraction leaking through equals 1.00. Blocking 100% of wind at one speed forces 100% of sensor static at that same speed straight into the motors. Real autopilots work only because wind gusts are slow while sensor static is fast.

### Why does crushing slow errors force a vibration bulge at medium speeds?

Real motors take time to spin up, and sensors arrive after a delay. Because reaction speed is finite, pushing errors below 1× in one speed band forces a compensating bulge above 1× in another band.

Worse, if the craft tips over on its own without active balancing, the upward error bulge is strictly forced to grow even larger than the suppressed area.

### How does a fast safety gate enforce a hard physical wall?

Place a fast safety filter directly before the motors. Measure the remaining distance to the wall at every step. If the requested motor push moves the craft toward the wall too fast for that remaining distance, adjust the command by the smallest amount needed to keep the wall margin above zero.

---

## Where Safety Brakes and Feedback Loops Hit Hard Motor-Strength Limits

No controller tuning can break the sum-to-one rule or erase the mandatory error bulge. Only faster motors, shorter sensor delays, or measuring wind before it hits can widen the budget. Safety gates also fail if motors hit maximum force before braking or if the position sensor itself lies.

---

## Measured Shaking Bulge and Safety-Wall Clearance Under Control Limits

| What Was Tested | Physical Law / Baseline | Measured Result | Plain Takeaway |
| :--- | :--- | :--- | :--- |
| **Wind + Static Fractions** | Exact sum equals **1.00** at every speed | Max deviation **3.33 × 10⁻¹⁶** | Exact identity at every speed |
| **Mandatory Error Bulge** | Stable craft vs. naturally tipping craft (theory **3.142**) | Bulge jumps **0.013** to **3.0811** (peak **2.286**) | Tipping crafts pay a mandatory extra vibration tax |
| **Hard Safety Gate** | Unfiltered command crosses wall | Wall margin stays **≥ 5.11 × 10⁻⁶** | Zero wall crossings while tracking target |

---

## Five-Step Cause Chain: From Tipping Instability to Mandatory Vibration Bulge

1. *Why do wind leakage and sensor static leakage always add to 1.00?* Both disturbances enter the same feedback reading, so shrinking one fraction automatically raises the other.
2. *Why did pushing slow errors down create a 2.286 peak bulge at higher speeds?* Finite motor and sensor response time conserves total log-sensitivity area across all speeds.
3. *Why did a naturally tipping craft jump the error bulge from 0.013 to 3.0811?* Fighting inherent instability adds a fixed extra sensitivity penalty equal to pi times the tipping rate.
4. *Why did the safety gate hold wall margin at 5.11 × 10⁻⁶ or better?* Checking the distance margin before every motor command clips unsafe pushes before impact.
5. *What bottom limit does this hit?* Feedback Delay — finite reaction speed creates unbreakable tradeoffs across frequencies.

---

## Exact Disproof Test for the Speed-Shaking Tradeoff and Millisecond Safety Brake

Measure wind leakage plus static leakage across speeds, and compare total error bulge for a stable craft versus a naturally tipping craft. If the two fractions fail to sum to 1.00, or if a tipping craft avoids the extra bulge without saturating motors, this explanation is wrong.

---

## Formal Names & Pinned Sources

- **Transcript corpus:** `raw-material/youtube/transcripts/control-bootcamp/clean/` (36 lectures) and `raw-material/youtube-extended/transcripts/missing-from-initial-4/clean/` (2 recovered lectures).
- **Validated lecture briefs:** `analysis/why-ladder/cb-002-linear-systems.md`, `analysis/why-ladder/cb-005-controllability.md`, `analysis/why-ladder/cb-013-pole-placement-pendulum.md`, `analysis/why-ladder/cb-031-sensitivity-complementary-1.md`, `analysis/why-ladder/cb-032-sensitivity-complementary-2.md`, `analysis/why-ladder/cb-035-sensitivity-robustness.md`.
- **Verification scripts:** `labs/lab07_feedback_control_waterbed_limits.py`, `scripts/disproof_lab/exp_10_bode_waterbed.py`, `scripts/disproof_lab/exp_12_cbf_safety_filter.py`.

> **Paper names (optional reference):** Sensitivity (S) and Complementary Sensitivity (T), Bode Sensitivity Integral (Waterbed Effect), Unstable Poles, Control Barrier Function Quadratic Program (CBF-QP).
