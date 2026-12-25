# Why a Chipmaker's Promise to Rent Unsold Servers Still Fails to Protect Used Resale Prices

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `gpu-compute-financing-neoclouds-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can a Supplier's Promise to Buy Unused Hours Still Leave Lenders Exposed to Falling Used-Server Prices?

A chipmaker may promise to rent unsold cloud hours, and a property insurance contract may cover fire or water leaks, yet neither agreement puts a cash floor under what used servers sell for in year four. Worse, the chipmaker's own business depends on the exact same AI spending boom—so when demand slows, borrower cash flow, used hardware prices, and supplier strength all weaken at the same time.

## Why Treating Vendor Support or Property Insurance as a Principal Guarantee Breaks Down

A common shortcut in 2026 credit markets assumes that "chipmaker-backed" means a multi-trillion-dollar balance sheet guarantees the loan or the servers' future resale value. Public corporate filings through October 2026 show that NVIDIA backs AI infrastructure across three major signed dollar buckets—and zero signed agreements guarantee used server resale prices:
- **Unsold capacity backstops (\$36 billion in commitments, typically six-year terms):** For example, a \$6.3 billion commitment to CoreWeave running through April 13, 2032, under which NVIDIA buys cloud capacity the cloud firm cannot sell to outside buyers (and the firm can reclaim it to sell at higher rates while sharing revenue). This supports monthly operating cash flow during the term, not used-server liquidation value at default.
- **Data-center rent guarantees (\$3.5 billion maximum):** Covers select cloud firms' building rent to facility landlords—zero payout for falling chip prices.
- **Ohio campus real-estate lease guarantees (capped at \$105 billion across roughly 4.25 gigawatts):** If the tenant defaults on campus rent, NVIDIA covers the shortfall on real-estate lease and power value—explicitly excluding the computing servers inside.

Physical insurance leaves equally dangerous gaps. A data center's building insurance covers only the building shell, never tenant servers. Every financed cluster therefore needs four separate layers, each with sharp exclusions:
1. **All-risk computer property coverage:** Covers physical perils such as fire, burst cooling pipes, sprinkler discharge, power surges, and theft, yet many insurers still place AI clusters on unregulated surplus-lines paper (with no state guaranty fund and roughly 3 percent state tax in California) under a crypto-mining class. Buying depreciated cash-value coverage instead of full replacement cost can slash a \$400,000 two-year-old server to \$150,000, and falling below an 80 percent replacement-value threshold during a memory price spike cuts every partial claim proportionally. Unscheduled switches, cables, or drives are completely uninsured. Internal electrical breakdown and terrorism require separate riders (certified terrorism cover adds roughly 4 percent), and catastrophe deductibles on a \$36 million cluster run 2 to 5 percent (\$720,000 to \$1.8 million out of pocket) for Florida windstorms and 10 to 15 percent (\$3.6 million to \$5.4 million) for California earthquakes.
2. **Transit coverage:** Property cover starts only when racks arrive at the building. Per day, shipping risk on trucks and loading docks is four to six times higher than building risk, often costing roughly half of a full year's property premium for one move.
3. **Maker warranty:** Covers factory defects only for one to three years, with standard replacements taking seven to fourteen business days.
4. **Resale-floor insurance:** The only contract that pays when market prices fall at a covered trigger date—distinct from vendor buyback promises that depend on the vendor staying solvent.

## Why Mapping Each Contract to Its Exact Trigger Event Fixes the Root Limit

Credit teams fix this confusion by separating cash-flow support, physical damage cover, and independent resale-floor insurance into separate underwriting lines—and by refusing to count a vendor capacity promise toward liquidation value.

That separation directly confronts circular financing and wrong-way risk. International Monetary Fund warnings in late 2026 flagged deals where the same dominant chipmaker acts at once as hardware seller, equity investor, and capacity backstop—recycling capital into demand for its own chips. Meanwhile, Moody's warned in October 2026 of a concentrated 2027–2029 wall of maturing private-credit debt. Because a chipmaker's core business is shipping faster next-generation chips every 18 to 24 months, its strongest commercial incentive directly pushes down the resale price of the older chips it helped finance. Counting a pledged capacity backstop only toward monthly debt-service coverage, while buying independent, A-rated, reinsured resale-floor coverage for liquidation value, moves tail risk outside the semiconductor cycle.

This bottoms out in **Wrong Score vs. Real Goal**: a dominant chipmaker's goal is selling new-generation silicon, not propping up older used hardware. Treating vendor rent promises or fire insurance as a stand-in for independent resale protection leaves lenders exposed to correlated wrong-way loss across the exact same spending downturn.

## Where This Stops Working — and How to Disprove It

Wrong-way vendor risk is broken when an independent, A-rated third-party insurer with diversified capital outside the AI hardware supply chain writes an unconditional resale-floor contract—with no hidden clause voiding coverage if public chip prices crash—and when the borrower maintains strict equipment schedules and eligible-sale rules.

To disprove this explanation, inspect NVIDIA's public filings through October 2026 (including its August 2026 quarterly report and September 2025 capacity filing) alongside standard computer property policies. If signed vendor capacity backstops legally obligate the chipmaker to buy back used year-four servers at fixed cash prices regardless of market downturns, the claim that vendor backstops leave resale risk uncovered is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Unsold Capacity Backstop vs. Residual Value Insurance (RVI) | A chipmaker's promise to rent unused cloud hours versus an independent contractual cash floor on used-server resale value |
| All-Risk EDP / Inland Marine Insurance | Physical server coverage (replacement cost vs. ACV, 80% coinsurance, TRIA rider, catastrophe deductibles) that pays nothing for market price drops |
| Transit (Shipper's Interest) & FOB Origin vs. Destination | Shipment insurance covering the 4–6x daily loading-dock and freight risk before racks reach the data center |
| Circular Financing & Wrong-Way Credit Risk | Linked exposure where the chip seller is also investor and backstop, weakening in the exact same downturn as the borrower |
| PORTS Campus Residual Value Guaranty & Lease Guarantees | NVIDIA's SEC-filed real-estate and power-lease guarantees (\$105B campus cap; \$3.5B rent cap) that explicitly exclude GPU hardware |

- **Verified Upstream Survey:** `gpu-compute-financing-neoclouds-concepts-research/research/deep-surveys/nvidia-backstops-and-circular-financing.md`
- **Pinned Source SHA-256:** `ad232f94a691ea0fde30eec0b5feba5a9195b5285eadce54c73bc417ade35564`
- **Upstream MML Packet:** `gpu-compute-financing-neoclouds-concepts-research/mml/nvidia-backstops-and-circular-financing.json`
- **Evidence Boundary:** Public filings through October 2026 document zero signed used-server resale guarantees, though they do not rule out future insurer-backed programs if early talks reported in September 2026 close.
