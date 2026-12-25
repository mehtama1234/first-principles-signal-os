# Why a Power Delay or Building Rule Can Sink a Funded Server Deal Before It Earns a Dollar

> **Core Limit:** Waiting and Moving Data · **Course:** `gpu-compute-financing-neoclouds-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Waiting on Building Power Break a Fully Funded Server Project Before Customers Ever Log In?

A server owner inside a shared data center sits there as a revocable guest, not a protected real-estate tenant, while waiting in a strict single-file line for power and cooling. Every week that line stalls, loan interest and building standby fees burn cash while the racks earn zero revenue. If that wait crosses the customer's outside delivery date, the buyer can walk away without penalty.

## Why Treating Data-Center Hosting Like a Normal Lease Breaks Down

Financial models often treat data-center hosting as a routine commercial lease. Standard U.S. data-center hosting agreements explicitly state the opposite: there is no landlord-tenant relationship. The building grants a revocable services pass, leaving the server owner with none of the legal protections a normal tenant has.

Under standard hosting terms, the building owner can enter the server cage at any time, move racks on five calendar days' notice or even zero notice, and cut power or change access codes upon missed payment without going through a court eviction. Even worse, many agreements grant the building a legal security claim over the servers inside. Upon a missed bill, the building can cut power, move the servers seven days later, and sell them fourteen days after that—roughly three weeks from default to liquidation. The harshest clauses let the building keep 100 percent of the sale proceeds, meaning a building owed \$900,000 in unpaid fees could sell a \$25 million cluster and keep the surplus unless that clause is removed before signing.

Power billing and liability caps stack more risk on top. Power makes up roughly 55 percent of the monthly hosting bill for dense AI racks pulling 40 to 120 kilowatts or more. Standard contracts bake in annual fee hikes such as inflation plus 2 percent, pass through utility rate jumps immediately (a 10 percent jump on a 2 megawatt site at \$150 per kilowatt per month adds \$30,000 a month, or \$360,000 a year), and meter power every five minutes. If usage spikes more than 10 percent above the committed level in one month, an upward-only ratchet locks the higher bill in permanently. Meanwhile, dual backup feeds cannot be loaded past 80 percent of either feed's rating, or the building's outage responsibility disappears. If the building's negligence destroys \$25 million in servers, standard contracts cap total building liability at the prior three months of fees—just \$900,000 on a \$300,000 monthly bill—and bar the server owner's insurer from suing the building.

Finally, turning a cluster on is a strict serial chain: utility substation and switchgear first, then liquid-cooling fit-out, then eight weeks to three months of server delivery, then cabling and burn-in testing, and only then customer acceptance. Early termination accelerates 100 percent of remaining monthly fees (\$300,000 a month times 18 months equals \$5.4 million due at once), and missing a 30-to-60-day cancellation window auto-renews a 36-month contract for another full 36 months.

## Why Auditing the Serial Power Chain and Tri-Party Access Terms Fixes the Root Limit

Lenders and server owners fix this failure by auditing the exact utility energization schedule and executing a three-party building access agreement before signing the hosting contract or releasing loan funds.

That change directly targets the two mechanisms that kill projects during setup. First, mapping every serial step before drawing debt exposes whether a 45-to-60-day substation or cooling slip will burn millions in negative interest carry (on 20 to 30 percent upfront hardware deposits) and breach the buyer's delivery cutoff. Second, a signed landlord waiver before funding strips out the building's seizure claim, requires two days' default notice to the lender, lets the lender cure missed payments or step in with a named backup manager, guarantees a 90-to-120-day removal window at daily rent, caps power escalators, removes permanent upward ratchets, requires return of any foreclosure surplus, and shortens auto-renewal notice to 14 days.

This bottoms out in **Waiting and Moving Data**: physical substation energization, high-density liquid-cooling retrofits, and serial burn-in testing impose rigid waiting times that cannot be compressed after servers ship. Combined with revocable guest status and rapid seizure clauses, physical waiting directly turns funded deals into negative-carry defaults.

## Where This Stops Working — and How to Disprove It

Schedule risk drops sharply when a server owner deploys into a pre-energized turnkey building that already has active liquid cooling and a signed three-party lender access agreement in place. Those ready-to-run sites remove the substation wait, though they normally charge higher monthly hosting fees.

To disprove this explanation, compare funded AI cluster projects whose utility substation delays exceeded the customer's contract cure window against projects delivered on schedule. If delayed projects neither burn uncompensated negative interest carry nor lose customer contracts at the delivery cutoff, the claim that serial physical waiting times drive pre-revenue failure is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Colocation Master Service Agreement (MSA) & Services License | A revocable guest pass to host servers in a data center, explicitly disclaiming real-property tenant protections |
| Ready-for-Service (RFS) Critical Path | The strict serial line of substation power, liquid-cooling fit-out, server delivery, burn-in, and customer acceptance before billing starts |
| Power Ratchet & 80% A/B Redundant Feed Limit | A clause that permanently raises the minimum power bill after a 5-minute usage spike, plus the 80% ceiling on each backup power feed |
| SLA Credit & 3-Month Liability Cap | Narrow downtime fee credits capped at one month's circuit bill and a 3-month total damage ceiling against multi-million-dollar server losses |
| UCC Article 9 Colocation Lien | A security claim letting a data center lock out, move, and auction unpaid servers in roughly three weeks |
| Collateral Access Agreement (Landlord Waiver / Step-In Rights) | A pre-signed three-party contract waiving the building's lien and giving lenders notice, cure, step-in, and 90–120 day removal rights |

- **Verified Upstream Survey:** `gpu-compute-financing-neoclouds-concepts-research/research/deep-surveys/colocation-power-and-deployment-schedule-risk.md`
- **Pinned Source SHA-256:** `047d045385a6428975ed14a77d85ee628db2530cd47e68f03f9df58ad34e0f33`
- **Upstream MML Packet:** `gpu-compute-financing-neoclouds-concepts-research/mml/colocation-power-and-deployment-schedule-risk.json`
- **Evidence Boundary:** Private U.S. hosting contract reviews and March 2026 litigation alerts prove that buildings hold these legal relocation and seizure rights absent lender amendments; they do not prove every building operator will exercise them in every dispute.
