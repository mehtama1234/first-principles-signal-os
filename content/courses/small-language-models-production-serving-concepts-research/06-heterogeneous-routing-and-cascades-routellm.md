# A Trained Front-Desk Sorter Cuts Serving Bills Sharply Until Unfamiliar Questions Break Its Score

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `small-language-models-production-serving-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a fast front-desk sorter decide before answering whether a cheap model will match an expensive expert, and when does that sorter backfire?

Sending every user question to a flagship model guarantees strong answers at steep prices—up to \$24.70 per million word pieces for one frontier model versus \$0.24 for a smaller rival, or \$75 versus \$1.25 per million output word pieces across tiers (a 50-fold to 100-fold spread). Sending every question to the cheap model slashes the bill but fails on hard reasoning prompts.

A pre-answer sorter solves this in a single step. Before any answer is written, a tiny win-prediction model scores the prompt to estimate the odds that the expensive expert will beat the cheap helper. If that score falls below a chosen cost threshold, the cheap helper answers; otherwise, the expert answers. Because only one model runs per query, users avoid the double wait of trying a cheap model first and redoing the answer later.

## Why Uncalibrated General-Chat Sorters Perform Worse Than a Coin Flip Under Domain Shift

The tempting shortcut is to train one sorter on public chat comparisons (such as 65,000 side-by-side human preference battles across 64 models grouped into 10 strength tiers) and deploy it everywhere.

When live questions match the sorter's training topics, that works well. When live questions drift into a different domain, the sorter's predicted win score loses calibration and actively misfires:

- **Academic multiple-choice shift:** On a broad exam benchmark with low similarity (0.4823) to public chat battles, all four chat-only sorters scored near or below random coin-flip routing (0.473 to 0.524 on gap recovery, where random is 0.500).
- **Grade-school math shift:** On math word problems (similarity 0.4926), all four chat-only sorters scored strictly worse than random (0.438 to 0.475 versus random 0.497). Sending hard math questions to the cheap helper destroyed quality per dollar.

## Why Augmenting Preference Data with Small In-Domain Examples Fixes the Root Limit

This failure bottoms out in a **wrong score versus real goal** limit: a pre-answer difficulty score only tracks true answer quality when its training preferences overlap the live question distribution.

Adding a small targeted batch of in-domain comparisons restores calibration at tiny overhead:

- **Small targeted augmentation rescues shifted domains:** Adding roughly 1,500 verified exam validation examples (under 2% of the training set) raised similarity to 0.5678 and lifted exam gap recovery to 0.572–0.603, cutting cost 1.41x at 92% expert quality. Adding roughly 120,000 automated judge comparisons (costing about \$700) lifted math similarity to 0.5335 and pushed all sorters above random (up to 0.622, cutting cost 1.49x). On conversational benchmarks (similarity 0.6525), a matrix-based sorter reached 0.802 gap recovery (+60.4% over random), hitting 95% of frontier quality while calling the expert on only 13.40% of prompts—a 3.66x cost reduction.
- **Negligible sorting overhead and cross-pair transfer:** A lightweight matrix sorter runs at 155.16 requests per second on a single \$0.80-per-hour chip—just \$3.32 per million requests (under 0.4% of frontier generation cost)—and transfers without retraining to unseen model pairs, cutting expert calls to 29%–37% at 80% gap recovery.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Pre-answer sorters only see the prompt text; they cannot catch a prompt that looks simple on the surface but turns unexpectedly hard halfway through writing an answer (where confidence-checked two-step cascades help at the cost of double wait time on escalated calls). In addition, no single sorter architecture wins on every task, and zero-shot uncalibrated routers fail to beat random chance.

**How to disprove it:** Sweep the cost threshold on a held-out, uncontaminated benchmark and compute average quality-gap recovery against a random router (0.500). If the sorter scores at or below 0.500—as chat-only sorters did on math (0.438 to 0.475)—the sorter is failing to beat a coin flip.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **Win Prediction Model `P_theta(win_s \| q)`** | Lightweight sorter estimating the odds that the strong model beats the weak model on prompt `q` |
| **Performance Gap Recovered (`PGR` & `APGR`)** | Fraction of the weak-to-strong quality gap kept across cost budgets (`0.50` equals random routing) |
| **Call-Performance Threshold (`CPT`)** | Minimum percentage of strong-model calls needed to reach a target quality level |
| **Benchmark-Dataset Similarity `S(B, D_pref)`** | Score measuring how closely live queries match the sorter's preference training set |
| **Confidence-Aware Cascade** | Running a cheap model first and escalating to a strong model only if mid-answer confidence drops |

- **Primary Source:** `small-language-models-production-serving-concepts-research/raw-material/auto-ingested/routellm-cascade-routing-2406-18665.txt`
- **Source SHA-256:** `fb43c19b4091b3e3f196409d1a93aea2ee9cb679e08fe0edd33b7788c1ea5951`
- **Inspection Scope:** `complete_source_read`
