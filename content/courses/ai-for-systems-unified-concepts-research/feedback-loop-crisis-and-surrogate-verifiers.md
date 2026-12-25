# Why Fast Idea Generators Still Stall Behind Hour-Long Hardware Tests

> **Core Limit:** Feedback and Delay · **Course:** `ai-for-systems-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does making an AI design writer ten times faster barely speed up system design?

Modern software can propose a new code change, code-translator rule, or chip layout in a few seconds. Checking whether that proposal truly works takes far longer. Full builds, tick-by-tick chip simulators, wire placement, and signal-timing sign-off take minutes, hours, or days.

When checking takes a thousand times longer than writing, speeding up the writer changes almost nothing. The total search pace is pinned by the slow check. Cutting that wait requires a fast early screen that throws away weak ideas in seconds, while keeping the slow exact check required before anything ships.

## Why Slow Exact Checks Stall Automated Search

A cross-stack survey of **more than 275 papers** across **11 application areas** and **3 layers** of computing found the same choke point everywhere: idea creation has outrun exact verification.

In a simple propose-and-check loop, every candidate pays the writing time plus the full verification time. Whenever verification takes an hour and writing takes a few seconds, verification consumes nearly the entire clock budget. Making the writer ten times faster frees almost zero time, because the slowest step sets the pace of the whole loop.

Trying to escape that wait by replacing the exact check with a fast guess creates a worse failure. No fast predictor is perfect. If a team skips final sign-off, wrong passes escape directly into live hardware or software, causing late chip signals, damaged memory, or broken service promises.

## Why a Two-Step Pre-Screen Plus Required Final Sign-Off Fixes the Root Limit

To break the stall without shipping defects, teams split checking into two ordered stages:

1. **Fast early screen:** A quick stand-in model, trained on past exact results or built from a simple formula, scores every candidate in seconds. Any design below a chosen cutoff is dropped immediately.
2. **Required exact sign-off:** Only the small share of designs passing the early screen enters the slow simulator or chip sign-off toolchain.

This directly addresses the root limit: **Feedback and Delay** (`feedback_or_delay`). Physical checks cannot shrink to zero time, because simulators must trace signal travel, memory contention, and circuit switching. Filtering out obvious losers cheaply lets the search inspect far more candidates per hour while spending slow verification slots only on strong contenders.

Keeping Stage 2 mandatory changes the cost of a screening mistake. When the fast screen wrongly passes a bad design, the team wastes one verification slot, not a factory run or a live outage. Meanwhile, every new exact result from Stage 2 feeds back to retrain the early screen, keeping its predictions aligned as the search explores new designs.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Two-step screening breaks down in two ways. First, if a team treats the fast screen as a replacement for exact sign-off, bad designs slip directly into production. Second, if evolutionary search moves into unfamiliar designs without regular retraining, the fast screen's rankings drift away from truth and wrongly discard winning designs early.

**How to disprove this explanation:** Replace the trained early screen with a random filter whose rankings have zero link to the exact checker. Count how many truly passing designs each setup finds per hour of clock time. If the random filter finds as many verified winners as the trained two-step assembly chain, then the early screen's predictive skill does not cause the speedup.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Feedback Loop Crisis | Fast AI candidate generation stalling behind slow compilers, cycle-accurate simulators, and RTL silicon sign-off (`arXiv:2602.15241`) |
| Surrogate Model | A fast stand-in predictor trained on past exact checks to score candidate designs in seconds |
| Multi-Fidelity Verification | Pairing a cheap early pre-screen with a mandatory slow exact sign-off check |
| False-Accept Escape | A faulty design reaching live use because the mandatory exact sign-off was skipped |
| Surrogate Drift | Loss of pre-screen accuracy as evolutionary search explores designs outside its training history |
| Amdahl's Law | The rule that the slowest unreduced step caps the total speedup of the whole pipeline |

- **Primary Source:** `research/deep-surveys/feedback-loop-crisis-and-surrogate-verifiers.md`
- **Source SHA-256:** `265a8553cbddc636f1d2e48c1384664b608c7343f1e5ac4b3774713c86cd1ffe`
- **Citations:** `arXiv:2602.15241` (Harvard, Feb 2026), `arXiv:2512.14806` (UC Berkeley, Dec 2025), Partha Ranganathan `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`).
