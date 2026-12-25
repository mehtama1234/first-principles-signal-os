# Step-by-Step Refilling and Shared Prefix Trees Cut Server Waiting

> **Core Limit:** Waiting and Moving Data · **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does One Long Reply Stall Everyone Else in an AI Server Line?

Older AI servers group incoming user requests into fixed batches and run the entire batch until the single longest reply finishes. Every short reply finishes early yet stays trapped inside its active slot, doing empty padding work while new users wait outside in the queue.

At the same time, chat sessions, coding tools, and document-reading prompts repeat the exact same opening instructions thousands of times. Throwing away saved opening states after each request forces the chips to re-read identical text over and over. Checking slots after every single generated word and keeping finished opening states in a shared branching lookup tree eliminates both forms of waiting.

## Why Fixed Batches and Discarded Prompts Waste Chip Time

Large serving clusters handle tens of thousands of concurrent requests per second (for example, 30,000 requests per second across 2.5 billion daily prompts). Under static request-level batching, two structural delays compound each other:

1. **Straggler bubbles:** Because user replies vary wildly in length, a batch of 16 requests cannot release any finished user or admit any waiting user until the single slowest request emits its stop marker. Active chip slots sit idle on padding steps while queued users wait.
2. **Repeated opening work:** Multi-turn conversations, tool instructions, and shared-document questions reuse long identical openings. Freeing every saved word state the instant a request finishes forces the server to re-run full prompt reading from scratch on the next turn.

## Why Per-Word Scheduling and Prefix Trees Remove Both Delays

Two paired changes directly attack the fundamental limit of **Waiting and Moving Data**:

1. **Step-by-step slot refilling with selective grouping:** Instead of scheduling whole requests, the server schedules **one single generated word at a time**. The instant any user's reply ends, that slot empties and a waiting request enters on the very next word step. Mixing requests at different word positions breaks naive grouped word comparison, so the engine splits only the weight-free word-comparison step per request while still grouping all weight-heavy multiply-and-add and transformation layers across the whole batch. That way, the chip still reads model weights from main memory only once per step. On a 175-billion-weight model, this delivered **36.9× higher completion rate** at the same response speed compared to static batching, and typically delivers roughly **10×** higher work rate in production.
2. **Persistent branching prefix index:** Instead of erasing saved opening states when a request exits, the host computer indexes those chip memory blocks inside a compressed branching prefix tree. When a new prompt arrives, the host walks the tree to find the longest already-saved opening, pins those chip blocks with a reference count, and reads only the new unmatched tail. When chip memory fills up, unreferenced outer branches are dropped in least-recently-used order, so saved prefixes consume only otherwise-idle chip space.
3. **Cache-aware ordering, steering, and overlap:** Sorting waiting requests by matched opening length raises reuse before cold branches get dropped. Across multiple servers, sending each prompt to the server that already holds its opening—instead of blind round-robin spreading—lifted cache hit rate from **20% to 75%** and raised total speed from **82,665 to 158,596 words per second** (+91.9%). Overlapping host tree lookups with active chip execution via asynchronous queues added another **1.3×** speedup by removing host stalls.

## Where Per-Word Refilling and Prefix Trees Stop Working — and How to Disprove It

Both gains depend on **reply-length spread** and **shared opening text**:

- **Zero shared openings:** If every incoming request is a one-off unique prompt with no shared opening text, the prefix hit rate drops toward 0% and the branching tree adds pure host bookkeeping overhead with no saved reading work.
- **Fairness and hot spots:** Always running the longest matched opening first can starve unique prompts under heavy traffic unless bounded by fairness rules. Likewise, always sending a viral system prompt to one server can overload that server unless balanced against live queue depth.

**How to disprove this explanation:** Run a workload where every request produces the exact same number of output words and shares zero opening words. If step-by-step refilling and prefix trees still beat fixed batching in total speed or prompt-reading time, the straggler-waiting and opening-reuse explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **Iteration-Level Continuous Batching (Orca)** | Evicting finished requests and admitting queued requests after every single generated token instead of waiting for the whole batch. |
| **Selective Batching** | Grouping parameter-heavy linear, LayerNorm, and GeLU layers across mixed-length requests while running attention separately per request. |
| **RadixAttention & CPU Radix Tree (SGLang)** | Indexing retained GPU KV-cache blocks in a host-side compressed prefix trie to skip redundant prefill on shared prompt prefixes. |
| **LRU Leaf Eviction** | Keeping unreferenced prefix KV blocks in idle GPU memory and evicting the least-recently-used tree leaves only when memory overflows. |
| **Cache-Aware Load Balancing & Overlapped Scheduler** | Routing prompts to replicas with the longest cached prefix and overlapping CPU scheduling with GPU execution via CUDA streams. |

- **Pinned Source:** `cmu-11868-llm-systems-inference-concepts-research/research/deep-surveys/03-continuous-batching-and-radixattention.md`
- **Source SHA-256:** `2ffe3f65af3a067d426f234f7ba1afd2f1b7192e7d307cf724bd367d9d91b7a2`
- **Verification Lab:** `cmu-11868-llm-systems-inference-concepts-research/labs/lab03_continuous_batching_radix.py`
