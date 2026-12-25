# Deep Survey 02: split-expert, Multi-Head hidden KV & Sparse Long-Context Architectures

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can activating only a tiny slice of a model still hit a hard memory wall on long tasks?

Calling only a few specialists per question saves work, but every specialist still needs space on the shelf. On long conversations, saving full raw notes for every past word fills the shelf fast unless you keep a compact summary instead. If only one person asks a question at a time, a crowded shelf of dormant specialists still slows you down.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** DeepSeek-V3 combines sparse Mixture-of-Experts with auxiliary-loss-free load balancing and Multi-Head hidden Attention (MLA), while Nemotron 3 Nano pairs split-expert with hybrid Mamba-Transformer layers.

**Why that mechanism works:** MLA compresses per-token Keys and Values into a single low-rank hidden vector and Mamba layers replace growing caches with fixed-size recurrent state, shrinking per-request KV memory by an order of magnitude while split-expert routes each token to only a subset of weights.

**Why this hits a hard limit (Hard Physical Boundary Law):** Relaxes the boundary_constraint of finite AI chips fast chip memory capacity that otherwise caps long-context batch concurrency and forces dense parameter-compute coupling.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If serving runs at batch size 1 on a AI chips too small to hold all sparse expert weights in VRAM, split-expert yields little latency advantage over a dense model of equal memory footprint and can degrade under expert routing skew.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Mixture-of-Experts (MoE)** | routing each token to a few specialists while keeping all specialists on the shelf |
| **Multi-Head Latent Attention (MLA)** | saving a compact low-rank summary instead of full per-head past notes |
| **Auxiliary-Loss-Free Load Balancing** | steering traffic evenly across specialists via bias nudges without distorting the main goal |

- **Original Course Title:** Deep Survey 02: MoE, Multi-Head Latent KV & Sparse Long-Context Architectures
- **Pinned Primary Source:** `research/deep-surveys/moe-latent-kv-and-sparse-long-context.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_moe_latent_kv_and_sparse_long_context.py`
