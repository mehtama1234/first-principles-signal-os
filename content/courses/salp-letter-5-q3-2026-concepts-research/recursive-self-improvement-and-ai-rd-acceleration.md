# Faster Automated Research Coding Hits a Hard Wall Unless Physical Experiments Run Faster Too

> **Core Limit:** Feedback and Delay · **Course:** `salp-letter-5-q3-2026-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does speeding up research coding a hundredfold still stall unless physical training runs speed up too?

Every research cycle splits into two distinct parts. First comes thinking work: reading papers, proposing ideas, writing test code, and fixing bugs. Second comes physical waiting: running multi-day training jobs on real computing clusters, waiting in shared hardware queues, and verifying results on held-out tests.

Automated coding agents already speed up the thinking part sharply. Yet if physical experiment execution takes 40% of the total cycle and stays fixed, speeding up coding a hundredfold can never speed up the full research loop by more than 2.5 times. You finish writing code almost instantly and then sit waiting for the hardware cluster to finish testing whether the idea worked.

## Why Extrapolating Faster Coding into Runaway Self-Improvement Breaks

Two shortcuts cause people to misread early automation gains inside research labs:

- **Ignoring fixed physical wait times:** Even when software agents write experiment scripts and low-level hardware routines far faster than humans, each new generation of models still waits on multi-day physical runs and months-to-years hardware buildouts before the next generation can learn from verified results.
- **Confusing 50% demo success with unsupervised reliability:** Popular task-horizon charts measure how long a human task an agent can finish with a 50% chance of success. Inside a real research workflow where one quiet bug ruins a \$10 million training run, 50% reliability is nowhere near enough. Unsupervised research requires an 80% to 95% reliability horizon, which is much shorter.

## Why Measuring Physical Experiment Shrinkage and High-Reliability Horizons Fixes the Root Limit

This choke point bottoms out in **feedback and delay**: wall-clock experiment time puts a hard floor under how fast a self-improving research loop can turn.

Tracking both sides of the loop separates real acceleration from hype:

- **Separate thinking time from physical experiment time:** Total cycle speedup hits a strict ceiling equal to 1 divided by the fixed physical share of the loop. Progress only bends sharply upward when automated researchers discover shortcuts that shrink the physical experiment time itself—such as sharper small-scale stand-in tests, better scaling rules, or faster hardware routines that cut required training runs.
- **Track high-reliability unsupervised horizons:** Measuring what agents complete at 80% to 95% reliability—not 50% best-case demos—shows how much of the research loop can safely run overnight without human rescue.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** If automated researchers discover pure software shortcuts that cut the physical computing needed per experiment by 3 to 5 times every year, the physical delay ceiling moves upward rapidly even on a fixed-size hardware cluster.

**How to disprove it:** Model a research loop where physical experiment wait is 40% of total cycle time while thinking speed scales from 1x to 100x, comparing (a) fixed physical experiment time against (b) software shortcuts that cut physical experiment time in half each generation. If speeding up thinking work 100x broke past a 2.5x total loop speedup without shrinking physical experiment time, this explanation would be proved wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **Recursive Self-Improvement (RSI) / AI R&D Automation** | Using automated systems to speed up the research and software work that builds the next generation |
| **Amdahl's Law Compute Bottleneck (arXiv:2603.03992)** | The hard speedup ceiling (`1 / f_exp`) when faster coding still waits on fixed physical experiment runs |
| **METR 50% vs. 80% Task Time Horizon** | The gap between finishing half of long tasks versus running reliably without human rescue |
| **Algorithmic Efficiency Multiplier** | Software shortcuts that shrink the physical computing time needed to test or train a new capability |

- **Primary Source:** `salp-letter-5-q3-2026-concepts-research/research/deep-surveys/recursive-self-improvement-and-ai-rd-acceleration.md`
- **Source SHA-256:** `ec0be78aada62ca1ebd1e42e096af04e2781d52718bacbb8a79ca1cd2efe0bc6`
- **Inspection Scope:** `complete_source_read`
