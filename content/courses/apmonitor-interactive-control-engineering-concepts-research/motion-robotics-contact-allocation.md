# Deep Survey: Motion Control, Robotics & Autonomous Systems — Tracking, Disturbance Rejection & Control Allocation

> **Core Limit:** Waiting and Moving Data  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a lane-keeping steering gain that rides smoothly at slow speed weave violently on the highway?

A small wheel turn swings a car's heading much faster at highway speed than in a parking lot, making a fixed gain weave violently. Dividing lane error by forward speed keeps steering calm across speeds, while payload and wind observers catch gusts early. When a vehicle has extra thrusters, an allocator lets healthy motors share the load if one hits its limit.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Autonomous vehicles normalize lateral steering gain by forward speed (Stanley law), pair payload feedforward with wind disturbance observers, and separate outer motion control from constrained inner control allocation.

**Why that mechanism works:** Dividing cross-track gain by forward speed cancels kinematic yaw-rate growth with speed, while control allocation redistributes force/torque across redundant actuators when one saturates or fails.

**Why this hits a hard limit (Waiting and Moving Data):** Respects waiting_or_movement limits of vehicle inertia, steering kinematics, and individual rotor/thruster saturation.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a fixed-gain lateral steering controller stays equally damped across a 5x increase in road speed (5 m/s to 25 m/s) as a speed-normalized Stanley controller, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Stanley Path-Following Law** | dividing lane offset by forward speed inside an arctan steering rule so highway driving stays calm |
| **Disturbance Observer (Wind Estimator)** | comparing expected motion against measured motion to infer and cancel hidden wind gusts |
| **Over-Actuated Control Allocation** | splitting desired force and torque across extra motors while obeying each motor's limit |
| **Kinematic Bicycle Model** | a geometric rolling-wheel approximation linking steering angle and speed to turn rate |

- **Original Course Title:** Deep Survey: Motion Control, Robotics & Autonomous Systems — Tracking, Disturbance Rejection & Control Allocation
- **Pinned Primary Source:** `research/deep-surveys/motion-robotics-contact-allocation.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab16_motion_robotics_contact_allocation.py`
