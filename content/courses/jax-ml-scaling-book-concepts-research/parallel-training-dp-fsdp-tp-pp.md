# Every Single Splitting Style Hits a Wall Before a Thousand Chips

> **Core Limit:** Waiting and Moving Data · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does every single way of splitting a huge model hit a hard wall well before a thousand chips unless you combine them across link speeds?

Scaling a 70-billion to 600-billion-parameter model across thousands of chips cannot be done with any single splitting method. Each splitting style hits its own separate physical cliff—running out of chip memory, saturating local cables with per-layer messages, starving on small per-chip batches, or sitting idle during pipeline startup and drain.

Picking the wrong combination routinely wastes 30 to 60 percent of cluster spending on exposed wire waits, memory crashes, or idle stage bubbles—especially when real training batches mix short documents with very long ones.

## Pushing One Splitting Method Alone Exposes Its Hard Ceiling

Each of the four core splitting methods breaks when pushed past its own physical limit:

- **Copying the whole model onto every chip:** Crashes out of memory above roughly 4 to 5 billion parameters on an 80-gigabyte chip because training state takes around 16 bytes per parameter.
- **Splitting weights and update state across chips, fetching weights per layer:** Eliminates the memory crash, but stays math-bound only while local training words per chip exceed the hardware's wire-speed balance point. Spreading across too many chips shrinks local words per chip until every layer stalls waiting for weights to arrive.
- **Splitting each layer's width across chips:** Cuts activation memory, but forces an activation merge inside every layer. Because per-layer message volume grows relative to shrinking local math, this stays math-bound only up to roughly 8 to 16 chips on fast local cables.
- **Splitting layers into sequential stages:** Sends only tiny activation handoffs across slow cross-server cables, but leaves chips idle for a bubble share of `(stages - 1) / (microbatches + stages - 1)` unless microbatches far outnumber stages or backward weight-and-input splits eliminate the gap.

## Combining Four Splitting Axes Across Wire Tiers Keeps Large Clusters Busy

Keeping 70-billion to 600-billion-parameter training runs near peak speed means aligning each splitting axis to the exact wire speed that can carry it:

1. **Map per-layer width splitting strictly to fast local cables** (typically 4 to 8 chips inside one server or local grid axis).
2. **Split remaining weights and update state across replica groups**—using asynchronous hierarchical group scheduling so weight fetches and gradient scatters overlap with matrix math—while keeping local words per chip above the wire-speed cliff.
3. **Place sequential layer stages across slower cross-server links** with far more microbatches than stages to shrink idle startup and drain bubbles.
4. **Adapt sequence splitting dynamically for uneven document lengths.** When ultra-long documents overflow single-chip activation memory, splitting sequences around a ring—and dynamically adjusting group sizes per microbatch for skewed document lengths—delivers up to 1.47x higher average speed (and 2.24x on heavily unbalanced batches) over static plans.

This directly targets **Waiting and Moving Data**: it matches every communication pattern to its physical wire tier while keeping idle bubbles small.

## Where This Stops Working — and How to Disprove It

Once total batch size hits the statistical batch limit—where larger batches reduce learning progress per word—adding more data-parallel or weight-split replicas stops helping, and model or sequence splitting must take over. Dynamic sequence-splitting gains (1.47x to 2.24x) also collapse toward 1.0x when every training document has the same short length.

**Disproof test:** Measure per-step math time versus exposed communication and idle bubble time on a 64-chip cluster across three layouts: pure 64-way per-layer splitting, 8-way sequential staging with only 8 microbatches, and hybrid 8-way local per-layer splitting combined with 8-way cross-node weight splitting. If the hybrid layout fails to beat both the saturated 64-way per-layer split and the bubble-heavy 8-stage pipeline, then the multi-axis wire-limit explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Pure DP & FSDP (ZeRO-3) | Full weight copies (OOM >4–5B on 80 GB) versus sharded weights gathered per layer (`B / N_FSDP > C / W_ici`) |
| Megatron Tensor Parallelism (TP) | Splitting MLP width and attention heads across ~8–16 fast local ICI/NVLink chips |
| Pipeline Parallelism (PP) & Bubble Fraction | Splitting layers into $P$ stages with idle bubble $(P-1)/(M+P-1)$ over $M$ microbatches |
| AsyncHZP (`arXiv:2510.20111`) | Hierarchical ZeRO parallelism with multi-stream asynchronous resharding and compute overlap |
| Flexible Context Parallelism (`arXiv:2602.21788`) | Per-microbatch dynamic Ring-CP delivering 1.47x average (2.24x skewed) speedup over static Megatron-LM / DeepSpeed |

- **Primary Source:** `research/deep-surveys/parallel-training-dp-fsdp-tp-pp.md`
- **Source SHA-256:** `35f7c11ba7c0e7eae6d5b61f00ffdab3ac1e855dd46348a4cac297454a19c139`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab05_4d_parallel_training.py`
