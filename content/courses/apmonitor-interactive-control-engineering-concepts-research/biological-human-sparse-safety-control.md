# Why One-Way Drug Dosing Crashes When Chasing High Blood Sugar

> **Core Limit:** Few Measurements and Broken Readings · **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can an insulin pump using symmetric two-sided tuning crash blood sugar dangerously low after a meal?

An insulin pump is a one-way device. It can only push blood sugar down. Once it stops pumping at zero, it cannot pull blood sugar back up.

Each dose also takes time to absorb through tissue and keeps lowering blood sugar for hours after delivery. If a pump reacts strongly to a post-meal rise, fresh doses pile on top of earlier doses still absorbing. Once the meal finishes digesting, all that pending insulin keeps pulling blood sugar down into a dangerous low.

## Why Treating High and Low Blood Sugar Equally Breaks Safety

A standard symmetric rule penalizes being 40 mg/dL above target the exact same way it penalizes being 40 mg/dL below target. In a human body, those two errors do not carry equal danger. A 40 mg/dL drop below target can become life-threatening right away, while a 40 mg/dL rise above target is far less acute.

This danger gets worse because no two people respond to the same dose in the same way. In automated anesthesia and insulin delivery, individual drug sensitivity and clearance vary by 2x to 3x across real patients. A pump built around an average textbook patient starts with almost no readings from the specific person connected to it. When an aggressive symmetric rule sees blood sugar stay high during the absorption delay, it keeps stacking doses as if nothing happened.

## Why Counting Pending Doses and Guarding the Low Floor Fixes the Limit

Safe medical dosing changes three things at once:

- **Count pending doses in tissue:** The controller tracks how much already-infused insulin is still absorbing so it stops adding fresh doses when enough drug is already on the way.
- **Weight the low floor much more heavily:** The controller penalizes drops toward low blood sugar far more sharply than rises above target, and pauses delivery early when predicted blood sugar heads toward the low boundary.
- **Start gently and adapt from live readings:** Because individual sensitivity can differ by 2x to 3x at startup, the controller starts conservatively from the population average and adjusts smoothly as measurements from that specific person arrive.

This directly addresses the **Few Measurements and Broken Readings** limit at startup. Without readings for the individual patient, the controller cannot safely gamble on aggressive two-sided swings when the actuator has no reverse gear.

## Where This Stops Working — and How to Disprove It

Counting pending doses and guarding the low floor still has a hard boundary. Unannounced intense exercise can burn blood sugar rapidly, and a sensor dropout can blind the controller to a sudden drop. In those cases, pausing the pump at zero is not enough; rescue carbohydrates or manual safety action are still required.

**Disproof test:** Take a patient who is 2x more sensitive to insulin than the average model and run a post-meal test. If a standard symmetric rule that ignores pending insulin avoids low-blood-sugar crashes just as cleanly as a controller that counts pending doses and weights the low floor heavily, then this explanation fails.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| --- | --- |
| Insulin-on-Board (IOB) | Tracking how much already-infused insulin is still absorbing in tissue so fresh doses do not stack |
| One-Sided Actuation | A pump that can only push blood sugar down and stops at zero with no reverse gear |
| Asymmetric Clinical Risk Cost | Penalizing dangerous low blood sugar far more heavily than equally sized high blood sugar |
| Population PK/PD Model Mismatch | The 2x to 3x gap in drug sensitivity and clearance between an average population model and an individual patient |
| Closed-Loop Anesthesia / BIS Monitoring | Adjusting anesthetic infusion from live patient depth-of-anesthesia readings instead of relying only on a population formula |
| Control Barrier Function (CBF) | A hard predictive safety boundary that pauses or limits dosing before blood sugar crosses a dangerous floor |

- **Primary Survey Source:** `research/deep-surveys/biological-human-sparse-safety-control.md`
- **Source SHA-256:** `09d794f3e1d0aaf0bbad0ad273bf5db4909c041acfec9330b856e8a8fff364e0`
- **Inspection Scope:** `selected_sections_read` (Volume 19 biological & human performance control, Åström 2000, Ames et al. 2019, Beal et al. 2018)
- **Evidence Boundary:** Simplified glucose-insulin models are educational control demonstrations and do not constitute clinical dosing advice or cleared medical algorithms.
