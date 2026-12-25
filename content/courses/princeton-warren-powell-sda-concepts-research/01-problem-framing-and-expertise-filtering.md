# Deep Survey 01: Problem Framing and Expertise Filtering

> **Core Limit:** Missing or Mixed Information  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## A warehouse manager needs to decide how many trucks to book each morning, so why does starting with a favorite math tool often produce bad plans?

Picking a tool before writing down the goal, the choices, and each daily surprise forces the problem to fit the tool instead of reality. You must first list what you control, what you learn late, and what rule updates tomorrow. If every tomorrow were fixed and known today, then picking a single static tool right away would not hurt.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Replacing solver-first problem modeling (expertise filtering) with a plain-English framing checklist that separates goals, decisions, and unknown arrivals before choosing an algorithm.

**Why that mechanism works:** Listing what is controlled, what arrives later, and how state carries forward preserves decision lags, hard limits, and uncertainty instead of silently dropping them to fit a pre-selected solver.

**Why this hits a hard limit (Missing or Mixed Information):** Removes the information loss caused when an analyst's preferred tool hides key timing, constraint, or uncertainty facts about the real operation.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare a static deterministic plan built from a pre-chosen solver against a sequentially framed policy on a dispatch problem with random arrivals; if the static plan matches both service level and constraint feasibility without re-framing, expertise filtering caused no harm.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Expertise filtering** | picking a favorite tool first and bending the problem to match it |
| **Exogenous information (W_{t+1})** | a surprise that arrives only after today's choice is locked in |
| **Transition function (S^M)** | the rule that turns today's starting point, choice, and surprise into tomorrow's starting point |

- **Original Course Title:** Deep Survey 01: Problem Framing and Expertise Filtering
- **Pinned Primary Source:** `research/deep-surveys/01-problem-framing-and-expertise-filtering.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_problem_framing_and_expertise_filtering.py`
