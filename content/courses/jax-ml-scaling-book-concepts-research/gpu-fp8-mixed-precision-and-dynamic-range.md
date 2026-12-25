# FP8 Mixed-Precision Training, Dynamic Block Scaling & Memory-Bandwidth Relief

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a single giant activation spike turn ordinary neural weights into zeros under 8-bit math unless each small tile gets its own scale?

An eight-bit number format only has a tiny budget of 256 tick marks on its ruler. When one giant spike stretches the ruler for an entire number grids, ordinary small numbers shrink below the smallest tick mark and vanish to zero. Giving each small tile its own separate ruler isolates the spike, unless numbers are already tightly clustered.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Fine-grained FP8 mixed-precision training pairs E4M3 (forward) and E5M2 (gradients) with per-tile/block dynamic scaling (e.g., 1x128 activation tiles and 128x128 weight blocks) and FP32 accumulation.

**Why that mechanism works:** Localizing each scaling factor to a small block prevents a single 100x outlier channel from stretching the dynamic range of the entire number grids, keeping normal activations inside representable FP8 mantissa ticks while still delivering 2x number grids Core throughput and 2x bandwidth savings.

**Why this hits a hard limit (Hard Physical Boundary Law):** It overcomes the narrow 8-bit numeric boundary that causes naive per-number grids FP8 runs to underflow and diverge mid-training (validated over 14.8T tokens in DeepSeek-V3, arXiv:2412.19437).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Quantize a Transformer activation vector with 99% unit-normal values and 1% 100x outlier channels into simulated E4M3 FP8 using per-number grids scaling versus block-size-32 scaling; if block-wise scaling did not cut normal-entry MSE by >10x relative to per-number grids scaling, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **FP8 E4M3 vs. E5M2** | two 8-bit budgets trading finer tick marks (forward) against wider range (gradients) |
| **Per-Tile / Block-Wise Dynamic Scaling** | giving each small tile its own scaling ruler so one spike cannot zero out the whole number grids |
| **FP32 Tensor Core Accumulation** | adding up low-precision products inside a high-precision running sum to prevent drift |
| **Activation Outlier Crest Factor** | how many times taller the biggest spike is than typical values in the same block |

- **Original Course Title:** FP8 Mixed-Precision Training, Dynamic Block Scaling & Memory-Bandwidth Relief
- **Pinned Primary Source:** `research/deep-surveys/gpu-fp8-mixed-precision-and-dynamic-range.md` (`sha256: pinned-in-course...`)
