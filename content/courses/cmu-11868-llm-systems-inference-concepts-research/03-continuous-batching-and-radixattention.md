# Deep Survey 03: Continuous Batching, Prefix Sharing & RadixAttention

> **Core Limit:** Waiting and Moving Data  
> **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why do short user requests sit idle waiting for one long reply, and why do servers keep re-reading the same opening instructions?

Static batching locks every user in a group until the longest reply ends, leaving finished seats empty while new users wait outside. Checking seats after every single word turn lets finished replies leave immediately and new requests enter right away. Keeping finished opening notes in a shared prefix tree also skips re-reading repeated prompts, unless every user sends a brand-new unique prompt with identical reply length.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Orca replaces request-level batching with iteration-level continuous batching plus selective batching, and SGLang's RadixAttention retains finished KV blocks in a CPU radix tree with LRU leaf eviction, cache-aware scheduling, and overlapped CPU-AI chips execution.

**Why that mechanism works:** Evicting completed requests and admitting queued requests after every single token iteration eliminates straggler padding bubbles, while matching incoming prompts against the radix tree skips redundant prompt-reading compute and KV writes for shared prefixes.

**Why this hits a hard limit (Waiting and Moving Data):** Serving workloads have wide output-length variance and heavy prefix overlap (multi-turn chat, coding agents, few-shot prompts), so eliminating idle straggler waiting and repeated prefix recomputation removes major wasted compute and queueing delay (36.9x throughput in Orca vs. FasterTransformer; 20% to 75% cache hit rate with cache-aware load balancing in SGLang).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Run a synthetic workload where every request generates the exact same number of output tokens and shares zero prompt prefix tokens; if continuous batching and RadixAttention still beat static batching in throughput or prompt-reading time, the straggler-waiting and prefix-reuse explanation is wrong.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Iteration-Level Continuous Batching (Orca)** | swapping finished and waiting requests in and out of batch seats after every single token turn |
| **Selective Batching** | combining weight-heavy layers across mixed-length requests while running attention separately per request |
| **RadixAttention & LRU Leaf Eviction** | storing saved opening notes in a branching prefix tree and dropping the least-used leaves when memory fills |
| **Cache-Aware Load Balancing & Overlapped Scheduling** | sending prompts to the server that already holds their prefix while planning the next batch during AI chips work |

- **Original Course Title:** Deep Survey 03: Continuous Batching, Prefix Sharing & RadixAttention
- **Pinned Primary Source:** `research/deep-surveys/03-continuous-batching-and-radixattention.md` (`sha256: pinned-in-course...`)
