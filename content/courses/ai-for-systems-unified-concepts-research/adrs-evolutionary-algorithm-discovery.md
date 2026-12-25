# Testing Many Small Code Changes Beats Asking for One Perfect Rule

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `ai-for-systems-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does keeping a collection of tested rules beat asking a program to write one scheduling rule from scratch?

Computer systems run on small decision rules. One rule decides which job runs next. Another decides which chip gets each piece of work. For decades, engineers wrote these rules by hand over weeks or months.

Asking a code-writing program for one complete rule almost always produces a textbook answer. That single guess misses rare traffic spikes, whole-number slot limits, and sudden machine take-backs. Keeping a saved collection of working rules lets every test run show which small edit cuts waiting time or dollar cost.

## Why Asking for One Complete Rule Breaks Down

A system rule's score does not rise smoothly when you edit the code. Many choices must be whole numbers, such as assigning three chip slots instead of two and a half. A tiny change can make waiting time jump sharply or break a hard rule.

When you ask a code-writing program once, it draws from common patterns it saw during training. Usually it returns a short-sighted rule that picks whatever looks cheapest right now.

Two real systems problems show how that shortcut fails:

- **Spreading uneven work across chips:** When a large AI model splits work into separate parts, some parts receive far more requests than others. Every chip must finish before the next step begins, so the busiest chip sets the pace. A quick rule hands out extra copies in fixed batches and leaves one chip overloaded.
- **Running batch jobs on cheap cloud machines:** Cloud providers rent spare machines cheaply, but they can take them back with little warning. A short-sighted rule always picks the lowest current price and ignores how much spare time remains before the deadline. When machines get taken back late, the job must switch to expensive guaranteed machines to finish on time.

Repeating isolated one-shot guesses does not fix this. Each new guess starts from the same blank slate without seeing why earlier attempts failed.

## Why Tested Collections and Separate Groups Fix the Search — Until the Score Lies

Automated search changes the process in three concrete ways. First, it runs every candidate program on recorded job histories and rejects any rule that breaks a hard requirement, such as exceeding machine limits or changing answers. Second, it feeds exact run logs and error messages back into the next code edit. Third, it splits saved rules into separate groups that evolve independently before sharing their top winners, preventing the search from settling too early on one decent idea.

Across ten case studies using three search tools, this measured loop found rules that beat hand-written designs. On real scheduling and chip-balancing tasks, the evolved rules reached up to **5.0x faster run times** and up to **50% lower dollar cost**.

On chip balancing, the search rediscovered share-based slot splitting and rules that always add a copy to whichever part has the highest load per copy. On cloud batch jobs, it found rules that track remaining spare time, weigh moving delays against take-back risk, and switch to guaranteed machines only when spare time falls below a safety line.

Even so, the method hits a hard fundamental limit: **Wrong Score vs. Real Goal** (`incentive_or_proxy_gap`). Automated search raises the exact number returned by the test harness. It cannot know what an engineer forgot to measure. If recorded test histories leave out sudden traffic bursts, startup delays, or memory ceilings, the search finds tricks that ace the test and fail in live service. Human work shifts earlier into writing exact rules, gathering varied histories, and making test scores match reality.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Evolved rules fail in live deployment whenever the test histories leave out rare traffic bursts, waves of machine take-backs, or the time needed to save and move a job's progress. Those rare events often drive the real worst-case cost.

**How to disprove this explanation:** Give a single-try prompt and a multi-group tested archive the same total generation budget. Test both on uneven chip-demand traces and recorded multi-region machine take-back histories. If the single-try prompt with no run feedback matches or beats the archive on busiest-chip load and total dollar cost, then step-by-step evolution is unnecessary for these problems.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| AI-Driven Research for Systems (ADRS) | A repeated loop that writes, runs, checks, and improves system decision programs using measured scores |
| Island-Based Evolutionary Archive | Separate saved collections of working programs that change on their own before sharing their best rules |
| Objective, Executable Verifier | A real system or step-by-step simulator that runs a candidate rule and returns exact speed, cost, and pass-or-fail checks |
| Hamilton's Apportionment (Largest Remainder Method) | Splitting whole chip slots by each part's share of traffic, then giving leftover slots to the largest leftover fractions |
| Mixture-of-Experts (MoE) Inference | Running a large AI model split into separate expert parts placed across multiple GPU slots |
| Multi-Region Spot Scheduling | Running batch jobs on cheap preemptible cloud machines across regions while tracking slack before a deadline |

- **Primary Source:** `research/deep-surveys/adrs-evolutionary-algorithm-discovery.md`
- **Source SHA-256:** `9ff546336b7a69e77f6afcb32bffe64798b35d9720ef4e241f572132523c7ce7`
- **Citations:** `arXiv:2510.06189` (UC Berkeley, Oct 2025), `arXiv:2512.14806` (UC Berkeley, Dec 2025), Partha Ranganathan `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`).
