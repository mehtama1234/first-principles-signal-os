# Why Faster Automatic Code Writing Slows Teams Without Pre-Review Filters

> **Core Limit:** Waiting and Moving Data · **Course:** `ai-for-systems-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can faster automatic code writing still slow down a software engineering team?

Large software companies run hundreds of millions of lines of code across thousands of machines. Two jobs consume huge amounts of human and machine time: speeding up heavily used code paths, and moving old services onto newer shared code libraries.

Pointing an unguided code-writing program straight at the codebase makes drafts arrive much faster, yet fewer good changes ship. Human code review has a fixed daily capacity. Flooding that line with unchecked drafts buries senior engineers in rejections instead of verified gains.

## Why Unguided Code Generation Floods Review and Wastes Work

Three mathematical realities cause unguided code writing to stall:

- **Fixed review capacity:** Engineers can only inspect a fixed number of proposed changes per day. When an unguided tool generates drafts faster than engineers can read them, the waiting line grows endlessly. Even at lower arrival rates, if most drafts violate hidden build rules or break subtle behavior, engineers waste most of their hours saying no.
- **Uneven machine usage:** Across a huge codebase, a tiny handful of functions consume most of the fleet's processor cores. Most functions barely run. An unguided scan edits random, rarely run code, saving almost zero computing across the fleet even when a patch looks clever.
- **Compounding multi-file errors:** Migrating a module often touches many linked files at once. Every file edit must succeed for the whole migration to build and pass tests. Even a modest per-file mistake rate causes the chance of a clean multi-file change to collapse rapidly as file count grows.

## Why Profiling, Static Maps, Playbooks, and Automatic Filters Fix the Root Limit

Two production-grade setups break the choke point by keeping the code writer strictly separate from independent measurement and checking tools:

- **Fleet-wide measurement before drafting:** Continuous measurement across live servers ranks functions by how many processor cores they actually consume. The code writer targets only the busiest functions. Every draft is compiled, tested for identical behavior, and timed before any human sees it. Broken or zero-gain drafts are thrown away automatically.
- **Exact structure maps plus written guides for migrations:** Instead of letting an AI guess how files connect from raw text, ordinary code-analysis tools extract exact links between functions and every place an old library is called. Checked written guides specify how each old pattern maps to the new library, keeping edits narrow and repeatable.

This removes wasted waiting at the core limit: **Waiting and Moving Data** (`waiting_or_movement`). Human reviewers stop waiting on and reading broken drafts, and machines stop testing edits to code that rarely runs. In reported library migrations using this split assembly chain, **87%** of generated test-suite updates were accepted with no human edits, and migrated machine-learning programs ran **6.4x to 8x faster** than the old versions.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Pre-review filters fail whenever existing tests cover only part of the code, allowing quiet logic bugs to slip through. They also fail when small timed tests use inputs unlike real fleet traffic, making a change look faster in testing while burning more cores in production, or when old libraries rely on hidden side effects missing from written guides.

**How to disprove this explanation:** Give two teams the same number of human reviewer hours: one running an unguided single code writer with no pre-review build, test, or timing filter, and one running the measured and filtered assembly chain. Track total processor cores saved across the fleet and the share of commits accepted unchanged. If the unguided writer matches or beats the filtered assembly chain, then pre-review filters and static guides are unnecessary.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Google ECO (Warehouse-Scale Code Optimizer) | Picking costly hot code from continuous fleet profiling, then filtering drafts with build, test, and timing checks before human review (`arXiv:2605.16517`) |
| Static-Analysis + Playbook Migration | Extracting exact call graphs with classical tools and applying checked translation rules before automated testing (`arXiv:2603.27296`) |
| Generator-Verifier Separation | The rule that the software drafting a patch never approves its own check (`arXiv:2602.15241`) |
| Normalized CPU Core Savings | Standard processor capacity freed across an entire data-center fleet by speeding up a hot function |
| TensorFlow-to-JAX & JUnit Migrations | Reported framework upgrades achieving 6.4x–8x speedups and 87% unchanged commit acceptance (`arXiv:2603.27296`) |

- **Primary Source:** `research/deep-surveys/enterprise-code-efficiency-and-framework-migration.md`
- **Source SHA-256:** `ddb04e0240b66d3c2f79eab5c55c5f6da8873965eefe6f1215ce2cc59ad9a74e`
- **Citations:** `arXiv:2605.16517` (Google ECO), `arXiv:2603.27296` (multi-agent framework migration), `arXiv:2602.15241`, `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`.
