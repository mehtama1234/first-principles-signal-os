# Why Splitting Prompt Reading and Word Writing Onto Separate Machines Still Wastes Hardware

> **Core Limit:** Hard Physical Boundary Law · **Course:** `mlsys-2026-systems-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does Separating Prompt Reading From Word-by-Word Writing Fix One Stall Yet Create Idle Chips or Slow Startups?

Serving a live language model must meet two conflicting speed goals at the same time: returning the first word quickly (which requires heavy parallel math across the whole prompt and any input images) and keeping a smooth, steady gap between every following word (which is limited by how fast a chip reads memory).

When both stages run on the same chip, a single long incoming prompt preempts active word-by-word writers and causes visible pauses. Splitting prompt readers and word writers onto separate chip pools removes that clash—yet introduces idle hardware, heavy network transfers, and slow scaling startups whenever traffic shifts.

## Why Static Pool Splits, Heavy Memory Transfers, and Slow Cold Starts Break Down

Moving to a fixed split between reading chips and writing chips runs directly into three physical ceilings:
1. **Stranded hardware when traffic shifts:** A fixed ratio of reading chips to writing chips leaves one pool overloaded and the other sitting empty whenever user traffic shifts between long-prompt document lookup and long-answer reasoning. Multimodal models add a third distinct stage—image encoding—whose compute and memory profile clashes with both text stages.
2. **Saved-memory network ceiling:** After a reading chip processes a prompt, it must ship gigabytes of saved prompt memory over network links to a writing chip. On slower links or short prompts, that transfer adds tail delay that can exceed the cost of sharing one chip.
3. **Cold-start scaling wall:** Spinning up fresh server replicas to absorb traffic bursts is slowed down by loading model weights from storage, compiling execution graphs, and capturing chip command graphs—the exact optimizations built to speed up steady-state serving.

## Why Elastic Role Switching, Hybrid Pools, and Coherent Memory Rotation Fix the Tradeoff

This serving architecture is governed by a **Hard Physical Boundary Law**: conflicting first-word and between-word wait-time budgets cannot be satisfied without paying either local interference, cross-node memory transfer, or stranded pool capacity.

Four systems designs navigate that boundary directly:
1. **Mapping the true crossover frontier:** Systematic at-scale studies map total word output rate against interactivity across model sizes, prompt lengths, and network speeds, showing exactly when separating pools beats chunked shared serving and when it does not.
2. **Hybrid three-stage pools for multimodal models:** Decouple image encoding, text reading, and word writing across flexible pools so heavy vision steps do not stall text generation or leave chips underused.
3. **Coherent superchip memory rotation:** On tightly linked processor-and-accelerator superchips, high request rates overflow fast chip memory and cause head-of-line blocking when standard expansion buses are too slow. Rotating active saved-memory contexts over high-capacity coherent links preserves strict wait-time targets without stalling in-flight words.
4. **Elastic role switching and fast cold starts:** Modern serving engines drain workers dynamically between reading and writing roles—or split compute blocks on one chip—while profiling and trimming startup compilation overhead so autoscaling stays responsive.

## Where Disaggregated Pools Stop Working — and How to Disprove the Static-Split Advantage

Separating reading and writing pools wins on large multi-node clusters serving long prompts under tight between-word spacing targets with fast interconnects and elastic role switching. On small clusters, short-prompt workloads, slower interconnects, or rapidly scaling serverless pools, running chunked prompt reading alongside writing on shared chips often delivers more on-time completed work per dollar.

**Disproof test:** Measure on-time completed work per dollar for static split pools versus shared chunked serving as input-to-output length ratios drift and network transfer capacity drops. If static split pools still beat shared serving and elastic role switching when traffic ratios flip and saved-memory transfers saturate the network, the boundary-tradeoff explanation is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Prefill-Decode Disaggregation (`Beyond the Buzz`)** | Splitting prompt reading (prefill) and word-by-word writing (decode) onto separate GPU pools |
| **Hybrid EPD Disaggregation (`TriInfer`)** | Dynamically scheduling vision encode, text prefill, and text decode across flexible pools |
| **SLO-Aware Rotary Scheduling (`SuperInfer`)** | Rotating active KV contexts across coherent CPU-GPU superchip links to prevent head-of-line blocking |
| **vLLM Cold-Start Latency (`Breaking the Ice`)** | Startup delay from weight loading, `torch.compile`, and CUDA graph capture during autoscaling |

- **Pinned Source:** `mlsys-2026-systems-concepts-research/research/deep-surveys/pragmatic-inference-disaggregation.md`
- **Source SHA-256:** `3f4b4f0c6994f154280d06c72c1786d475cf434fa47840a2d0cf6e011721dfe7`
