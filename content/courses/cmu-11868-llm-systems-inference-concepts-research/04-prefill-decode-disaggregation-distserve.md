# Separating Prompt Reading from Word Writing Protects User Deadlines

> **Core Limit:** Feedback and Delay · **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can a Busy AI Server Finish Many Requests Yet Still Feel Slow to Users?

An AI server can report high total output per second while users still suffer long freezes before the first word appears or choppy pauses between words. Raw output counts every finished reply even if it missed the user's speed target. What actually matters for interactive apps is **on-time completed work**—requests that meet both the first-word deadline and the between-word deadline (for example, 250 milliseconds per word for human reading or 35 milliseconds per word for fast code streaming).

A server pushing 10 total requests per second can collapse to just 3 on-time requests per second when prompt reading and word-by-word writing fight over the same AI chips. Splitting those two jobs onto separate chip pools eliminates the pauses between them.

## Why Sharing One Chip Pool Makes Reading and Writing Ruin Each Other's Deadlines

Answering a prompt has two stages with opposite hardware demands:

- **Prompt reading is math-heavy:** Reading all input words at once runs huge grid multiplications. Even one long prompt fills up a chip's math circuits completely.
- **Word-by-word writing is memory-wire-heavy:** Generating one new word per user turns big grid multiplications into small single-row reads, so the chip needs a large group of active users just to keep its math circuits busy.

When both stages share the same chips, two structural delays break user deadlines:

1. **Cross-stage freezes:** Starting a new prompt read on a chip that is already writing replies freezes every active writer until the entire prompt finishes reading, causing sharp pauses between words. Holding back a new prompt read behind active writers instead causes long waits before the first word appears.
2. **Forced over-buying:** Sharing one chip pool forces both stages to use the same chip count and splitting layout. Meeting the stricter deadline forces operators to buy extra chips (such as 4× the chip cost) even while the other stage sits underused.

## Why Separate Chip Pools Multiply On-Time Capacity per Chip

Splitting prompt reading and word writing onto separate chip pools directly attacks the fundamental limit of **Feedback and Delay**:

1. **Zero cross-stage freezes:** Dedicated reading pools tune purely for fast first-word delivery. Dedicated writing pools tune purely for smooth word-by-word pacing and are never paused by incoming long prompts.
2. **Independent chip layouts:** Each pool picks its own way to split work across chips. For example, a 2-reader, 1-writer pool can deliver **2× more on-time work per chip** than sharing the same chips. Large selective-expert models take this even further by running narrow splits for prompt reading and wide 320-way expert splits for word writing.
3. **Fast layer-by-layer state handoff:** After reading a prompt, the reading pool sends the saved word states to a writing chip over high-speed links. Because saved states move strictly between matching model layers, placing matching layers on the same machine keeps transfers on ultra-fast chip-to-chip links. Even over slower server bus links on a 175-billion-weight model, sending the saved states takes less time than a single word-writing step.

In verified course benchmarks, separating the two stages delivered **2.0× to 4.48× more on-time completed work per chip** than shared serving (2.0–3.4× for chat, 3.2× for code completion, and 4.5× for summarization), and served up to **7.4× more requests** or met **12.6× tighter deadlines** for over 90% of users. Production cluster planners extend this by dynamically shifting chips between reading and writing pools as traffic changes, paired with asynchronous state-transfer libraries and cache-aware steering.

## Where Separate Pools Stop Working — and How to Disprove It

Splitting pools requires paying two real costs: **holding a second full copy of the model weights** and **sending saved word states across the link**.

- **Tiny clusters and short prompts:** On 1 or 2 chips, or under very light traffic, duplicating model weights and sending saved states over the link can yield less on-time work than sharing chips with chunked prompt reading.
- **Traffic shifts:** A fixed split between reading chips and writing chips leaves one pool idle if traffic suddenly shifts from long-document summaries (reading-heavy) to long chain-of-thought replies (writing-heavy), unless a planner rebalances pools automatically.

**How to disprove this explanation:** Run a workload of very short prompts (where reading a prompt takes less time than writing one word), or link the two pools over a slow network where transferring saved states exceeds the first-word or between-word deadline. If separate pools still beat shared chips on on-time work per chip there, the cross-stage freeze explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **TTFT, TPOT & Goodput (SLOs)** | First-word wait deadline (Time to First Token), between-word deadline (Time Per Output Token), and completed requests/s meeting both. |
| **Prefill vs. Decode (GEMM vs. GEMV)** | Compute-bound parallel prompt reading versus memory-bandwidth-bound word-by-word generation. |
| **Prefill-Decode Disaggregation (DistServe `xPyD`)** | Running `x` dedicated prefill GPU instances and `y` dedicated decode GPU instances with independent parallelism plans. |
| **Bandwidth-Aware Placement (NVLink / InfiniBand)** | Co-locating matching pipeline layers on the same node so layer-by-layer KV transfer stays on fast intra-node interconnects. |
| **NVIDIA Dynamo (Smart Router, Planner, NIXL)** | Datacenter orchestrator providing KV-aware routing, dynamic `xPyD` pool rebalancing, and asynchronous KV transfer. |

- **Pinned Source:** `cmu-11868-llm-systems-inference-concepts-research/research/deep-surveys/04-prefill-decode-disaggregation-distserve.md`
- **Source SHA-256:** `a8d77141f64afa26e97a031bea34a3a4f212aaf9f8662440ef156b7724f37d4a`
- **Verification Lab:** `cmu-11868-llm-systems-inference-concepts-research/labs/lab04_prefill_decode_disaggregation.py`
