# Attention Mechanisms, Transformers, KV-Cache Compression & Mixture of Experts

> **Core Limit:** Waiting and Moving Data  
> **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does generating each new word in a long conversation bottleneck on hauling saved notes from memory rather than multiplying numbers?

Every time a model writes one new word, it must re-read its saved notes for every earlier word from a distant shelf. Hauling those notes down a narrow hallway takes far longer than doing the math on the desk. Shrinking notes into a compact bundle or keeping work on the desk speeds up replies, unless the conversation is tiny and math dominates.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** FlashAttention-3/4 tiles attention inside fast on-chip SRAM with asynchronous pipelining, while Multi-head hidden Attention (MLA) and sparse split-expert shrink saved prompt memory bytes and active weights per token.

**Why that mechanism works:** Keeping score tiles on-chip eliminates writing and re-reading quadratic attention matrices from slow fast chip memory, while compressing keys and values into a low-rank hidden vector and activating only a small subset of experts (37B of 671B in DeepSeek-V3) cuts the bytes moved per generated token.

**Why this hits a hard limit (Waiting and Moving Data):** It directly relieves the memory-bandwidth waiting wall that leaves AI chips number grids cores idle during long-context training and autoregressive decoding.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Profile autoregressive word-by-word writing latency across context lengths from 512 to 32768 tokens under MHA, GQA, and MLA on fixed fast chip memory bandwidth; if cutting saved prompt memory bytes moved per token did not raise word-by-word writing tokens/sec proportionally in the memory-bound regime, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **KV Cache (Key-Value Cache)** | saved notes of past tokens stored on the main memory shelf so they are not recomputed |
| **IO-Aware Tiled Attention (FlashAttention-3/4)** | doing attention in small chunks on the fast desk so full score tables never cross the hallway |
| **Multi-head Latent Attention (MLA)** | compressing all heads' past notes into one compact bundle before storing them on the shelf |
| **Sparse Mixture of Experts (MoE)** | keeping many specialist sub-networks on the shelf but loading only a small active slice per token |

- **Original Course Title:** Attention Mechanisms, Transformers, KV-Cache Compression & Mixture of Experts
- **Pinned Primary Source:** `research/deep-surveys/attention-kv-cache-and-transformers.md` (`sha256: pinned-in-course...`)
