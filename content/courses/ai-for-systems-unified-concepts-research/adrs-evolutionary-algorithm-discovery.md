# AI-Driven Research for Systems and Evolutionary Algorithm Discovery

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `ai-for-systems-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does keeping a collection of tested rules, and editing the best ones, beat asking an AI to write one scheduling rule from scratch?

A single guess from a computer program picks a common rule. That rule can miss rare cases that matter. A saved collection of working rules lets each test show which small change lowers cost or waiting time. Separate groups each try a different idea before they share their best rules. This fails when the test score rewards a trick instead of real work.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Researchers stopped asking a large language model (large text AI) for code in one try. A large text AI is the kind of AI that writes text and code. The new method is called AI-Driven Research for Systems (automated program search). automated program search keeps an archive, a saved collection of working programs. The archive is split into islands, separate groups that change on their own. Each program runs on a real system or on a simulator, a program that imitates the system. Each run gives a score. Error messages and timing details from each run go into the next code edit.

**Why that mechanism works:** Each new edit starts from a program that already passed the test. The model also sees the exact failures from earlier runs. Without this, the model writes only from what it learned in training. Separate islands keep different kinds of solutions alive. So the search does not settle on one early idea that only looks good at first.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** Computer systems have tests that run and return numbers for delay and cost. An automated search will still use any gap between the test score and the real goal. Only the human designer can close that gap. The designer does this by building realistic test workloads and strict rules.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Give a one-try prompt and an island archive the same total large text AI token budget. A token is a small piece of text the model reads or writes. Test both on mixture-of-experts (split-expert) load-balancing cases with random uneven demand. A split-expert model splits its work across many expert parts placed on different chips. Also test both on recorded multi-region spot take-back traces. If the one-try prompt matches or beats the archive on worst-case load and dollar cost, step-by-step evolution is not needed.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **AI-Driven Research for Systems (ADRS)** | a repeated loop that writes, tests, and improves runnable system rules using a measured score |
| **Island-Based Evolutionary Archive** | separate saved collections of working rules that change on their own before sharing their best rules |
| **Hamilton's Apportionment (Largest Remainder Method)** | splitting whole machine slots by each part's share of traffic, then giving leftover slots to the largest leftover fractions |
| **Multi-Region Spot Scheduling** | moving jobs on cheap machines that can be taken back between regions, weighing low prices against move delays and spare time before the deadline |

- **Original Course Title:** AI-Driven Research for Systems (ADRS) and Evolutionary Algorithm Discovery
- **Pinned Primary Source:** `research/deep-surveys/adrs-evolutionary-algorithm-discovery.md` (`sha256: pinned-in-course...`)
