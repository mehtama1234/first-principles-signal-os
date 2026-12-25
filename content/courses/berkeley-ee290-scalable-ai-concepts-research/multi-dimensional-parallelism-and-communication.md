# Why Adding More Machines Can Make AI Training Slower Instead of Faster

> **Core Limit:** Waiting and Moving Data · **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can splitting one big training job across more machines actually stall the whole cluster?

Training a large model requires roughly **16 bytes per weight** in static memory—holding working weights, change signals, high-precision master copies, and update history—plus working memory for active examples. Once that total passes a single **80 GB** AI chip, engineers must split the model across many chips and servers.

Every split frees memory, yet every split creates new synchronization messages between chips. If heavy, frequent messages cross a narrow cable between servers, or if one slow machine holds up a global wait point, adding more machines slows training down instead of speeding it up.

## Why Ignoring the Link Speed Cliff and Idle Bubbles Stalls Clusters

Inside a modern cluster, communication speed drops off a steep cliff at the server wall. Chips inside the same server talk over direct local links at roughly **900 GB/s** bidirectional per chip. Separate servers talk across network cables at roughly **50 to 100 GB/s** per chip—about ten times slower.

Three concrete stalls appear when splits ignore that hardware reality:

- **Heavy per-layer syncs across slow cables:** Splitting each layer's weight table across chips demands two blocking global syncs per layer on every forward and backward pass. Sending those frequent syncs across slower between-server cables freezes math circuits while chips wait for messages.
- **Assembly-chain startup and cooldown bubbles:** Splitting layers sequentially across servers sends only small boundary handoffs, yet if a batch is not cut into enough small chunks, early and late servers sit idle waiting for work to arrive and drain.
- **Stragglers and failures at scale:** At **1,000+ chip** scale, real progress is dragged down by single overheating chips, silent hardware faults, network jams, and frequent checkpoint restarts. In a synchronized cluster, one slow chip forces every other chip to wait.

## Why Matching Five Split Axes to Hardware Links Fixes the Root Limit

High-volume training solves the core limit—**Waiting and Moving Data** (`waiting_or_movement`)—by matching each of five split styles to the link speed it needs:

1. **Keep per-layer splits inside one server:** Tightly linked weight splits stay strictly inside fast **900 GB/s** local links so blocking syncs never hit slower network cables.
2. **Spread state, stages, and specialists across servers with overlap:** Splitting weight-update memory, sequential layer stages, data batches, and specialist sub-networks across servers moves data over **50 to 100 GB/s** links *while* chips are busy doing math, hiding transfer delay.
3. **Feed deep assembly chains with many small chunks:** Breaking each global batch into many micro-chunks shrinks startup and cooldown idle bubbles.

By overlapping cross-server specialist steering and stage transfers with low-precision math, one frontier cluster trained at **180,000 chip-hours per trillion word-pieces**, completing a trillion word-pieces in **3.7 days on 2,048 chips**.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Even a mathematically balanced five-way split breaks down at **1,000+ chip** scale if hardware failures, overheating outlier chips, and network congestion dominate uptime. First-order wire-speed formulas assume identical, fault-free chips and miss the real downtime from checkpoint restarts and stragglers.

**How to disprove this explanation:** Build a cluster where between-server network cables match the **900 GB/s** speed of inside-server links, run with large numbers of micro-chunks per stage, and assume zero hardware faults. If splitting weight tables across servers still creates a major communication stall under those conditions, then the link-speed cliff is not the root cause.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| 5D Parallelism (DP, FSDP/ZeRO, TP, PP, EP) | Five complementary axes for splitting data, optimizer state, layer matrices, pipeline stages, and MoE experts across GPUs |
| Tensor Parallelism (TP) AllReduce | Frequent blocking per-layer weight syncs that must stay inside 900 GB/s intra-node NVLink |
| FSDP / ZeRO-3 State Sharding | Splitting 16 bytes/parameter of static training state across GPUs and gathering weights on demand |
| 1F1B Pipeline Bubble | Idle startup and cooldown time equal to $(N_{\text{PP}} - 1) / (M + N_{\text{PP}} - 1)$ when microbatches $M$ are too few |
| Mean-Time-Between-Failures (MTBF) & Stragglers | Hardware faults, throttling, and tail slowdowns that dominate real goodput at 1,000+ GPU scale |

- **Primary Source:** `research/deep-surveys/multi-dimensional-parallelism-and-communication.md`
- **Source SHA-256:** `cde78e982f71e404dd5ca5846fdea1a65efb936ed3925dabe47ac9f3917f682f`
- **Citations:** UC Berkeley EE 290/194 Fall 2026 (`raw-material/auto-ingested/lecture5.txt`, `lecture7.txt`, `lecture11.txt`), DeepSeek-V3 cluster throughput (`raw-material/frontier-sources/02-deepseek-v3-mla-moe-fp8.md`).
