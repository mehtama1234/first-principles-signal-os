# Why Hidden Chemical Buildup and Post-Run Wafer Checks Foil Naive Adjustments

> **Core Limit:** Missing or Mixed Information · **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a cold, calm batch reactor still explode, and why do post-run wafer checks foil naive adjustments?

In a semi-batch chemical reactor, a plant technician feeds reactant slowly into a vessel while holding temperature flat. If the vessel is held too cold, the reaction runs too slowly to consume the incoming feed. Temperature looks perfectly calm on the screen while unreacted chemical fuel silently piles up inside the tank. Once ignition finally begins, all that hidden stored energy releases at once and overwhelms the cooling jacket.

A similar blind spot governs semiconductor wafer chambers in etch, lithography, and polishing. Critical film thickness or feature width cannot be measured inside the sealed chamber while a wafer is being processed. The reading arrives only after the wafer finishes.

## Why Reacting to Visible Readings Alone Breaks Batch and Wafer Control

Both failures stem from the **Missing or Mixed Information** limit: the true internal state—unreacted chemical inventory in a reactor, or gradual chamber wall wear on a wafer tool—is invisible during the run.

- **False calm in batch reactors:** Watching temperature alone hides how much unburned reactant has piled up. Meanwhile, on continuous heat-making reactors operating at their unstable middle point, slowing feedback below the runaway growth rate guarantees thermal runaway.
- **Over-adjusting wafer recipes on random scatter:** When a post-run wafer reading comes back slightly off target, the natural temptation is to cancel 100% of that error on the next wafer's recipe. Because every measurement carries random scatter, reacting 100% to each single reading injects random noise straight into the next wafer and inflates overall variation rather than reducing it.

## Why Dosing Caps and Blended Inter-Run Updates Fix the Information Limit

Safe batch and wafer control treats missing live measurements directly:

- **Cap dosing to bound hidden inventory:** In semi-batch reactors, dosing rate is tied to actual heat release and mass balance—not temperature alone—so unreacted reagent never builds past what the cooling jacket can handle.
- **Blend each post-run reading with past runs:** Between discrete wafer runs, the controller updates its estimate of chamber drift by taking a small fraction of the newest error—typically a weight between 0.2 and 0.4—and combining it with the previous running estimate. A moderate blend filters out random wafer-to-wafer scatter while steadily tracking real chamber wear.
- **Estimate between physical checks:** When physical measurements are even sparser, fabs pair blended between-run updates with live chamber sensor traces to estimate wafer quality between physical checks, bounded by strict recipe clamps.

## Where This Stops Working — and How to Disprove It

A single blended update lags behind a steady straight-line ramp in chamber drift, requiring a two-step trend-tracking blend. In high-mix semiconductor fabs where different product recipes share one chamber, mixing unrelated product threads into one shared update state causes the controller to over-correct healthy runs. And if metrology arrives several wafers late, the update must account for wafers already processed in the queue.

**Disproof test:** Run a wafer-to-wafer simulation with slow chamber drift plus random measurement scatter. If correcting 100% of each single wafer's error (weight 1.0) produces lower final output variation than a blended weight between 0.2 and 0.4, then this explanation fails.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| --- | --- |
| Semi-Batch Reagent Accumulation | Hidden buildup of unreacted chemical fuel while reactor temperature still looks calm |
| Open-Loop Unstable Pole ($p > 0$) | A runaway tendency where feedback must react faster than a minimum speed floor ($\omega_c > p$) |
| Run-to-Run (R2R) EWMA Control | Updating the next wafer recipe by blending a fraction $\lambda \in (0,1]$ of the newest post-run error with the running offset estimate |
| Deming Funnel / Over-Adjustment | Inflating output scatter by chasing 100% of random run-to-run measurement noise |
| Virtual Metrology | Estimating hidden wafer thickness or feature width from live chamber sensor traces between sparse physical checks |

- **Primary Survey Source:** `research/deep-surveys/nonlinear-stability-batch-run-to-run.md`
- **Source SHA-256:** `e513b0f7d7de58376992b20ca1b2d29de6b619fc1e5591fbbd654c898450f776`
- **Inspection Scope:** `selected_sections_read` (Volumes 7, 8, 14, 19; Åström 2000; Moyne, Del Castillo & Hurwitz 2000/2018)
- **Evidence Boundary:** Blended between-run updates do not guarantee stability if the tool's response sign flips or if multi-wafer measurement delays are ignored.
