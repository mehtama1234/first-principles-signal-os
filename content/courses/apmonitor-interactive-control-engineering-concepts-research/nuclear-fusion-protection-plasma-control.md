# Why Unequal Pressure Actuators Hunt Wildly Without Scaled Gains and Hard Safety Envelopes

> **Core Limit:** Hard Physical Boundary Law · **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a single symmetric pressure controller oscillate violently when cold spray cools a vessel nine times faster than heaters warm it?

In a pressurized water nuclear reactor, primary loop pressure must stay inside a tight safety band. One vessel—the pressurizer—uses two very different tools to hold that pressure. Electric heaters boil water slowly to raise pressure, while a cold-water spray valve condenses steam roughly 9x faster to drop pressure.

If one single controller uses the exact same strength on both sides, it hits an impossible trap. Tuned to warm the vessel briskly with slow heaters, the controller is 9x too strong the instant pressure nudges upward and the cold spray opens. The spray slams pressure down, the heaters fire back, and the vessel locks into violent pressure hunting.

## Why Symmetric Assumptions Fail Against Physical Safety Boundaries

Nuclear fission and fusion systems expose two sharp sides of the **Hard Physical Boundary Law** limit:

- **Nine-to-one actuator mismatch:** Simply softening the single controller by 9x so the cold spray never oscillates leaves the electric heaters dangerously sluggish when a large steam load drops pressure.
- **Physics that helps versus physics that tips:** A pressurized water reactor core is built with helpful built-in physics: when steam demand rises and primary water cools slightly, denser water slows neutrons more cleanly and fission power rises automatically even before control rods move. By contrast, an elongated fusion plasma inside a tokamak is vertically unstable on millisecond timescales and must be shaped across 10 to 20 interacting magnetic coils without touching the vessel wall or exceeding coil current and voltage limits.

## Why Gain-Matched Split Branches and Independent Safety Layers Fix the Limit

Keeping pressure and plasma safely inside physical walls requires matching the controller to the real hardware strength and separating normal steering from last-resort protection:

- **Scale gain down by 9x on the spray branch:** Engineers measure the physical strength of the heaters and the spray separately. When the command crosses from heating to cooling, controller strength drops by roughly 9x so total loop responsiveness stays uniform on both sides. A narrow calm middle band keeps heaters and spray from fighting at the handoff.
- **Wrap fast or learned controllers inside hard protection envelopes:** Even when a simulator-trained learned controller commands magnetic coils on a real tokamak to hold complex plasma shapes—conventional, negative-triangularity, snowflake, or two-plasma droplets—it operates strictly underneath hardwired coil current, voltage, and wall-protection limits. Likewise, nuclear fission plants keep normal rod and pressure loops completely separate from independent safety-grade shutdown systems.

## Where This Stops Working — and How to Disprove It

Gain-matched split branches cannot fix a physically stuck spray valve or a failed pressure sensor, and no learned plasma controller can replace fixed, guaranteed hardware protection trips if a coil fails or the plasma moves outside its modeled range. Independent defense-in-depth safety systems remain mandatory.

**Disproof test:** Tune a single fixed-gain pressure controller so slow electric heaters recover cleanly from a pressure drop, then hand that same fixed gain to a 9x stronger cold-water spray valve. If pressure settles smoothly without hunting or oscillating when the spray opens, then this explanation fails.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| --- | --- |
| Asymmetric Split-Range Control | Scaling controller gain inversely across two unequal actuators (slow heaters vs. 9x faster cold spray) with a calm center deadband |
| Negative Moderator Temperature Coefficient | Built-in nuclear reactor physics where cooler, denser water automatically raises fission power to follow steam demand |
| Defense-in-Depth / SCRAM Protection System | Independent, hardwired safety-grade shutdown limits kept completely separate from normal regulatory control |
| Tokamak Vertical Instability | Millisecond magnetic tip tendency requiring 10 to 20 coupled coils to catch plasma before it hits the vessel wall |
| Sim-to-Real Deep RL & Control Barrier Functions (CBFs) | Learned magnetic-coil policies trained in physics simulators and wrapped inside deterministic safety-set limits |

- **Primary Survey Source:** `research/deep-surveys/nuclear-fusion-protection-plasma-control.md`
- **Source SHA-256:** `36180374c9042195a2b4fc5936f9cffd233e669ce8a1857c6778d9bfbdff4146`
- **Inspection Scope:** `selected_sections_read` (Volume 18 nuclear & fusion systems; Degrave et al. 2022; Ames et al. 2019; Åström 2000)
- **Evidence Boundary:** Simplified pressurizer split-range models do not substitute for full nuclear thermal-hydraulic licensing codes or plasma equilibrium solvers.
