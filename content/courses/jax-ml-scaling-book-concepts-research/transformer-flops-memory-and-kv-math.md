# Transformer math operations per second, Activation Checkpointing & KV-Cache Accounting

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a 70-billion-parameter model that weighs 140 gigabytes on disk crash with out-of-memory errors even across multiple 80-gigabyte chips during training?

Storing a model's weights is just holding the final blueprint, while training also keeps high-precision master copies, gradient notes, and a two-part weight-update ledger plus a huge scratchpad of intermediate layer results. Those extra records push memory past the chip ceiling by eight to fifteen times. Dropping parts of the scratchpad to recompute later trades extra math for fitting inside memory, unless you shard across more chips.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Mixed-precision AdamW accounting tracks 16-18 bytes/parameter plus O(batch * seq * layers * d_model) activations, mitigated by activation checkpointing (remat), FSDP splitting across chips, and MLA/split-expert compression.

**Why that mechanism works:** Accounting for FP32 master weights (4B), BF16 weights (2B), gradients (2-4B), two FP32 Adam moments (8B), and saved activations reveals exact fast chip memory ceilings before launch, while activation checkpointing cuts scratchpad memory 5-10x for ~33% extra math operations per second.

**Why this hits a hard limit (Hard Physical Boundary Law):** It prevents out-of-memory crashes and reveals why large-scale training and long-context serving require splitting across chips, rematerialization, or compressed KV states (like DeepSeek-V3's MLA + 671B/37B split-expert in arXiv:2412.19437).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Sum static mixed-precision AdamW state (16 bytes/param) plus forward activations for a 70B dense Transformer against an 80 GB chip fast chip memory ceiling; if training state fit inside 80 GB without splitting across chips or rematerialization, the capacity-boundary explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **6ND Training FLOP Rule** | about 2N forward plus 4N backward math operations per parameter per training token |
| **Mixed-Precision AdamW State (16-18 B/param)** | the BF16 blueprint plus FP32 master weights, gradients, and two Adam ledger tables |
| **Activation Checkpointing (Rematerialization)** | dropping intermediate scratchpad number grids and recomputing them in backward to stay under the fast chip memory ceiling |
| **Multi-head Latent Attention (MLA) & MoE** | compressing the serving KV scratchpad and activating only a small slice of weights per token |

- **Original Course Title:** Transformer FLOPs, Activation Checkpointing & KV-Cache Accounting
- **Pinned Primary Source:** `research/deep-surveys/transformer-flops-memory-and-kv-math.md` (`sha256: pinned-in-course...`)
