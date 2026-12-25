# Deep Survey 02: Knowledge Distillation & Synthetic Data

> **Core Limit:** Missing or Mixed Information  
> **Course:** `small-language-models-production-serving-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a smaller student model beat its own larger teacher on hard math and science problems?

Raw web pages hide the middle steps of reasoning, making left-to-right learning noisy for a small model. By rewriting real problems into clear step-by-step drafts and using a strict filter to keep only verified solutions, a student learns denser signal than one teacher reply holds. This advantage flips on broad trivia because small models still lack space to memorize rare facts.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Phi-4 and modern distillation pipelines replace raw web pretraining and single-pass teacher imitation with curated organic seeds, plurality difficulty filtering, self-revision loops, instruction reversal, execution-checked synthetic traces, and on-policy student rollout feedback.

**Why that mechanism works:** Each synthetic token explicitly reveals the causal reasoning step conditioned on prior tokens and removes ambiguous or wrong answers before training, increasing usable teaching information per token while matching live answering-time prompt formats.

**Why this hits a hard limit (Missing or Mixed Information):** Limited model capacity and training compute can spend every gradient update on high-signal reasoning chains instead of absorbing unedited web noise, directly loosening the information bottleneck per training token.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Train two identical 14B models on the same token count—one on unfiltered teacher outputs and one on plurality-filtered, execution-verified, self-revised synthetic traces from organic seeds; if held-out fresh competition math (e.g., post-cutoff AMC) shows no gain, the explanation is false.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Plurality-Filtered Rejection Sampling** | using majority agreement across independent drafts as a filter to keep medium-difficulty verified problems |
| **Instruction Reversal** | generating problem prompts from existing code and keeping pairs that faithfully regenerate the code |
| **On-Policy Distillation** | scoring the student's own generated drafts with teacher feedback so training matches live answering |
| **Small-Model Learnability Gap** | the point where a very small student cannot absorb long teacher reasoning steps without mixed shorter traces |

- **Original Course Title:** Deep Survey 02: Knowledge Distillation & Synthetic Data
- **Pinned Primary Source:** `raw-material/auto-ingested/phi4-technical-report-2412-08905.txt` (`sha256: pinned-in-course...`)
