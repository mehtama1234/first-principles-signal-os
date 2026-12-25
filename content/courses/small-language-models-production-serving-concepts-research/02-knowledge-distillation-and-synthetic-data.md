# Verified Step-by-Step Drafts Let a Small Student Model Outscore Its Own Larger Teacher

> **Core Limit:** Missing or Mixed Information · **Course:** `small-language-models-production-serving-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a smaller student model beat its own much larger teacher on hard math and science problems?

Raw internet pages are written by humans who edit back and forth, jump straight to the final answer, and skip the messy middle algebra. When a small model trains by predicting one word at a time from left to right, those hidden leaps give it almost no usable clue about how to reach the answer.

A larger teacher model does not just hand over a single final guess. Instead, engineers start from real human questions, generate many candidate step-by-step drafts, filter out questions that are too easy or too broken, test code drafts by actually running them, and revise weak steps with checklists. Each resulting training word carries clean, explicit cause-and-effect steps that a single rushed answer from the teacher never provides.

## Why Copying Raw Web Text or Unfiltered Teacher Replies Breaks

Two naive shortcuts stall small-model learning:

- **Training on unedited web prose:** Human articles and forum posts omit intermediate reasoning steps and do not match the question-and-answer format used when serving live users. A compact model spends its limited learning budget absorbing noisy formatting instead of stepwise problem solving.
- **Dropping real human seed questions or copying one teacher pass:** Generating 100% synthetic questions without real human seeds collapses topic variety. Simply mimicking a single raw teacher reply also caps the student below the teacher's average mistake rate, and feeding overly long teacher reasoning chains to tiny models (3 billion weights or fewer) hits a learnability wall where the small model cannot follow the long trace.

## Why Plurality-Filtered, Verified Stepwise Synthesis Fixes the Root Limit

This choke point bottoms out in **missing or mixed information**: unedited text hides the intermediate reasoning signal needed for left-to-right learning.

Reshaping the training data around verified stepwise density directly lifts a compact student past its teacher on reasoning:

- **Curate real seeds, then filter and verify drafts:** One flagship 14-billion-weight student trained on roughly 400 billion synthetic word pieces across 50 dataset types anchored in real web, book, and code seeds. By generating multiple independent solutions per real question—dropping items with 100% agreement (too easy) or zero agreement (too ambiguous)—running code through real execution checks, reversing code back into prompts, and refining drafts through rubric critiques, the 14-billion student beat its much larger teacher on graduate science (56.1 versus 50.6) and competition math (80.4 versus 74.6). On fresh post-cutoff November 2024 math contests, it averaged 91.8 out of 150 across 100 runs, beating both its teacher and a 72-billion rival.
- **Match training traces to the student's own live mistakes:** Curating 1.2 million checked long-reasoning examples lifted a 7-billion model by +15.3 points on 2025 competition math, +17.2 on live coding, and +20.5 on graduate science. Scoring the student's own generated drafts with teacher feedback closes the gap between training and live use—cutting required samples by up to 12 times and lifting a 0.6-billion agent model by up to 20.86%.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Stepwise synthetic practice sharpens derivation skills, yet it does not expand a small model's raw memory for arbitrary trivia. The exact same 14-billion student that beat its teacher on hard math scored only 3.0 on a pure factual-recall test compared to its teacher's 39.4. Also, models at 3 billion weights or smaller struggle to absorb overly long teacher reasoning chains unless trained on mixed-length or student-matched traces.

**How to disprove it:** Train two identical 14-billion models on the exact same number of word pieces—one on unfiltered single-pass teacher replies and one on majority-filtered, execution-checked, self-revised stepwise drafts seeded from real questions. If held-out post-cutoff competition math showed no score gain for the filtered stepwise workflow, this explanation would be proved wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **Plurality-Filtered Rejection Sampling** | Keeping medium-difficulty problems where multiple independent drafts reach a majority answer |
| **Instruction Reversal** | Turning existing code into problem prompts and keeping only pairs that regenerate the original code |
| **On-Policy Distillation (`REOPOLD`, `SOD`)** | Scoring the student's own generated drafts with teacher feedback so training matches live use |
| **Small-Model Learnability Gap** | The point where a tiny student (`<= 3B`) cannot absorb overly long teacher chains of thought |
| **Pivotal-Token DPO** | Direct preference training focused on the exact decision word where a solution turns right or wrong |

- **Primary Source:** `small-language-models-production-serving-concepts-research/raw-material/auto-ingested/phi4-technical-report-2412-08905.txt`
- **Source SHA-256:** `acf6eae02a56f9ce6cadb01856bbe7e10d8de216019f156f7c7bad6ee9157759`
- **Inspection Scope:** `selected_sections_read`
