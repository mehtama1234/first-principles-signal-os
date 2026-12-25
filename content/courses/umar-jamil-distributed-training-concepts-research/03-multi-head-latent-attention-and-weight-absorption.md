# Deep Survey 03: Shrinking Saved Attention Notes With Weight Absorption

> **Core Limit:** Waiting and Moving Data  
> **Course:** `umar-jamil-distributed-training-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a memory-saving trick that speeds up text generation actually waste memory if you copy it straight into training?

When generating text one word at a time, you must read a huge folder of past notes from slow memory on every step. Merging two lookup tables lets you store one tiny summary note per word instead of a full folder per head. That cuts slow memory reads when generating text. During training, however, you must save the full expanded notes for the backward pass, so merging the tables early inflates saved memory instead. You switch to explicit expansion during training and merge only for generation.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Separated MLA into explicit up-projection (forward) for training, weight absorption (absorb_mla_weights + forward_absorbed) for word-by-word writing, and hidden AllGather (Laga) for sequence-parallel training.

**Why that mechanism works:** Absorbing W_UK into W_Q and W_UV into W_O shrinks cached KV vectors from n_heads * (d_k + d_v) down to a single shared hidden (kv_lora_rank + qk_rope_head_dim), cutting fast chip memory cache reads ~32x during word-by-word writing while Laga avoids saving n_heads * kv_lora_rank activations during training.

**Why this hits a hard limit (Waiting and Moving Data):** Autoregressive word-by-word writing is limited by moving cached KV bytes from fast chip memory, while distributed training is limited by both interconnect movement and activation memory.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Measure peak activation memory during backward pass of forward_absorbed vs explicit forward at DeepSeek-V3 dimensions (n_heads=128, kv_lora_rank=512); if forward_absorbed uses less activation memory than explicit forward, the training memory trap is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Multi-Head Latent Attention (MLA)** | compressing keys and values into one shared low-rank note per token |
| **Weight Absorption** | merging up-projection matrices into W_Q and W_O so word-by-word writing reads only the compact hidden |
| **Laga (Latent All-Gather Attention)** | communicating the compact hidden across ranks and expanding locally to avoid the 20-34% training memory spike |

- **Original Course Title:** Deep Survey 03: Shrinking Saved Attention Notes With Weight Absorption (MLA)
- **Pinned Primary Source:** `raw-material/frontier-sources/mla-weight-absorption-and-laga-sp.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab03_multi_head_latent_attention_and_weight_absorption.py`
