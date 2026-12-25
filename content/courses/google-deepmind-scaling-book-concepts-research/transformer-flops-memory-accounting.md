# Overtraining a Small Model Breaks Post-Training Weight Rounding

> **Core Limit:** Missing or Mixed Information · **Course:** `google-deepmind-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does training a compact model on far more text make rounding its saved weights to four bits hurt quality more?

Every saved weight in a neural network holds a finite amount of learned pattern inside a fixed number of bits. When you train a small model far past the classic balanced ratio of 20 words per weight—pushing it to 1,000 or 2,000 words per weight—each weight becomes tightly packed with learned signal.

Rounding those weights down to 4 bits after training throws away fine numerical spacing. A lightly trained model has spare slack in its weights and barely notices the rounding noise. A heavily overtrained compact model has no slack left, so fixed 4-bit rounding erases stored patterns—and past a critical point, feeding even more training text actually makes the rounded model worse.

## Naive Compute Accounting and Coarse Rounding Destroy Stored Signal

Teams often treat low-bit rounding as a free speed and memory multiplier, missing both the real memory budget of training and the information limit of finite bits:

- **Hidden memory and compute costs:** In standard training, every weight requires 6 math operations per training word (2 forward, 4 backward), plus a sequence-length attention term that grows quadratically and overtakes linear layers once prompts reach tens of thousands of words. Holding weights, high-precision master copies, gradients, and update tracking states takes 16 to 18 bytes per parameter—roughly 1.1 to 1.26 trillion bytes for a 70-billion-parameter model before storing a single intermediate activation. Recomputing activations during the backward pass trims memory at the cost of roughly 33 percent extra math (raising 6 operations per weight-word to about 8).
- **Coarse rounding failures:** Applying one shared scale factor across an entire weight or activation table lets a single unusually large number crush all normal values into a tiny handful of rounding steps. Meanwhile, accumulating long dot products inside low-precision 14-bit hardware accumulators introduces up to 2 percent rounding drift across 4,096-element sums.

## Precision-Aware Budgets and Fine-Grained Block Scaling Preserve Signal

Empirical scaling measurements across more than 465 training runs show that numeric precision acts like a multiplier on usable parameter count, with gains flattening around 6 to 7 bits. Preserving quality at low bit-widths requires matching hardware rounding to the information density of the weights:

1. **Budget precision alongside parameter count.** Rather than overtraining a tiny model and brutally rounding it afterward, account for effective parameter capacity directly—often training a slightly wider model natively in 8-bit numbers so weight updates adapt to the rounding grid.
2. **Isolate outliers with tight scaling blocks.** Training a 671-billion-parameter model over 14.8 trillion words in 8-bit stayed within 0.25 percent of 16-bit loss only by computing separate scale factors for every 1-by-128 slice of activations and every 128-by-128 block of weights.
3. **Promote running sums to 32-bit periodically.** Flushing partial dot products into full 32-bit accumulators every 128 elements stops 14-bit hardware truncation drift before it corrupts gradients.

This directly addresses **Missing or Mixed Information**: finite bits carry finite representational capacity, so preserving signal requires local dynamic range and clean accumulation.

## Where This Stops Working — and How to Disprove It

The empirical precision-scaling constants depend on model architecture and word-splitting choices, and were fitted up to 1.7 billion parameters; exact crossover points shift for sparse split-expert models and newer micro-scaled formats. Matching 16-bit loss within 0.25 percent in 8-bit also does not guarantee that full 4-bit training will match 16-bit at extreme data-to-parameter ratios without new hardware support.

**Disproof test:** Train the same compact architecture to 20 words per parameter and again to 2,000 words per parameter, then apply identical post-training 4-bit rounding to both. If both models suffer the exact same quality drop after rounding, then weight information saturation from overtraining is not driving the rounding failure.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| $2ND$ / $6ND$ Transformer FLOPs | Two forward and four backward multiply-add operations per parameter per training token (plus $4LSD$ / $12LSD$ attention FLOPs) |
| Mixed-Precision AdamW State (16–18 B/param) | BF16 weights (2 B), FP32 master weights (4 B), gradients (2–4 B), and FP32 first/second moments (8 B) |
| Activation Checkpointing (Rematerialization) | Discarding intermediate activations and recomputing them in backward (~33% extra FLOPs, $6ND \to 8ND$) to save HBM |
| Effective Parameter Count ($N_{\text{eff}}(N, P)$) | Kumar et al. (ICLR 2025) precision scaling law showing usable capacity flattens around 6–7 bits |
| Overtraining PTQ Trap | Post-training quantization degradation growing with $D/N$ as weights pack more learned bits |
| Block-Wise FP8 + FP32 Promotion | DeepSeek-V3's 1x128 activation scaling, 128x128 weight scaling, and periodic CUDA-core FP32 accumulation every 128 elements |

- **Primary Source:** `research/deep-surveys/transformer-flops-memory-accounting.md`
- **Source SHA-256:** `07166493e0b9059999a04a85e13a9c4281ee504864b0877e8295cbb270492ed0`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab04_transformer_flops_memory_accounting.py`
