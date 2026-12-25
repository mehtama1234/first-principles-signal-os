# Sharing One Chip Pool Between Prompt Reading and Reply Writing Spikes Tail Delay

> **Core Limit:** Feedback and Delay · **Course:** `google-deepmind-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a single long prompt make replies stutter for every other user on the same server even when average load looks moderate?

Interactive text serving enforces two separate speed promises at once: how fast the first word appears after a user hits send, and how steadily each following word streams onto the screen. The first promise is controlled by math-heavy prompt reading; the second is controlled by memory-bandwidth-heavy word-by-word writing.

When both jobs share the same pool of chips, a single 8,000-word prompt locks the math circuits for hundreds of milliseconds. Every other user currently receiving words on those chips freezes mid-sentence until that long prompt finishes.

## Optimizing Average Output Speed Hides Severe User Stutter

Serving systems face a sharp tradeoff between per-user speed and total chip output:
- **Fastest per-user reply speed** comes from small batches (down to 1 user) and splitting weights across more chips to multiply combined memory bandwidth—until cross-chip wire syncs overtake memory reads.
- **Highest total words per chip** comes from large batches past the chip's balance point and minimal weight splitting, so every weight read serves many users without cross-chip sync overhead.

When a shared pool runs both prompt reading and reply writing together, teams often celebrate 60 percent average chip activity while worst-case wait times for the first word spike past 4 seconds and active replies stutter. Even breaking long prompts into smaller chunks only bounds each individual stall; it still forces both stages onto one shared chip-splitting layout and steals memory and compute from active reply batches whenever prompt bursts arrive.

## Splitting Prompt Reading and Reply Writing Into Dedicated Pools Protects Both Speed Targets

The fix is to judge serving systems by **on-time completed work**—the highest request rate where more than 90 percent of users meet BOTH the first-word target and the per-word target—and to separate the two stages onto dedicated chip pools:

1. **Match each pool's chip layout to its physical bottleneck.** Prompt-reading pools use low cross-chip splitting and high batching to saturate math circuits. Reply-writing pools use wider weight or expert splitting to maximize memory bandwidth per generated word. For example, production deployments of a 671-billion-parameter split-expert model split clusters into 32-chip (4-server) prompt-reading units and 320-chip (40-server) reply-writing units so each reply chip can host one routed expert at low per-word delay.
2. **Hand off saved prompt history over fast links—or pool it across cluster memory.** Benchmarks show that separating prompt reading from reply writing and transferring saved prompt history over fast inter-chip links lets a cluster serve up to 7.4x more requests—or meet 12.6x tighter speed targets—than shared-pool baselines. Pooling idle host memory and solid-state drives as a shared saved-history tier also avoids recomputing shared system prefixes across multi-turn sessions.

This directly controls **Feedback and Delay**: isolating heavy prompt bursts prevents cross-stage queuing interference from breaking live user feedback loops.

## Where This Stops Working — and How to Disprove It

Separating pools introduces two real failure modes. First, the prompt-reading pool must physically copy the finished saved history over the network to the reply-writing pool; on small clusters with slow cross-server links or very short prompts, that handoff delay can erase the gain. Second, if traffic shifts sharply between prompt-heavy search jobs and long reasoning replies, a fixed chip split strands one pool idle while the other builds a queue, requiring elastic pool rebalancing.

**Disproof test:** Run a mixed workload containing 4,000-word prompts alongside active reply streams under strict targets (500 milliseconds to first word and 50 milliseconds per word) on both a shared pool and a split pool with the exact same total chip count. If the shared pool achieves equal or higher on-time request rate than the split pool, then cross-stage interference is not limiting live serving.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| TTFT & TPOT | Time to First Token (prefill latency) and Time Per Output Token (decode step latency) |
| Goodput (DistServe, OSDI 2024) | Maximum request rate where >90% of requests simultaneously satisfy both TTFT and TPOT SLAs (up to 7.4x requests or 12.6x tighter SLOs) |
| Prefill-Decode Disaggregation | Assigning separate chip pools and parallelism layouts to prefill and decode with fast KV-cache transfer |
| Mooncake KVCache-Centric Tier | Pooling underutilized cluster CPU DRAM and SSDs as a shared KV-cache prefix store |
| DeepSeek-V3 Disaggregated Units | Minimum 4-node (32-GPU) prefill units paired with 40-node (320-GPU) decode units |

- **Primary Source:** `research/deep-surveys/serving-latency-throughput-disaggregation.md`
- **Source SHA-256:** `4dd731e358b30450549fce05567e4406f9c17642cad1a6608e8653dea0d91ea6`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab07_serving_latency_throughput_disaggregation.py`
