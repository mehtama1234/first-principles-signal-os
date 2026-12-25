# Why Reading One Long Prompt Makes Every Other User's Chat Stutter

> **Core Limit:** Waiting and Moving Data · **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can one user pasting a huge document cause slow, jerky replies for every other user on the same server?

Answering a text prompt splits into two physically opposite jobs. First, the server reads the entire input prompt in parallel, which keeps the AI chips' math circuits fully busy. Second, the server writes the reply one word-piece at a time, which reads all model weights and saved prompt memory from fast chip memory on every single step and waits almost entirely on memory speed.

Putting both jobs onto the same shared pool of AI chips makes them collide. Every time someone pastes a long document, reading that prompt hogs the math circuits and freezes active word-by-word replies for everyone else.

## Why Sharing One Chip Pool and Relying on a Single-Core Router Breaks

Two distinct waiting choke points stall shared serving clusters:

- **Phase collision on shared chips:** Prompt reading prefers fewer chips working together so they waste less time talking across links. Word-by-word writing prefers larger batches and more chips pooled together to combine memory wire speed. Sharing one chip pool forces a bad compromise: long prompts stall ongoing replies, while writing steps leave math circuits underused.
- **Host-side scheduling starvation:** Even when AI chips have plenty of spare room, a slow front-desk scheduler running on the host processor can cap the whole server. In a March 2026 high-concurrency stress test, one serving engine finished **16,369 requests** at **363.76 requests per second** (**0.414 seconds** average wait, spreading across **251.12%** of host processor capacity, about 2.5 cores). A rival engine finished only **6,750 requests** at **150.00 requests per second** (**1.013 seconds** average wait) because its single-threaded router hit a **127.09%** single-core host choke point and starved the AI chips.

## Why Separate Pools, Fast Memory Handoffs, and Paged Prefix Reuse Fix the Root Limit

Modern serving stacks attack the core limit—**Waiting and Moving Data** (`waiting_or_movement`)—by untangling both chip phases and memory layout:

- **Separate reading and writing pools:** Splitting the cluster into dedicated prompt-reading workers and word-writing workers lets each pool choose its own chip grouping. Long prompts no longer freeze active chats. Once reading finishes, the server sends the saved prompt memory across a high-speed direct chip-to-chip network to a writing worker.
- **Non-contiguous memory pages and shared prefix trees:** Splitting saved prompt memory into fixed-size pages stops wasted memory gaps so more active chats fit at once. Storing common opening prompts in a shared prefix tree lets multi-turn chats and shared system instructions reuse already-read memory instead of computing it again.
- **Multi-core host steering:** Removing single-core locks on the host dispatcher keeps requests flowing fast enough to keep both chip pools fed.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Splitting reading and writing into separate pools only wins when handoff transfer time is smaller than the stall it avoids. If all incoming prompts are tiny (**64 word-pieces or fewer**) so reading finishes in under a millisecond, or if saved prompt memory must cross a slow standard network that takes longer than re-reading the prompt, separation adds delay without helping.

**How to disprove this explanation:** Serve mixed short and long prompts on two equal-sized clusters—one shared pool and one split pool linked by a high-speed direct network. If the shared pool meets both time-to-first-word and time-between-words targets with equal or fewer chips, or if splitting still wins over a slow network where transfer exceeds reading time, then this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Prefill & Decode Phases | Compute-bound parallel prompt reading (governs TTFT) vs. memory-bandwidth-bound token generation (governs ITL) |
| Prefill-Decode Disaggregation (NVIDIA Dynamo 1.0) | Splitting serving clusters into separate prefill and decode GPU pools linked by RDMA KV-cache transfer |
| PagedAttention (vLLM) | Storing KV caches in fixed-size non-contiguous VRAM pages to eliminate fragmentation and raise concurrency |
| RadixAttention (SGLang) | Organizing cached KV blocks in a prefix tree so shared prompts and multi-turn histories avoid recomputation |
| Host-CPU / Python GIL Bottleneck | Single-threaded host request routing saturating one CPU core and starving GPUs under high concurrency (`sglang#21061`) |

- **Primary Source:** `research/deep-surveys/disaggregated-inference-and-kv-serving.md`
- **Source SHA-256:** `f1d559bb632b6f1dc686794fdc24d5ba59373349edc0b52ff9da35e14d8a8ea6`
- **Citations:** UC Berkeley EE 290/194 Fall 2026 (`raw-material/auto-ingested/syllabus-f2026.txt`, L18–L20; `lecture2.txt`), NVIDIA Dynamo 1.0 GA (GTC 2026), vLLM vs. SGLang high-concurrency benchmark `sglang#21061` (`raw-material/frontier-sources/06-dynamo-vllm-sglang-inference.md`).
