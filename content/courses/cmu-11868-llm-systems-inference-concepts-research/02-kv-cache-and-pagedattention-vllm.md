# Fixed-Size Memory Pages Reclaim Wasted Chip Space

> **Core Limit:** Hard Physical Boundary Law · **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Do AI Servers Run Out of Memory While Most of It Sits Empty?

An AI server rejects new users for lack of memory even when 60% to 80% of its reserved chip memory holds nothing at all. That happens because older serving systems reserve one giant, unbroken slab of chip memory up front for every user's maximum possible reply length.

Because nobody knows how long a reply will be until the final stop word appears, most of that reserved slab sits empty and cannot be given to anyone else. Dividing chip memory into tiny fixed-size pages and tracking each user's scattered pages in a small lookup table lets the server hand out memory only as new words are actually written—multiplying how many users fit on the same chip at once.

## Why Reserving Unbroken Memory Slabs Wastes 60% to 80% of Capacity

While generating a reply word by word, a language model must remember the saved attention states of every previous word so it does not recompute the whole conversation from scratch at each step. Those saved states grow fast: roughly 1 megabyte per word on a 13-billion-parameter model, and up to 2.5 megabytes per word in full precision on a 70-billion-parameter model (20 gigabytes for a single 8,000-word conversation).

On a 40-gigabyte AI chip running a 13-billion-parameter model, the fixed model weights alone take about 26 gigabytes (65%), leaving only about 12 gigabytes (30%) for every active user's saved word states. Sparse multi-expert models push this wall even harder: models that activate only 1 out of every 32 to 48 expert sub-networks per word need 32× to 48× larger user batches just to keep their math circuits busy.

Older servers borrowed static memory rules from model training: the moment a request arrived, they locked down one contiguous memory slab big enough for the worst-case limit (such as 2,048 words). That creates three kinds of pure waste:

1. **Future-word waste:** Slots set aside for words not yet written sit idle while the reply streams out.
2. **Early-stop waste:** Most replies finish well short of the maximum limit, stranding the unused tail until the request exits.
3. **Unusable gaps:** Different slab sizes leave small scattered gaps between allocations that no new slab can fit into.

As measured in the course, earlier servers used only **20% to 40%** of their allocated saved-state memory for actual words. The rest was dead space.

## Why On-Demand Fixed-Size Pages Multiply Active Users per Chip

Virtual memory paging directly attacks the **Hard Physical Boundary Law** of fixed chip memory capacity:

1. **Fixed-size memory blocks:** The server splits its free chip memory into a pool of uniform small blocks (for example, 16 words per block in production).
2. **Compact lookup table:** Each active request keeps a tiny table mapping its logical word order to whichever physical blocks happen to be free—even when those blocks sit scattered across chip memory.
3. **Allocate only when full:** The server hands out a new physical block only when a request's current last block fills up. Gaps between requests disappear completely, and unused space inside a request is strictly bounded to fewer than one block (under 16 words out of roughly 1,000, or under 4% waste).
4. **Read scattered blocks on the fly:** A custom chip routine reads physical blocks directly through the lookup table without copying them into an unbroken array. That indirection adds only **5% to 10%** to the attention step's time, which is dwarfed by a **2.5× to 5×** jump in concurrent users (for example, from 8 to 40 simultaneous requests on a 13-billion-parameter model, lifting completion rate from 0.8 to 3.2 requests per second).
5. **Share identical opening blocks:** When multiple replies share the same prompt (such as parallel candidates or multi-path search), their lookup tables point to the exact same physical blocks with reference counts. The server copies a block only if two paths diverge and write different words into the same final block. On a 13-billion-parameter benchmark, this raises throughput by **1.8×** for single replies and **2.4× to 3.5×** for 2- to 6-way parallel search.
6. **Reclaim under overload:** If every physical block fills up, the server pauses a request by swapping its blocks to host memory or simply deleting them and recomputing the prompt in parallel later—which is often faster than slow host-bus swaps.

Once memory fragmentation is removed, a second hidden bottleneck appears: host-computer scheduling. Because a single word-generation step takes only **5 to 10 milliseconds**, even **1 millisecond** of extra host Python delay cuts speed by **20%**, and eager host dispatch can eat up to **50%** of total time. Modern servers hide this by preparing step $N+1$ on the host while the AI chip runs step $N$, moving bookkeeping onto the chip itself, and recording static layers into pre-compiled replay graphs.

## Where Memory Paging Stops Working — and How to Disprove It

Memory paging depends on two answer-changing conditions: **variable, unknown reply lengths** and **shared prompts**.

- **Hard capacity and wire limits remain:** Paging eliminates *wasted* memory inside the chip, not the physical gigabyte ceiling itself and not the memory-wire bandwidth needed to read every active word's state on every step.
- **Zero-waste workloads lose out:** If every request in a workload had the exact same known output length in advance and zero shared prompt text, unbroken pre-allocation would have 0% waste.

**How to disprove this explanation:** Run a workload where every request has an identical, known-in-advance reply length and zero shared prompts. If paged memory still fits more users or finishes faster than unbroken contiguous buffers despite its 5% to 10% lookup-table cost, the fragmentation explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **KV Cache (Key-Value Cache)** | Saved per-word attention states kept in chip memory so the model does not recompute past words on each new step. |
| **Internal & External Fragmentation** | Unused slots trapped inside a pre-reserved memory slab and unusable gaps left between slabs of different sizes. |
| **PagedAttention & Block Table (vLLM)** | Dividing saved word states into fixed-size physical HBM blocks mapped via a compact per-request index table. |
| **Copy-on-Write KV Sharing** | Pointing multiple sequences to the same physical prompt blocks and duplicating a block only when outputs diverge. |
| **Sparse MoE (Mixture of Experts)** | Models that activate only a small fraction of sub-networks per token (e.g., 1/32 to 1/48), requiring much larger batches to fill compute. |
| **Asynchronous Scheduling & Piecewise CUDA Graphs** | Overlapping host step preparation with GPU execution and capturing static layers to eliminate Python launch overhead. |

- **Pinned Source:** `cmu-11868-llm-systems-inference-concepts-research/research/deep-surveys/02-kv-cache-and-pagedattention-vllm.md`
- **Source SHA-256:** `12e759472ad1af5986ff4c99c504a48bace28c17fc5145be088711c64c79049b`
- **Verification Lab:** `cmu-11868-llm-systems-inference-concepts-research/labs/lab02_kv_cache_pagedattention.py`
