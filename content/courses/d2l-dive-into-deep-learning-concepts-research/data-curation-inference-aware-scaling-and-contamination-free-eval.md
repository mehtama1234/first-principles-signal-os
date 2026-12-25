# Pretraining Data Curation, live answering-Aware Scaling Laws, RAG & Contamination-Free Evaluation

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does optimizing for one-time training cost and static public tests produce models that are too expensive to run and fail on fresh real-world problems?

Training-only sizing rules ignore the ongoing rent you pay every time millions of users query the model or sample extra tries. Overtraining a smaller model costs more upfront yet slashes lifetime rent, provided the training textbook is clean and deduplicated. Meanwhile, static public exams leak into web textbooks, so only fresh, unseen tests tell real skill from a memorized shortcut.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** live answering-aware and Train-to-Test (T^2) scaling laws optimize joint train-plus-serving/sampling budgets (pushing into heavy overtraining), paired with deduplication/decontamination and timestamped dynamic evals (LiveCodeBench).

**Why that mechanism works:** Accounting for serving demand and repeated test-time sampling (pass@k) penalizes oversized parameter counts whose per-token live answering cost dwarfs training savings, while continuous timestamped benchmarks block web-crawl leakage from inflating scores.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It closes two major incentive/proxy gaps: training-only math operations per second laws misallocate compute away from deployment economics (arXiv:2401.00448, arXiv:2604.01411), and static benchmarks measure memorization instead of generalization (arXiv:2403.07974).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compute total lifecycle math operations per second (training 6*N*D plus serving 2*N*T_infer) for a Chinchilla-balanced model versus a 3x smaller overtrained model matching the same validation loss across serving volumes from 0 to 10^15 tokens; if heavy serving demand did not flip total cost strongly in favor of the smaller overtrained model, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Inference-Aware / T^2 Scaling Laws** | sizing a model for upfront training plus lifetime serving and test-time sampling rent |
| **Data Deduplication & Decontamination** | cleaning duplicate pages and leaked exam answers out of the pretraining textbook |
| **Dynamic Contamination-Free Evaluation (LiveCodeBench)** | grading models on fresh timestamped problems published after training |
| **RAG Retrieval vs. Generation Failure Separation** | checking whether a wrong answer came from missing source notes or misreading them |

- **Original Course Title:** Pretraining Data Curation, Inference-Aware Scaling Laws, RAG & Contamination-Free Evaluation
- **Pinned Primary Source:** `research/deep-surveys/data-curation-inference-aware-scaling-and-contamination-free-eval.md` (`sha256: pinned-in-course...`)
