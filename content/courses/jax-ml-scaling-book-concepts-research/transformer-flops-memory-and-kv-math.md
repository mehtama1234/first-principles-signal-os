# Training State and Saved Activations Multiply Model Memory by Eight to Fifteen Times

> **Core Limit:** Hard Physical Boundary Law · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a 70-billion-parameter model that weighs 140 gigabytes on disk crash with out-of-memory errors even across multiple 80-gigabyte chips during training?

Storing a model's 16-bit weights takes only 2 bytes per parameter—140 billion bytes for a 70-billion-parameter model. Training that same model in standard mixed precision requires far more than the weights alone.

For every single parameter, the chip must keep 2 bytes for 16-bit working weights, 4 bytes for 32-bit master weights, 2 to 4 bytes for gradients, and 8 bytes for two 32-bit update-tracking tables. That adds up to 16 to 18 bytes per parameter—roughly 1.12 to 1.26 trillion bytes for a 70-billion-parameter model before storing a single intermediate layer result. Because fast chip memory is a hard physical cliff, exceeding 80 billion bytes per chip crashes the run immediately.

## Naive Two-Byte Planning Triggers Instant Capacity Crashes

Multiplying parameter count by 2 bytes misses two massive memory consumers that dominate real clusters:

1. **Forward activation scratchpads during training:** Computing backward gradients requires remembering intermediate layer outputs. That activation memory grows linearly with batch size, prompt length, model depth, and hidden width—often dwarfing static weight memory on long prompts or large batches.
2. **Growing saved prompt history during live serving:** Each active user conversation stores key and value vectors across every layer and every past word. Under long prompts and bursty traffic, saved history overflows chip memory and triggers eviction thrashing—the single most common hard failure mode in live serving clusters.

On the math side, a dense model performs roughly 2 math operations per parameter per word in the forward pass and 4 in the backward pass—6 total per training word—plus a quadratic attention term that becomes significant once prompt length grows large compared to model width.

## Checkpointing, Weight Splitting, and Compressed Attention Keep Work Under the Memory Cliff

Exact byte accounting lets engineers stay safely inside the hard chip-memory ceiling using three direct levers:

1. **Discard and recompute intermediate activations.** Saving only layer boundaries and recomputing intermediate values during the backward pass cuts activation memory by 5x to 10x at the cost of one extra forward pass—about 33 percent extra math (raising 6 operations per weight-word to 8). Counterintuitively, this often speeds up total training because the freed memory allows larger batches past the chip's speed balance point.
2. **Split static training state across chips.** Dividing weights, gradients, and update tracking tables across chips brings the 1.12 to 1.26 trillion byte static footprint under each chip's 80-gigabyte wall.
3. **Compress saved prompt history and activate sparse weights.** Grouping attention heads or compressing keys and values into a low-rank vector cuts serving history memory by 8x to 28x. Meanwhile, a sparse split-expert architecture with 671 billion total parameters and only 37 billion active per word decouples model knowledge capacity from per-word math—completing 14.8 trillion training words in 2.788 million chip-hours.

This directly obeys a **Hard Physical Boundary Law**: exact byte accounting across static state, activations, and saved history prevents hard capacity crashes.

## Where This Stops Working — and How to Disprove It

When training uses memory-light weight updaters (such as plain gradient descent without momentum, 8-bit update tables, or split 8-bit states) or tiny serving batches, the 8x to 9x static memory multiplier shrinks substantially. The 6-operations-per-weight-word rule also omits quadratic attention math, which becomes large once prompt length exceeds roughly 6 times the model width.

**Disproof test:** Sum static mixed-precision training state (16 bytes per parameter) plus forward activations for a 70-billion-parameter dense model at a 1-million-word batch, and compare against a single 80-gigabyte chip and an 8-chip 640-gigabyte server. If the training state and activations fit inside one 80-gigabyte chip without splitting across chips or recomputing activations, then the memory-capacity boundary explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| $6ND$ Training FLOP Rule ($8ND$ with Remat) | ~2N forward + 4N backward FLOPs per training token (+ $4 L d_{\text{model}}$ attention FLOPs per layer) |
| Mixed-Precision AdamW State (16–18 B/param) | BF16 weights (2 B), FP32 master weights (4 B), gradients (2–4 B), and two FP32 Adam moments (8 B) |
| Activation Checkpointing (Rematerialization) | Dropping intermediate activations and recomputing them in backward (5x–10x HBM cut for ~33% extra FLOPs) |
| Grouped-Query Attention (GQA) & MLA | Compressing serving KV-cache state by 8x–28x (DeepSeek-V3 `arXiv:2412.19437`) |
| Sparse MoE (671B Total / 37B Active) | DeepSeek-V3's decoupling of parameter capacity from per-token FLOPs (14.8T tokens in 2.788M H800 hours) |

- **Primary Source:** `research/deep-surveys/transformer-flops-memory-and-kv-math.md`
- **Source SHA-256:** `767e654ea0882abfaeb1e3b74941b9167c0e836c205acbac89100c72a50183d6`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab04_transformer_flops_memory_kv.py`
