# Training-Only Sizing Rules and Static Tests Optimize the Wrong Goal

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Do Real Teams Overtrain Smaller Models and Discard Static Leaderboards?

Classic model-sizing rules minimize one-time training math alone—recommending roughly 20 training words per model parameter. That formula ignores the massive ongoing bill paid every time millions of users query the model or run repeated test-time tries to find a right answer.

At the same time, static public benchmarks quickly leak into web training dumps. Models score high by memorizing leaked test questions instead of solving fresh problems. Both failures stem from optimizing an easy proxy—one-time training cost and static leaderboard scores—instead of real deployment economics and unseen real-world skill.

## Why Ignoring Serving Costs and Static Test Leakage Distorts Real Performance

Building and grading modern language models hits two compounding proxy traps:

1. **Training-only sizing picks models that are too expensive to run:** Minimizing only training math ($6 N D$ operations for $N$ parameters and $D$ training words) treats running the model in production ($2 N$ operations per served word) as free. When a model serves a billion user requests—or draws $k$ repeated candidate answers per hard question at test time—oversized parameter counts turn ongoing serving math into the dominant lifetime cost.
2. **Dirty duplicates and leaked tests corrupt both training and grading:** Training longer on sloppy web crawls wastes compute on near-duplicate pages and causes verbatim memorization. Meanwhile, static public coding tests (like HumanEval and MBPP) end up inside training scrapes, turning public scores into memorization checks. Even automated AI judges introduce position bias unless answer choices are rotated and graded with paired error bars, while document-search pipelines fail silently whenever the search step misses the right passage.

## Why Lifecycle Scaling, Clean Deduplication, and Fresh Timestamped Tests Close the Gap

Modern data and evaluation practice directly fixes the **Wrong Score vs. Real Goal** limit:

1. **Size models for lifetime training plus serving and test-time sampling:** In a verified study training **47 models**, including realistic serving demand (around **1 billion requests**) shifts the lowest-cost design sharply toward **smaller models trained on far more data**—with quality continuing to climb up to **10,000 training words per parameter** instead of 20. Extending this to repeated test-time sampling across **8 downstream tasks** shows the same shift: when you account for drawing $k$ candidate answers at test time, heavily overtraining smaller models becomes compute-optimal, and those gains survive post-training. Frontier labs routinely train smaller active models on **5.7 trillion to 14.8 trillion** carefully filtered words.
2. **Filter, deduplicate, and decontaminate before overtraining:** Overtraining only pays off when extra training words carry fresh information rather than repeated web boilerplate. Aggressive deduplication, quality filtering, decontamination against test sets, and synthetic rephrasing keep extra training steps productive.
3. **Grade on continuously updated timestamped problems and separate search from writing:** To expose memorization, dynamic coding benchmarks continuously pull newly published contest problems with release dates (for example, **400 problems** collected from May 2023 to May 2024 across code writing, self-repair, execution, and output prediction, testing **18 base** and **34 instruction-tuned** models). Comparing pre-cutoff and post-cutoff dates exposes clear contamination on static tests. Pairing fresh tests with rotated judge options, paired confidence intervals, and separate checks for document retrieval versus answer writing ensures scores reflect real capability.

## Where Heavy Overtraining Stops Working — and How to Disprove It

Overtraining smaller models depends on two answer-changing conditions: **high serving or sampling volume** and **clean, non-repeating training data**:

- **Low serving demand:** If a model is only run a few times after training (near-zero serving volume), training-only sizing is already close to optimal and extreme overtraining wastes upfront compute.
- **Data exhaustion and capacity floors:** Once unique clean data runs out—or when a tiny model hits its hard capacity ceiling on complex reasoning—feeding more repeated words stops improving quality.

**How to disprove this explanation:** Compute total lifecycle math—training ($6 N D$) plus serving ($2 N T_{\text{served}}$) across served volumes from $0$ to $10^{13}$ and $10^{15}$ words—for a classic 20-words-per-parameter model versus a 3× smaller overtrained model matching the exact same validation loss. If rising serving volume or repeated test-time sampling $k$ does *not* flip total lifecycle cost sharply in favor of the smaller overtrained model, the lifecycle-proxy explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **Chinchilla vs. Inference-Aware Scaling (`arXiv:2401.00448`)** | Training-only compute optimum (~20 tokens/param) versus joint train+serving optimum (smaller models overtrained up to 10,000 tokens/param). |
| **Train-to-Test ($T^2$) Scaling Laws (`arXiv:2604.01411`)** | Jointly optimizing model size $N$, training tokens $D$, and test-time pass@$k$ sampling across 8 tasks, shifting optimum into overtraining. |
| **Deduplication & Decontamination** | Removing near-duplicate web scrapes and leaked benchmark items before pretraining so extra tokens add real signal. |
| **LiveCodeBench (`arXiv:2403.07974`)** | Continuously updated, timestamped benchmark (400 problems from LeetCode, AtCoder, CodeForces) exposing contamination on static tests. |
| **Judge Position Bias & RAG Retrieval Diagnostics** | Rotating options with paired confidence intervals for LLM judges, and separating retrieval recall failures from generator errors in RAG. |

- **Pinned Source:** `d2l-dive-into-deep-learning-concepts-research/research/deep-surveys/data-curation-inference-aware-scaling-and-contamination-free-eval.md`
- **Source SHA-256:** `d2a3c31a74fd6057e8f9e4ee9d553a5120861815fc5326cb4e6bfb0e360db409`
