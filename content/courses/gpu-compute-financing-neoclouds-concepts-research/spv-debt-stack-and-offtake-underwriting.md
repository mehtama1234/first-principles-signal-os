# Why One Company Can Borrow Cheaply Inside a Legal Fence While Its Parent Bonds Pay Steep Rates

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `gpu-compute-financing-neoclouds-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does a Lender Charge a Low Interest Rate on One Fenced-Off Server Loan While Charging High Rates to the Exact Same Parent Company?

A lender charges a low interest rate only when a creditworthy buyer signs a binding multi-year payment promise and places both the servers and those customer payments inside a separate legal box. That box keeps the buyer's checks away from the parent company's other creditors. Meanwhile, parent-level bondholders sit outside the box and absorb every leftover risk—construction slips, uncontracted racks, and refinancing walls—so they demand far higher yields.

## Why Lending Against Bare Servers Without Contracted Cash Flows Breaks Down

A single eight-chip server costs \$200,000 to \$400,000 for the 2022 generation and roughly \$600,000 for the 2025 generation, while a 576-chip training cluster runs \$35 million to \$36 million. Cloud giants pay for these fleets from internal cash flow (Microsoft \$80 billion, Amazon \$100 billion, Google \$75 billion in 2025 AI spending), whereas independent cloud firms must raise outside debt.

Institutional lenders refuse to lend cheaply against uncontracted servers because debt has a one-sided payoff: equity holders capture five-to-ten-times upside if spot demand booms, while lenders are capped at 7 to 15 percent annual interest yet face 100 percent loss if spot prices crash. Without a signed multi-year customer contract, a new cloud firm typically must hold roughly 150 percent of equipment value in cash or funding and put up 50 to 60 percent upfront equity. Even with a signed contract, six specific legal traps can break debt repayment:
- **Offset disputes:** Without a no-offset clause, a customer can withhold monthly payments over a technical billing argument and starve the loan.
- **Hardware-specific outage pauses:** Some customer contracts stop billing on broken servers after consecutive failed days, whereas irrevocable finance leases require rent even if chips break or age.
- **Sustained-outage cancellation:** Repeated uptime failures (such as six consecutive months in one public 36-month, \$34.3 million contract) can trigger cancellation and a refund demand.
- **One-sided breach remedies:** Customer default accelerates 100 percent of remaining fees after a 30-to-45-day cure window, whereas seller delivery failure lets the customer walk away with unused prepaid deposits—leaving the lender holding idle servers.
- **Liability and disaster clauses:** Standard caps run six months of fees for general claims and twelve months for data breaches (uncapped for gross negligence), while weak disaster clauses that excuse customer payment during grid or export outages expose debt service.

## Why Ring-Fenced Single-Purpose Vehicles and Audited Customer Promises Fix the Root Limit

Between 2023 and late 2026, server debt matured from bespoke high-yield loans (the base interbank rate plus 8.50 percentage points on CoreWeave's 2023 facility) to rated investment-grade delayed-draw loans (the base interbank rate plus 2.25 percentage points, or roughly 5.9 percent fixed, on CoreWeave's March 2026 \$8.5 billion facility; 6.78 percent fixed on Lambda's \$1.0 billion deal; the base rate plus 2.50 percentage points on Nebius's \$775 million facility) and SpaceX's \$29.6 billion five-year irrevocable finance lease.

That 6.25-percentage-point drop in borrowing spread happened because lenders split every deal into a master legal agreement plus cluster-specific order forms (locking exact chip counts, network gear, fixed monthly rates, 20 to 30 percent upfront deposits, or letters of credit such as \$140 million on a \$1.25 billion contract), then fenced the hardware and customer receivables inside a separate bankruptcy-remote company. Senior lenders get paid directly from the strong buyer's fixed payments before the parent company touches a dollar. For cloud firms whose buyers will only sign nine-month contracts, short-term loans pair nine months of fixed customer payments with nine months of A-rated resale-floor insurance (plus up to 12 months of missed-payment default cover). Still, 174 mid-sized cloud firms (11 to 200 staff, \$10 million to \$99 million raised) sit in a "missing middle" too small for rated syndications and rely on boutique credit funds, infrastructure funds, or equipment leases requiring roughly 20 percent down.

This explains the stark split at CoreWeave in 2026: its fenced-off senior vehicle priced at the base interbank rate plus 2.25 percentage points in March 2026, yet unsecured parent bonds traded at a 14.04 percent median yield (roughly 9.3 percentage points over Treasuries) on October 29, 2026 despite a \$104 billion backlog. Because the crown-jewel customer contracts are pledged inside fenced vehicles, parent creditors sit behind every senior box and absorb construction delays, customer concentration (Microsoft was 67 percent of 2025 revenue), and refinancing risk.

This bottoms out in **Wrong Score vs. Real Goal**: fenced vehicles and signed customer contracts act as legal proxies for riskless cash flow, yet fast-growing cloud firms still have incentives to accept tight delivery cutoffs, thin parent equity cushions, and concentrated buyers—leaving parent creditors and junior lenders exposed the moment execution slips.

## Where This Stops Working — and How to Disprove It

Ring-fencing protects senior lenders only when the customer stays creditworthy, servers hit delivery milestones inside the contract's cure window, and heavy buyer concentration does not force a broad renegotiation. If a builder misses the outside delivery deadline, the customer can cancel its payment promise and collapse a low-rate contract loan straight back into rapidly depreciating bare-metal risk.

To disprove this explanation, compare borrowing spreads on fenced server loans backed by investment-grade fixed customer contracts against uncontracted bare-metal loans and unsecured parent bonds from the exact same borrower. If fenced spreads do not drop sharply below bare-metal spreads, or if parent bond yields fall to match fenced senior spreads without adding new unencumbered collateral, the ring-fencing and subordination explanation is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Special Purpose Vehicle (SPV) | A separate bankruptcy-remote legal shell holding one cluster's hardware and contracted customer payments |
| Compute Offtake Agreement (MSA + Order Form) | A binding multi-year customer commitment split into general legal rules and per-cluster payment schedules |
| Structural Subordination | Placing parent-level bondholders behind fenced senior SPV lenders in the claim line |
| UCC § 2A-407 Hell-or-High-Water Lease vs. Hardware SLA | Irrevocable rent owed regardless of hardware faults versus a service contract that pauses billing on broken nodes |
| No-Offset & Material Adverse Change (MAC) Clauses | Rules requiring customers to pay during disputes versus clauses letting sustained SLA failures trigger contract termination |
| Delayed-Draw Term Loan (DDTL) & Equipment ABS | Rated bank/credit facilities drawn as servers ship, or securitized pools blending 15%–20% GPU collateral with other equipment |

- **Verified Upstream Survey:** `gpu-compute-financing-neoclouds-concepts-research/research/deep-surveys/spv-debt-stack-and-offtake-underwriting.md`
- **Pinned Source SHA-256:** `0fc0bff38fea63ff1f898ef391f641791a8bd92670aafdbc1d6d9ce40b8d9ba0`
- **Upstream MML Packet:** `gpu-compute-financing-neoclouds-concepts-research/mml/spv-debt-stack-and-offtake-underwriting.json`
- **Evidence Boundary:** Observed spread compression from SOFR+850 bps in 2023 to SOFR+225 bps in March 2026 reflects 2023–2026 hyperscaler demand and does not prove that fenced vehicles will hold investment-grade ratings through a broad AI capital-spending downturn.
