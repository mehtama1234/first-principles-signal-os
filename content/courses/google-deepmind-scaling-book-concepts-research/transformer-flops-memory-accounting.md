# Deep Survey: Transformer math operations per second, Activation Memory & Precision Scaling Laws

> **Core Limit:** Missing or Mixed Information  
> **Course:** `google-deepmind-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does training a compact model on far more text make rounding its saved weights to four bits hurt quality more?

A small notebook packed with dense notes uses every bit of space on its pages. Heavy rounding after writing turns tight handwriting into blur, erasing details that a half-empty notebook could spare. When you use wider pages or adjust scale block by block during writing, however, rounding keeps the notes readable.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Account for numeric precision directly inside scaling budgets via effective parameter count and fine-grained block scaling with high-precision accumulation (e.g., 1x128/128x128 FP8 with FP32 promotion) instead of naive post-training rounding.

**Why that mechanism works:** Fine-grained block scales prevent rare large activations from compressing the dynamic range of neighboring values, and high-precision accumulation stops rounding drift across long dot products.

**Why this hits a hard limit (Missing or Mixed Information):** It preserves representational capacity per bit, avoiding information loss when weights are heavily saturated by overtraining.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If post-training 4-bit number rounding produces identical perplexity loss on a model trained at D/N = 2000 as on the same architecture trained at D/N = 20, then weight information saturation from overtraining is not driving number rounding degradation.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **6ND Training FLOPs** | six multiply-add operations per saved number per training word |
| **Effective Parameter Count (N_eff)** | how much usable notebook capacity remains after rounding pages |
| **Overtraining Ratio (D/N)** | how densely training notes are crammed into each notebook page |
| **Block-Wise FP8 + FP32 Promotion** | setting a local ruler per small patch and tallying sums in full precision |

- **Original Course Title:** Deep Survey: Transformer FLOPs, Activation Memory & Precision Scaling Laws
- **Pinned Primary Source:** `research/deep-surveys/transformer-flops-memory-accounting.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_transformer_flops_memory_accounting.py`
