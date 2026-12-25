# Deep Survey 06: Heterogeneous Routing and Cascades

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `small-language-models-production-serving-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a fast front-desk sorter decide before answering whether a cheap helper will match an expensive expert, and when does that sorter backfire?

A trained sorter scores each incoming question before any answer is written and compares that score against a cost threshold. Simple questions go to the cheap helper and hard ones go to the expert, cutting costs while keeping most of the expert's quality. When live questions mismatch the sorter's training examples, however, it sends hard questions to the cheap helper and performs worse than a coin flip.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Learn a pre-generation binary win-prediction router from human preference battles augmented with small in-domain golden or judge-labeled examples, then apply a tunable probability threshold alpha to send each query to either a weak or strong model in a single live answering call.

**Why that mechanism works:** Invoking only one model per query avoids the extra waiting time of sequential cascades or multi-model ensembles, while learning query-level win probabilities sends easy prompts to models that cost up to 50 to 100 times less per token.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It directly targets the proxy gap between a cheap pre-generation difficulty score and true answer quality, showing that routing saves over 2x to 3.66x only when the router's preference training set actually overlaps the target query distribution.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Sweep the cost threshold alpha on a held-out, decontaminated benchmark and compute Average Performance Gap Recovered (APGR) against a random router (0.50); if APGR falls at or below 0.50—as RouteLLM observed on unaugmented GSM8K (0.438-0.475)—the router is failing to beat chance.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Win Prediction Model P_theta(win_s | q)** | the lightweight sorter that estimates how likely the expert is to beat the cheap helper on a given prompt |
| **Performance Gap Recovered (PGR) & APGR** | how much of the quality gap between the cheap helper and expert is kept across cost budgets (0.50 equals random routing) |
| **Call-Performance Threshold (CPT)** | the minimum share of expert calls needed to reach a target quality level |
| **Benchmark-Dataset Similarity S(B, D_pref)** | a score measuring how closely live queries match the sorter's training examples |

- **Original Course Title:** Deep Survey 06: Heterogeneous Routing and Cascades (RouteLLM)
- **Pinned Primary Source:** `raw-material/auto-ingested/routellm-cascade-routing-2406-18665.txt` (`sha256: pinned-in-course...`)
