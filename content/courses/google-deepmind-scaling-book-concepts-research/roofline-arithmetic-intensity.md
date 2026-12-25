# Deep Survey: Rooflines, Critical Batch Size & Hardware Utilization

> **Core Limit:** Waiting and Moving Data  
> **Course:** `google-deepmind-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a chip with twice the math speed finish a small job in the exact same time as an older chip?

A fast kitchen still finishes slowly when cooks spend most of their time making trips to the pantry. If you bundle many orders together, each trip feeds many meals and the wait disappears. When the group of orders stays too small, however, extra cooking speed sits idle because pantry delivery sets the pace.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Compute the speed-vs-memory ceiling ratio (peak math rate divided by memory bandwidth) to size the batch or shrink weight bytes per reuse before upgrading compute silicon.

**Why that mechanism works:** Bundling more tokens per weight load or halving weight bytes per parameter raises the arithmetic work performed per byte fetched from memory until the math units stay continuously fed.

**Why this hits a hard limit (Waiting and Moving Data):** It removes idle compute cycles spent stalling on fast chip memory data transfers, directly addressing the physical movement ceiling between memory and math units.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If doubling batch size from 16 to 64 tokens while keeping model weights fixed on fast chip memory fails to reduce per-token latency by roughly 3-4x in the memory-bound regime, then fast chip memory byte movement was not the active bottleneck.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Arithmetic Intensity** | math work done per byte carried from the pantry |
| **Critical Batch Size** | the smallest bundle of orders that eliminates pantry wait |
| **Roofline Model** | the ceiling set by the slower of pantry delivery and kitchen speed |
| **Weight-Only Quantization (W4A16)** | packing pantry crates tighter without speeding up the oven so wait drops |

- **Original Course Title:** Deep Survey: Rooflines, Critical Batch Size & Hardware Utilization
- **Pinned Primary Source:** `research/deep-surveys/roofline-arithmetic-intensity.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_roofline_arithmetic_intensity.py`
