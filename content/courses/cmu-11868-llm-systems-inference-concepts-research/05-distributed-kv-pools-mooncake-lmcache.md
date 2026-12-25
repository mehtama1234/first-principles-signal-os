# Shared Multi-Tier Memory Pools Replace Repeated Prompt Reading

> **Core Limit:** Waiting and Moving Data · **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Should a Cluster Fetch Saved Prompt States Instead of Re-Reading Long Texts?

When thousands of users ask questions about the same long documents, codebases, or multi-turn chats, saving every past word's intermediate state inside one AI chip's local memory quickly overflows. A single AI chip running a large reasoning model at 2,625 words per second generates roughly 68.6 kilobytes of saved word states per word—about **15 terabytes per day** on one chip alone, and hundreds of terabytes to petabytes across a full cluster.

When a chip runs out of local space and drops those saved states—or when a follow-up request lands on a different server—the cluster is forced to re-read the entire long text from scratch. Moving saved states into a shared multi-tier pool across cheaper host memory, solid-state drives, and remote servers lets any worker pull them back in milliseconds, trading heavy quadratic re-reading for fast data movement.

## Why Isolated Per-Chip Memory Forces Quadratic Re-Reading

Reading a prompt of length $M$ requires comparing every word against every earlier word, so the math cost grows with the square of the length ($M^2$). When $N$ opening words have already been read and only $s$ new words arrive, loading the saved states for those $N$ words cuts the remaining work down to $M \cdot s$.

Keeping saved states trapped inside a single AI chip's tiny fast memory breaks reuse in two ways:
1. **Capacity overflow:** High-speed chip memory costs an order of magnitude more per gigabyte than ordinary server memory, so local chip space can only retain a tiny fraction of active conversations.
2. **Extra copy loops:** Older offloading setups inside each serving worker bounced saved states through multiple intermediate host buffers (chip A to local host A to remote pool to local host B to chip B), burning memory-wire bandwidth on redundant copies while stalling live answering loops.

## Why Zero-Copy Shared Pools, Selective Blending, and Compression Cut Wait Times

Pooled distributed storage directly attacks the fundamental limit of **Waiting and Moving Data** by aligning hardware tiers with what each job costs:

1. **Three-tier shared pool with direct network transfers:** High-math chips handle prompt reading, high-bandwidth chips handle word-by-word writing, and ordinary server memory (costing roughly \$0.15 per hour per terabyte versus \$2 per chip-hour on an 8-chip node) stores massive shared state pools. A dedicated zero-copy transfer engine streams saved states directly across multiple high-speed network cards—reaching **87 gigabytes per second** on 4×200-gigabit links and **190 gigabytes per second** on 8×400-gigabit links for a 40-gigabyte, 128,000-word context—and spins up new 500-gigabyte storage nodes in under 80 seconds.
2. **Decoupled zero-copy host service:** Separating saved-state management into its own shared host service removes intermediate copies (`chip A -> shared host pool -> chip B`), avoiding interference with active workers. In course benchmarks on a 70-billion-parameter model, host-and-disk offloading cut average first-word wait from **1.63 seconds down to 0.15 seconds** (**10.8× faster**) while lifting word-writing speed from 11.64 to 25.59 words per second (**2.19×**). On a 235-billion-parameter multi-expert model with 380 users, average first-word wait dropped from **0.80 seconds to 0.33 seconds** (**2.4× faster**).
3. **Selective cross-chunk repair and streaming compression:** Standard opening-text caching fails when a search step retrieves two documents in a new order, because gluing two separately saved states together misses cross-references between them. Recomputing just a tiny slice of words per layer repairs those cross-references and speeds up first-word wait by **2× to 4×** (3× on multi-document question benchmarks) without hurting answer quality. On slower network links, compressing saved states across neighboring words and layers shrinks transfer size by **3× to 10×** and speeds up delivery by **2× to 8×**.

At production scale, these economics are steep: even a **1.06% cache hit rate** pays for tier-2 storage, and a 10% hit rate across 1,000 nodes saves roughly **\$29 million net** over three years (\$33 million in saved chip compute minus \$4 million in storage). In production deployment, pooled state sharing lifted throughput by **+75%**, increased on-time request capacity by up to **498%**, and cut chip compute costs by **29% to 61%**.

## Where Shared Memory Pools Stop Working — and How to Disprove It

Shared pools only win when **fetching saved states across wires is faster and cheaper than re-reading the text locally**:

- **Slow network links:** If the bytes per word divided by effective wire speed equals or exceeds the local prompt-reading time per word, fetching remote states takes longer than simply re-reading the text on the chip.
- **One-shot unique prompts:** If prompt reuse falls below the economic break-even hit rate (around 1.06% in the course cost model), pooled storage adds metadata and hardware cost without recouping chip math.
- **Aggressive lossy shortcuts:** Over-compressing saved states or gluing separate document chunks together without selective cross-chunk repair degrades factual and format-sensitive answers. Also, standard chat APIs omit application hints on how long a text will be reused, leaving backends guessing which blocks to keep or drop.

**How to disprove this explanation:** Throttle the link bandwidth between the storage pool and the AI chips until transfer time per word exceeds local reading time per word, or feed 100% unique one-shot prompts. If remote fetching still cuts first-word wait or lowers total cost there, the movement-versus-recomputation explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **Mooncake Store & Transfer Engine** | KVCache-centric disaggregated architecture pooling CPU DRAM/SSD across nodes with zero-copy multi-NIC RDMA (RoCE / GPUDirect). |
| **LMCache (`LMCacheMP`)** | Dedicated multi-process KV cache service providing zero-copy shared CPU memory pools decoupled from vLLM/SGLang workers. |
| **CacheBlend (Selective KV Recomputation)** | Recomputing a small fraction of tokens per layer so independently cached RAG chunks recover cross-attention (2–4× faster prefill). |
| **CacheGen (In-Line KV Compression)** | Adaptive per-layer quantization, delta encoding, and GPU-parallel arithmetic coding achieving 3–10× KV size reduction. |
| **Narrow-Waist API Bottleneck** | OpenAI-style token-only APIs hiding application reuse lifetime (TTL) hints from the serving backend's eviction policy. |

- **Pinned Sources:**
  - `cmu-11868-llm-systems-inference-concepts-research/raw-material/auto-ingested/llmsys-28-mooncake-ktransformer-1243bfbecbb0c3610bf95eac030acb2a.txt` (SHA-256: `88d6c0c07ba2a0001dabda9d676fb72b108c7e69124b0108e5c69b5637ec9d49`)
  - `cmu-11868-llm-systems-inference-concepts-research/raw-material/auto-ingested/llmsys-27-lmcache-junchenjiang-c21828fe582270cb5e08b4a21a002956.txt` (SHA-256: `f4d046f4ffa95360318e41fdefcddef194d553eeee51bf416d900c0bbca9d1af`)
- **Verification Lab:** `cmu-11868-llm-systems-inference-concepts-research/labs/lab05_distributed_kv_mooncake_lmcache.py`
