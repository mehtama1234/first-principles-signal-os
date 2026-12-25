# Why Activating Ten Times Fewer Weights Can Still Hit a Hard Memory Wall

> **Core Limit:** Hard Physical Boundary Law · **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a model that uses only a tiny slice of its weights per word still run out of chip memory?

Large text models run into two physical walls as they grow smarter and read longer documents. In a standard dense model, every single word-piece runs through every single weight, so doubling stored knowledge doubles the math required per word. At the same time, remembering long documents of **128,000 to 256,000 word-pieces** stores a huge block of past notes for every active user.

Splitting a model into specialist sub-parts cuts the math per word sharply, yet it does not shrink the chip memory needed to hold the model. Every idle specialist still occupies fast chip memory, and full raw notes from long conversations quickly fill whatever memory remains.

## Why Dense Scaling and Uncompressed History Hit Hard Memory Ceilings

Two hard physical limits collide inside fast chip memory:

- **Weight-to-math lockstep:** In a dense model, knowledge capacity and per-word math are tied together. Growing the model to hold more facts makes every single word proportionally slower and more expensive to compute.
- **Unbounded conversation memory:** Standard cross-word lookup saves full raw notes for every word-piece across every layer and lookup head. Across **128,000 to 256,000 word-pieces** and many simultaneous users, those saved notes overflow fast chip memory, forcing the server to cut batch size down until chips sit mostly idle.

Teams often misread a **30-billion-weight** split-specialist model that activates only **~3 billion weights** per word as having a 3-billion-weight hosting bill. In reality, all **30 billion** weights must stay loaded in fast chip memory at once, and if one specialist receives far more traffic than others, that overloaded chip stalls the whole cluster.

## Why Split Specialists, Compressed Notes, and Hybrid Fixed-Memory Layers Fix the Root Limit

Newer architectures relax the core limit—**Hard Physical Boundary Law** (`boundary_constraint`)—by decoupling stored knowledge from per-word math and shrinking saved conversation memory:

- **Split specialists with bias-based balancing:** A router sends each word-piece to only a small top subset of specialist sub-networks, scaling total knowledge without scaling per-word math. Adjusting small per-specialist bias terms balances traffic evenly across chips without adding a competing penalty that hurts language quality.
- **Compressed saved notes:** Instead of saving full per-head raw notes for every past word, the model compresses each word's notes into a single compact hidden summary list of numbers and expands it mathematically inside the weight multiply during live answering. This cuts per-request saved memory by an order of magnitude. Combining split specialists, compressed notes, and low-precision math trained on **14.8 trillion word-pieces** in **2.664 million chip-hours** (**180,000 chip-hours per trillion**).
- **Hybrid fixed-memory layers:** Replacing most full-history layers with fixed-size running-state layers while keeping only a few full cross-word lookup layers stops memory from growing in lockstep with document length. A **30-billion-total / ~3-billion-active** hybrid model serves **256,000-word-piece** workflows at up to **9x more work per second** than heavier dense baselines at matched responsiveness.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Split-specialist models only pay off when batch concurrency is high enough to spread weight-loading costs across many users, or when compressed notes allow much larger batches to fit in fast chip memory. Meanwhile, fixed-size running states compress long history into constant memory at the cost of exact word-for-word recall across arbitrary spans unless paired with periodic full cross-word lookup layers.

**How to disprove this explanation:** Serve a single user at batch size 1 on a memory-constrained chip where all **30 billion** (or more) specialist weights must still fit in fast chip memory or spill to slower host memory. If the split-specialist model delivers major speedups over a dense model of equal memory footprint under skewed steering, then this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Sparse Mixture-of-Experts (MoE) | Routing each token to top-$k$ specialist sub-networks while keeping all $E$ experts resident in GPU HBM |
| Auxiliary-Loss-Free Load Balancing | Adjusting per-expert router bias terms to prevent straggler GPUs without distorting language-modeling loss (DeepSeek-V3) |
| Multi-Head Latent Attention (MLA) | Compressing per-token Keys and Values into a low-rank latent vector to shrink KV-cache memory by an order of magnitude |
| Hybrid Mamba-Transformer | Combining constant-memory state-space recurrence layers with sparse full-attention layers (NVIDIA Nemotron 3 Nano 30B-A3B) |
| KV-Cache Capacity Wall | Linear $O(L)$ growth of stored Key/Value states across long contexts (128K–256K) that overflows VRAM and collapses batch size |

- **Primary Source:** `research/deep-surveys/moe-latent-kv-and-sparse-long-context.md`
- **Source SHA-256:** `2feb0cfb74be0ad74915f0196c230aa7de717a45da82c1dba14fb66e583df97e`
- **Citations:** UC Berkeley EE 290/194 Fall 2026 (`raw-material/auto-ingested/lecture4.txt`, `lecture6.txt`), DeepSeek-V3 Technical Report (`arXiv:2412.19437`, `raw-material/frontier-sources/02-deepseek-v3-mla-moe-fp8.md`), NVIDIA Nemotron 3 Nano (`raw-material/frontier-sources/05-nemotron-nemo-rl-posttraining.md`).
