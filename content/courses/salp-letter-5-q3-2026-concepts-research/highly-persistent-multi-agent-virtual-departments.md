# Long Chains of Automated Agents Compound Mistakes Unless Every Handoff Has an Automated Check

> **Core Limit:** Feedback and Delay · **Course:** `salp-letter-5-q3-2026-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why do a hundred automated workers compound mistakes faster than one careful worker unless every handoff is checked?

When dozens of automated software agents pass work down a long chain, even a tiny 5% mistake rate at each handoff multiplies fast. After 20 unchecked handoffs, a 95% per-step success rate drops to 35.8% overall. After 50 handoffs, overall success collapses to 7.7%.

Worse, automated agents do not just make independent slips. When manager and worker agents review each other's messages in chat loops without outside ground truth, they echo each other's fluent mistakes into confident false agreement.

Software coding and formal math escape this trap because code checkers, automated tests, and proof checkers catch mistakes right at each handoff. Outside those checkable fields, long multi-agent chains quietly drift into compounding rework.

## Why Chaining More Agents Without Hard Checks Breaks

Adding more specialized agents under manager agents looks promising on paper, yet empirical studies catalog 14 distinct failure modes across three buckets: unclear task instructions, agents drifting out of step with each other, and missing verification.

Without an outside check at each step, every handoff carries forward any earlier slip. A manager agent built on the same underlying model shares the same blind spots as the worker agent. Instead of catching a subtle mistake, the manager accepts it and passes corrupted context to the next worker. As a result, a large team of unchecked agents frequently finishes with worse final results than a single careful model working alone.

## Why Placing an Automated Verification Gate at Every Handoff Fixes the Root Limit

This failure bottoms out in **feedback and delay**: when real error signals arrive only at the very end of a weeks-long chain, small slips have already multiplied exponentially and corrupted downstream decisions.

Inserting a fast, repeatable rule-based check at every handoff changes the math completely:

- **Reset the error rate locally:** In software engineering and formal math, a code checker, unit test, or proof checker tests each output immediately. Catching 90% to 95% of local mistakes and triggering an immediate local retry stops exponential decay before corrupted work enters the next agent's context, lifting overall reliability back above 90%.
- **Break false-agreement loops with external ground truth:** Because a code checker or test suite does not share the agents' language blind spots, it rejects fluent hallucinations on the spot.
- **Keep uncheckable chains short:** In fields like corporate strategy or ambiguous legal negotiation where no machine check exists, keeping handoff chains short and placing human review gates at critical junctions prevents silent drift.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Automated handoff gates solve checkable coding, math, and structured data workflows, yet they do not automatically invent objective checks for ambiguous human judgment tasks. Conversely, if single-step accuracy reached 99.9% or higher, or if subtasks ran completely in parallel with zero handoffs between agents, compounding handoff decay would vanish.

**How to disprove it:** Simulate a 25-handoff multi-agent workflow with 94% accuracy per handoff, comparing (a) unverified chaining against (b) a local automated gate that catches 90% of local mistakes and allows 1 retry per handoff. If unverified chaining kept high overall reliability across 25 handoffs without local error correction, this explanation would be proved wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **Highly Persistent Multi-Agent (HPMA) Systems** | Large teams of automated agents working over days or weeks under manager agents |
| **Multi-Agent Error Cascades & False Consensus (arXiv:2603.04474)** | Small mistakes multiplying across handoffs while agents echo each other into false agreement |
| **MAST 14-Mode Failure Taxonomy (arXiv:2503.13657)** | Catalog of 14 multi-agent failures across unclear specs, misalignment, and missing checks |
| **Error-Correcting Verification Repeater** | An automated local test and retry gate that resets error decay at every handoff |

- **Primary Source:** `salp-letter-5-q3-2026-concepts-research/research/deep-surveys/highly-persistent-multi-agent-virtual-departments.md`
- **Source SHA-256:** `375b2f8fe957f84d346512358333945a4b09b781b7f9e010a91246b8fb6ff71c`
- **Inspection Scope:** `complete_source_read`
