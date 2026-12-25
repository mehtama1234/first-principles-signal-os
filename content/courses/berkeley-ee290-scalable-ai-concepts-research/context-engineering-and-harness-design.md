# Why Stuffing Raw History Into an Automated Agent Makes Long Jobs Fail

> **Core Limit:** Feedback and Delay · **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why do multi-step automated agents go off the rails when you dump every log into a giant memory window?

Many teams assume a larger memory window—holding **128,000 to 1,000,000** word-pieces—lets an automated agent handle long jobs by keeping every past tool output and error log. In practice, stuffing raw clutter into every turn makes long workflows fail more often and cost far more.

Two separate problems compound at once. First, small per-step mistakes multiply rapidly across long chains of steps. Second, burying core instructions under pages of raw logs dilutes what the program attends to while making every turn slower to read.

## Why Unchecked Chains and Cluttered Memory Collapse

When a program runs a chain of dependent actions without checking intermediate results, every single step must succeed for the whole job to succeed. Even if each individual step succeeds 9 times out of 10, a 20-step unchecked chain succeeds only **12.2%** of the time. One silent mistake on step three poisons steps four through twenty.

Appending raw command outputs, full error dumps, and failed attempts into the input window makes the drift worse:

- **Signal dilution:** Essential rules and verified facts get buried beneath noisy stale text, so the model loses track of its actual goal.
- **Rising read cost:** Reading the accumulated history grows longer on every single turn, burning compute and money on text that no longer helps.

Treating a giant memory window as a substitute for state management and checking leaves teams paying more per turn while driving completion rates down.

## Why Clean Working Summaries and Step-Level Checks Fix the Root Limit

Reliable multi-step systems split control into two layers around the same underlying model:

1. **Curated working memory:** On each turn, the system passes only high-signal rules, needed facts, a short verified summary of current progress, and tightly scoped tool definitions, while reusing stable opening text to keep read costs low.
2. **Outer checking loop:** Deterministic software rails wrap the model with isolated sandboxes, format and test checks, saved checkpoints, and strict local retry limits.

This directly solves the root limit: **Feedback and Delay** (`feedback_or_delay`). Checking each action right after it happens catches a mistake at step three and retries it locally within a fixed budget, before broken state ever spreads downstream. Although each individual turn adds a small check cost, total spend per *completed* job drops sharply because runaway broken trajectories stop early instead of burning tens of thousands of word-pieces on unusable output. Multi-hour software studies confirm that structured checking loops and clean state summaries dramatically raise completion rates using the exact same model weights.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Outer checking loops only beat simple one-shot calls when a job spans multiple dependent steps and when fast, reliable checks exist to judge intermediate progress. On simple one-step tasks, or on open-ended creative work with no clear intermediate test, extra loops add delay and cost without raising success.

**How to disprove this explanation:** Run a test on single-step tasks where errors cannot compound across turns, or pair a multi-step agent with a noisy checker that cannot tell valid steps from broken ones. If the extra loop still lowers total cost per successful job under either condition, then this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Open-Loop Exponential Error Compounding ($p^T$) | Multiplying small per-step failure chances across many unchecked dependent steps (e.g., $0.90^{20} \approx 12.2\%$) |
| Context Engineering | Curating minimal high-signal instructions, retrieved facts, compacted state summaries, and cached prefixes per turn |
| Context Coherence Decay | Loss of instruction focus as unfiltered logs and stale attempts dilute the context window |
| Harness Engineering | Wrapping an LLM in deterministic sandboxes, schema/test verifiers, checkpoints, and bounded local retries |

- **Primary Source:** `research/deep-surveys/context-engineering-and-harness-design.md`
- **Source SHA-256:** `d874ea5fff95e7cfe736346d542291f781910c56b87833aff543077033e94d92`
- **Citations:** UC Berkeley EE 290/194 Fall 2026 (`raw-material/auto-ingested/syllabus-f2026.txt`, L22–L23), Anthropic Research (Mar 2026), Martin Fowler (Apr 2026), LangChain (Feb 2026) (`raw-material/frontier-sources/07-context-engineering-harness-design.md`).
