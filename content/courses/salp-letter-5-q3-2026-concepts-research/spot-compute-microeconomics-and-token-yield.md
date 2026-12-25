# Chip Rental Prices Follow Replacement Cost Until Physical Power and Memory Hit a Hard Wall

> **Core Limit:** Hard Physical Boundary Law · **Course:** `salp-letter-5-q3-2026-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can one computing chip produce huge labor value while its hourly rental price still collapses?

A single high-end computing chip draws about 1 kilowatt of electricity. During the early chatbot wave it earned \$1 to \$2 per hour; as an automated junior worker it can yield \$5 to \$10 per hour; and if it replaces skilled human work, that single chip-hour can create \$100 or more per hour in real economic value.

Yet creating \$100 per hour of value does not mean the chip's owner can charge \$100 per hour in rent. Between 2023 and mid-2025, real spot rental prices for leading older chips dropped from over \$4.70 per hour down to \$1 to \$2 per hour—before rebounding about 40% to roughly \$2.39 per hour in May 2026, still below a roughly \$2.85 per hour four-year break-even rate—even as total demand surged and per-word serving costs fell roughly 1,000 times over three years.

The reason is competitive replacement. Whenever cloud providers can buy newer chip generations that deliver 3 to 5 times more output per watt, competition pushes raw rental prices for older chips down toward the cost of replacing them.

## Why Confusing Labor Value Created with Hardware Rental Price Breaks

Treating the dollar value of automated work as the guaranteed rental price of commodity chips ignores two economic forces:

- **Fast hardware upgrades cap older rents:** Unlike buried fiber cables that last decades, computing chips lose value in 2 to 4 years because newer silicon produces far more work per watt. If supply expands alongside demand, the extra economic surplus flows away from hardware landlords and into the hands of model owners and end customers.
- **Volume growth does not guarantee hourly price growth:** Cheaper per-word serving costs expand total computing volume dramatically, yet the hourly rental price only climbs if physical supply cannot keep pace with that surging volume.

## Why Locating the Tightest Physical Supply Wall Fixes the Root Limit

This pricing split bottoms out in a **hard physical boundary law**: hourly rental rates are bounded above by the marginal value of human labor replaced and pushed down toward new-chip replacement cost—except when an unyielding physical supply wall caps total capacity.

Tracking where capacity is truly stuck reveals who captures the surplus:

- **Elastic chip supply clears near replacement cost:** When rival providers can order and install more chips faster than demand grows, spot rents stay near \$1 to \$3 per hour regardless of how valuable the software running on them is.
- **Inelastic physical walls push rent toward labor value:** If usable automated work grows roughly 10 times per year while installed computing power grows only 2 times per year—blocked by electric grid connections, stacked memory wafers, and specialized chip packaging (with US data-center vacancy down to 1% to 1.6% and roughly 92% of under-construction capacity pre-committed)—scarcity rations each scarce kilowatt upward toward the buyer's full willingness to pay.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** If the strongest automated models stay strictly private and capacity-capped inside two or three frontier labs, those labs capture the \$100-per-hour surplus through direct software pricing even while third-party raw chip rentals stay cheap.

**How to disprove it:** Simulate a competitive computing market with a \$100-per-hour marginal labor value ceiling and 5x yearly demand growth under two supply regimes: (a) elastic supply growing 6x per year versus (b) an inelastic power-and-memory supply wall growing 1.8x per year. If the clearing rental price did not stay near replacement cost under elastic supply while surging toward marginal labor value under the inelastic supply wall, this explanation would be proved wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **Ricardian Scarcity Rent vs. Replacement Cost** | High rent earned behind an inelastic supply wall versus competitive hardware rental rates |
| **Jevons Paradox in AI Inference** | 1,000x cheaper per-token costs expanding total workload volume so aggregate demand keeps climbing |
| **Marginal Labor Value Yield (`$/kW-hr`)** | Dollar value of automated knowledge work generated per kilowatt-hour of compute |
| **Hardware Technological Depreciation** | Newer chip generations (e.g., Blackwell/Rubin) lowering cost per watt and capping older H100 spot rents |

- **Primary Source:** `salp-letter-5-q3-2026-concepts-research/research/deep-surveys/spot-compute-microeconomics-and-token-yield.md`
- **Source SHA-256:** `a66ead1faab226f9072536e6460c7b4ba7c4cd663e4c80524a2f00c12bac5a31`
- **Inspection Scope:** `complete_source_read`
