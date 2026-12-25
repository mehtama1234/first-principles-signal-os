# Why Fixed Steering Rules Weave on the Highway and Extra Motors Must Share Load

> **Core Limit:** Waiting and Moving Data · **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a lane-keeping steering gain that rides smoothly at slow speed weave violently on the highway?

On a rolling four-wheeled vehicle, a given front-wheel steering angle turns the car's heading at a rate proportional to forward road speed. At parking-lot speed, turning the wheel a few degrees nudges the car gently back toward the lane center. At highway speed, that exact same wheel angle whips the car's heading sideways much faster.

If a lane-keeping controller uses a fixed steering gain per meter of lane error, speeding up by 5x—from 5 m/s to 25 m/s—multiplies the steering sensitivity by 5x. The car overshoots the centerline, yanks back the other way, and begins weaving violently from side to side.

## Why Fixed Gains and Unallocated Motors Break Moving Vehicles

Rigid bodies moving through physical space face hard **Waiting and Moving Data** limits set by inertia, momentum, steering speed, and individual motor thrust limits:

- **Speed-multiplied turning:** Simply capping the maximum wheel angle on the highway does not prevent weaving; it only clips the swing after instability has already started.
- **Sudden mass and wind jumps:** A passenger multirotor drone picks up a different payload weight at every rooftop and flies straight into crosswind gusts between tall buildings. Waiting for slow error accumulation to fight a new payload or sudden gust lets the drone sag or drift off course.
- **Unplanned motor limits:** Multi-rotor drones, satellites with redundant thrusters or reaction wheels, and marine vessels have more actuators than controlled motion directions. If one rotor or thruster hits its physical thrust ceiling without a coordinated handoff, the remaining motors pull unevenly and twist the vehicle in unwanted roll or yaw.

## Why Speed-Scaled Steering, Wind Estimation, and Load Sharing Fix the Limit

Three modular mechanisms keep physical motion steady across speeds, gusts, and motor limits:

- **Divide lane error by forward speed:** A speed-scaled steering law aligns the car with the road heading and adds a smooth curved correction proportional to lane offset divided by forward speed (plus a small low-speed floor). Dividing by speed cancels the geometric speed multiplier by construction and keeps lane damping steady from parking lot to highway.
- **Measure payload and estimate wind early:** Adding payload-weight feedforward immediately re-centers hover thrust, while comparing expected motion against measured motion estimates sustained crosswind gusts and cancels them far faster than slow error buildup.
- **Separate motion goals from motor load sharing:** An outer motion controller asks for a total desired force and torque. A separate inner allocator distributes that total across all available motors while minimizing energy or wear and honoring every individual motor's upper and lower thrust limits. If one motor weakens or saturates, healthy motors immediately share the load without rewriting the outer guidance rule.

## Where This Stops Working — and How to Disprove It

Speed-scaled rolling-wheel steering assumes tires grip the road without sliding. At very high speeds or on icy surfaces where lateral acceleration exceeds tire friction, tires slip and the vehicle drifts; dynamic tire models and stability brakes become mandatory. Similarly, motor load sharing cannot rescue a vehicle if total combined healthy thrust drops below vehicle weight.

**Disproof test:** Run a lane-keeping vehicle across a 5x increase in road speed from 5 m/s to 25 m/s. If a fixed-gain steering rule stays just as calmly damped across the full speed range as a speed-normalized steering law—without weaving—then this explanation fails.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| --- | --- |
| Stanley Path-Following Law ($\delta = \psi_e + \arctan(k e / (v + v_0))$) | Steering rule that divides lane offset by forward speed inside a smooth curved saturation so highway driving stays calm |
| Kinematic Bicycle Model ($\dot{\psi} = (v/L)\tan\delta$) | Rolling-wheel geometric relation showing that turn rate grows directly with forward speed |
| Disturbance Observer (Wind Estimator) | Comparing expected vehicle acceleration against measured motion to infer and cancel hidden wind gusts |
| Over-Actuated Control Allocation ($\min_u \|u\|_W^2$ s.t. $Bu = \tau_d$) | Splitting desired total force and torque across redundant motors while obeying each motor's physical limits |
| Control Barrier Function (CBF) / Safety Filter | Hard safety layer keeping vehicle motion inside obstacle-free and friction-safe envelopes |

- **Primary Survey Source:** `research/deep-surveys/motion-robotics-contact-allocation.md`
- **Source SHA-256:** `2950f7ef6d63b19fa08a64e4fa10b3570b8d2fdb648f32836f305a90921f5598`
- **Inspection Scope:** `selected_sections_read` (Volume 20 motion control, robotics & autonomous systems; Ames et al. 2019; Coulson et al. 2019; Beal et al. 2018)
- **Evidence Boundary:** Rolling-wheel kinematic steering models do not capture tire-slip saturation on ice or flexible rotor-blade effects in severe turbulence.
