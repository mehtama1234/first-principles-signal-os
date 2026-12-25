# Deep Survey: Mixture-of-Experts Serving Tax, Compute-Communication Overlap & Sub-4-Bit / Sparse KV Caches

> **Core Limit:** Waiting and Moving Data  
> **Course:** `mlsys-2026-systems-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why do specialist-routing models run two to three times slower than equal-math dense models, and how do replication, overlap, and compact memory notes close that gap?

Sending each word to only a few specialist tables cuts math steps, yet it creates a heavy traffic jam. Popular specialists get a huge crowd while quiet ones sit empty, and every step must shuffle data across chips. At the same time, long thinking chains pile up memory notes that clog reading bandwidth unless you trim or shrink them smartly. This flips when you copy hot specialists, overlap the shuffle with math, and protect only the most sensitive memory channels.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Demystifying the split-expert Serving Tax quantifies the 2-3x slowdown vs math operations per second-equivalent dense models; CRAFT adds cost-aware hot-expert replication; TokenWeave enables low-batch compute-communication overlap; Kitty (dynamic 2-bit/4-bit channels), SkipKV, and BLASST compress or skip KV memory.

**Why that mechanism works:** Replicating hot experts removes routing skew stalls, fine-grained overlap hides NVLink all-reduce latency inside token math, and channel-sensitive KV compression or block skipping slashes fast chip memory bytes read per reasoning token.

**Why this hits a hard limit (Waiting and Moving Data):** Directly eliminates communication stalls, fragmented small-GEMM underutilization, and linear saved prompt memory bandwidth growth that make sparse split-expert and reasoning serving 2-3x slower than nominal math operations per second predict.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If token routing across experts were perfectly uniform, inter-AI chips all-to-all communication took zero time, and saved prompt memory reads never saturated fast chip memory bandwidth, split-expert models would match math operations per second-equivalent dense latency without CRAFT, TokenWeave, or Kitty.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **MoE Serving Tax (2-3x)** | extra latency from hot-specialist crowds, tiny matrix splits, and cross-chip shuffles |
| **Cost-Aware Expert Replication (CRAFT)** | copying only the busiest specialists onto extra chips when the speedup beats memory cost |
| **Fine-Grained Overlap (TokenWeave)** | hiding cross-chip data shuffles inside small token math steps |
| **Dynamic Channel-Wise Precision Boost (Kitty)** | shrinking most memory notes to 2 bits while keeping sensitive channels at 4 bits |

- **Original Course Title:** Deep Survey: Mixture-of-Experts Serving Tax, Compute-Communication Overlap & Sub-4-Bit / Sparse KV Caches
- **Pinned Primary Source:** `research/deep-surveys/moe-serving-tax-and-kv-compression.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab07_moe_serving_tax_and_kv_compression.py`
