# The Tacit Knowledge Problem and Hybrid AI + Classical Tools

> **Core Limit:** Missing or Mixed Information  
> **Course:** `ai-for-systems-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does an AI tuner for computer systems break hidden delay limits during sudden traffic bursts? Why does this stop only when older, fixed safety rules cap its choices?

Live computer systems depend on unwritten safety limits. These limits never appear in the public data a tuning program learns from. During calm traffic, the program trims the spare margin to push speed higher. Then a sudden burst arrives and the system breaks. A fixed guard checks each choice the program makes. It can cap unsafe moves before they run. If engineers forget to write a limit into the guard, that limit stays unprotected.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Teams put fixed classical safety rules around AI-proposed changes to settings and batching. Batching means grouping requests to handle them together. Classical rules here include rate limiters, admission guards, and formal checkers. A rate limiter caps how many requests enter per second. An admission guard turns away work when the system is too full. A formal checker proves that a setting obeys written rules. The AI no longer controls live settings directly from end to end.

**Why that mechanism works:** The fixed guards move every AI proposal back inside hard limits before it runs. The limits cover response time, queue depth, and capacity. So unwritten site limits are not broken during traffic bursts. During calm periods, the AI's extra throughput stays in place. Throughput means work done per second.

**Why this hits a hard limit (Missing or Mixed Information):** AI models do not know operating limits that are missing from their training data. Explicit runtime rules supply that missing information. They do it before any unsafe action runs.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare a pure full AI tuner with a hybrid tuner that adds a classical guard. Run both through calm traffic and through bursts. Train the pure tuner without any explicit safety limits. If it has zero tail-latency or capacity violations across all bursts, and matches the hybrid's throughput, classical guards are not needed. Tail latency means the slowest response times.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Tacit Knowledge Problem** | unwritten know-how about systems, and site-specific failure points, that are missing from training data |
| **Hybrid AI + Classical Tools** | pairing an AI proposer with a fixed classical guard that caps unsafe choices |
| **Safe-Set Projection** | moving an out-of-bounds AI choice back to the nearest setting known to be safe, before it runs |
| **Tail-Latency SLO Bound** | a hard upper limit on the slowest response times during a burst; speed targets stands for service-level objective, a target the team sets |

- **Original Course Title:** The Tacit Knowledge Problem and Hybrid AI + Classical Tools
- **Pinned Primary Source:** `research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md` (`sha256: pinned-in-course...`)
