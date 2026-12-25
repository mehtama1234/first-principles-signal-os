# Why Models That Do Fewer Math Steps per Word Still Run Two to Three Times Slower

> **Core Limit:** Waiting and Moving Data · **Course:** `mlsys-2026-systems-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Do Specialist-Picked Models Run Two to Three Times Slower Than Equal-Math Dense Models?

Modern frontier language models split their weight tables into dozens of separate specialist sub-networks so each word only activates a tiny slice of the total weights. On paper, doing fewer math steps per word should make answering much faster.

In real servers, those routed models run `2` to `3` times slower than dense models that perform the exact same number of math steps. Cutting math count does not cut the cost of moving data, balancing uneven crowds across chips, or reading giant saved-prompt memory notes during long reasoning chains.

## Why Uneven Traffic, Cross-Chip Shuffles, and Growing Reasoning Notes Break the Speedup

Three physical bottlenecks erase the theoretical math savings:
1. **Hot-specialist crowds and tiny table splits:** Real user tokens do not spread evenly across specialists. A few popular specialists get flooded while cold ones sit idle, forcing every chip to wait on the slowest straggler. Splitting a batch across dozens of specialists also chops one big, fast table multiply into dozens of tiny, underused operations.
2. **Cross-chip communication tax:** Shuffling tokens across chips adds roughly `20%` overhead even over fast chip-to-chip links, and existing overlap schemes stay switched off by default in serving engines because fast-response steps process too few tokens to hide coarse transfers.
3. **Growing saved-memory transfer wall:** Long step-by-step reasoning chains grow saved prompt-and-thought memory steadily with every new word. Uniformly crushing all saved memory down to `2` bits ruins long-context reasoning accuracy, while naively dropping older tokens breaks reasoning quality when word-matching weights shift.

## Why Selective Replication, Fine-Grained Overlap, and Channel-Sensitive Compression Reclaim Speed

All three slowdowns hit the same **Waiting and Moving Data** limit: moving tokens between chips and streaming huge saved-memory tables out of chip memory dwarf the raw math count.

Five targeted systems fixes attack each part of that movement tax:
1. **Cost-aware hot-specialist replication:** Copy only the busiest specialists onto extra chips when the load-balancing speedup outweighs the extra memory and copy cost, smoothing out straggler stalls without duplicating every specialist.
2. **Fine-grained token-level overlap:** Hide chip-to-chip transfer wait times directly inside small token-level math stages so overlap works even at fast-response serving batch sizes.
3. **Mixed-precision saved memory:** Rank saved key channels by sensitivity, promoting only a small sensitive fraction to `4` bits while storing bulk channels in `2` bits with matched memory layouts—cutting memory traffic near `2`-bit levels with near-zero drop in reasoning quality.
4. **Selective memory skipping and block thresholding:** Skip writing redundant memory notes during verbose reasoning chains, and skip low-contribution word-matching blocks using a single fixed threshold with zero retraining.
5. **Wide multi-node expert layouts:** Combining dedicated cross-chip transfer, load balancing, and two-batch overlap on a `96`-chip `H100` deployment of `DeepSeek-V3` reaches `52.3` thousand input tokens per second and `22.3` thousand output tokens per second per node—roughly `5x` naive multi-chip splitting.

## Where Routed Serving Stops Working — and How to Disprove the Movement-Tax Claim

Routed specialist models only beat dense models in cost per word when enough concurrent users run at once to share the cost of loading specialist weights and shuffling data across chips. At very small batch sizes or under unchecked traffic skew, dense models still win on speed and simplicity. Uniform `2`-bit memory compression without dynamic protection for sensitive channels also collapses long-context reasoning accuracy.

**Disproof test:** Run a routed specialist model under perfectly uniform traffic across all specialists with zero cross-chip transfer time and unlimited memory-read speed. If it still runs `2` to `3` times slower than an equal-math dense model under those ideal conditions, the movement-and-skew explanation is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **MoE Serving Tax (`2–3×`)** | Extra latency from hot-expert skew, fragmented tiny GEMMs, and cross-chip all-to-all shuffles |
| **Cost-Aware Expert Replication (`CRAFT`)** | Copying only the busiest experts onto extra GPUs when speedup beats memory and copy cost |
| **Fine-Grained Overlap (`TokenWeave`)** | Hiding NVLink all-reduce latency inside low-batch token compute pipelines |
| **Dynamic Channel-Wise Precision Boost (`Kitty`)** | Storing bulk KV channels at `2`-bit while keeping sensitive Key channels at `4`-bit |
| **Selective KV Skipping & Blocked Sparsity (`SkipKV` / `BLASST`)** | Skipping redundant chain-of-thought KV writes and thresholding low-weight attention blocks |

- **Pinned Source:** `mlsys-2026-systems-concepts-research/research/deep-surveys/moe-serving-tax-and-kv-compression.md`
- **Source SHA-256:** `eb8df3ec9d3595c23060dbd5cd2a018e7843b8731844c877511290a84f33077f`
