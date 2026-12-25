# Why Splitting Weights Only Inside Fast Server Boxes Beats Splitting Across Whole Clusters

> **Core Limit:** Waiting and Moving Data · **Course:** `umar-jamil-distributed-training-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does Splitting a Large Model Across Every Chip in a Multi-Server Cluster Stall Training Over Slow Cables?

A 7-billion-weight model needs 112 gigabytes of static memory per chip during standard training—more than an 80-gigabyte chip can hold even before loading a single word of text. Splitting weights, updates, and running averages across all chips breaks that memory wall, yet pulling missing weight pieces across slow inter-server cables on every single layer makes the math circuits wait for hundreds of milliseconds per step. Splitting weights only inside each fast 8-chip server box—and keeping full copies across separate boxes—cuts network wait time by more than sevenfold while still fitting comfortably in chip memory.

## Why Copying Everything Everywhere — or Splitting Everything Everywhere — Both Break Down

Standard data-parallel training gives each chip a different slice of training text while keeping a full copy of the entire model on every chip. Per model weight, a chip stores 2 bytes for the 16-bit weight, 2 bytes for its 16-bit update signal, 4 bytes for a 32-bit master copy, and 8 bytes for two 32-bit running averages used to smooth updates—16 bytes per weight in total. For 7 billion weights, that fixed overhead is 112 gigabytes per chip, which cannot even start on an 80-gigabyte chip.

Splitting those 16 bytes evenly across `N` chips shrinks static memory to `16 / N` bytes per weight (just 1.75 gigabytes per chip across 64 chips). Right before a layer runs, every chip fetches the missing weight slices from its neighbors, runs math on its text slice, frees the borrowed pieces, and scatters summed updates back to each chip's owned slice. Yet that raises total network traffic by 1.5 times (`3` times model size versus `2` times in full-copy training) and exposes a huge hardware gap between cables:
- **Inside an 8-chip server box:** Direct internal wires move roughly 900 gigabytes per second.
- **Between separate server boxes:** Inter-server network cables move roughly 50 gigabytes per second.

Running pure 64-way splitting across 8 server boxes forces every single layer to fetch weights across those slower 50-gigabyte-per-second cables—costing 840 milliseconds of network waiting per step in the lab model. A second hidden trap hits when layer-splitting stages run multiple small slices through the same layer before backward begins: freeing weights right after every forward slice forces four times more weight-gathering traffic (56.0 gigabytes versus 14.0 gigabytes in a four-slice run).

## Why Hybrid Two-Level Splitting, Stage-Aware Holding, and Selective Recomputation Fix the Root Limit

The reference training framework fixes these stalls by matching the memory split directly to the physical cable speeds:
1. **Two-level hybrid splitting:** Splits weights, updates, and running averages only across the 8 chips inside each fast server box (14.0 gigabytes of static state per chip on a 7-billion-weight model) and replicates across the 8 boxes, syncing updates across boxes only once per step. In the lab model, that cuts communication waiting from 840 milliseconds down to 116.67 milliseconds—a 7.2-times speedup.
2. **Stage-aware weight holding:** Under the default rule, chips keep assembled layer weights in memory whenever multi-stage layer splitting is active (avoiding fourfold redundant gathers across micro-batches), and also keep the final output layer assembled because backward starts there immediately.
3. **Explicit look-ahead fetching and safe expert slicing:** For routed expert layers, if splitting along the expert count would leave some chips with zero experts, the code automatically slices along the next weight-table dimension instead; it also wires explicit forward and backward look-ahead chains so host synchronization does not stall background fetching.
4. **Selective recomputation:** To save extra room for intermediate values, selective saving keeps expensive word-comparison results in memory while discarding and recomputing every second plain grid multiply during backward.

This bottoms out in **Waiting and Moving Data**: finite chip memory forces weights to be split across chips, yet moving weights across 50-gigabyte-per-second inter-server cables stalls math circuits unless splitting stays inside 900-gigabyte-per-second server boxes.

## Where This Stops Working — and How to Disprove It

If a model is small enough that all 16 bytes per weight fit easily inside one chip's memory—or if the training batch is too small to hide per-layer weight fetching behind math—keeping a full copy on every chip and syncing once per step is faster than splitting weights across layers.

To disprove this explanation, compare a 64-chip pure flat split against an 8-by-8 hybrid split (8-way inside each fast server box, 8-way replicated across boxes) on a 7-billion-weight model, measuring static memory and per-step network wait time. If pure 64-way splitting does not spend roughly seven times longer waiting on inter-server transfers than hybrid splitting—or if freeing weights after every forward micro-batch does not multiply gathering traffic in proportion to micro-batch count during pipelining—this explanation is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Distributed Data Parallelism (DDP) | Every GPU keeps a full `16 * Psi`-byte copy of weights, gradients, and AdamW states and averages updates once per step |
| Fully Sharded Data Parallelism (FSDP2 / ZeRO-3) | Sharding parameters, gradients, and optimizer states across `N` GPUs (`16 * Psi / N` bytes) using per-layer `AllGather` and `ReduceScatter` |
| Hybrid Sharded Data Parallelism (HSDP) | Sharding inside fast 8-GPU NVLink nodes (`dp_shard = 8`) and replicating across InfiniBand nodes (`dp_replicate = 8`) |
| `reshard_after_forward` Policy | Keeping assembled weights (`False`) when Pipeline Parallelism is active to avoid redundant per-microbatch `AllGather` traffic |
| Selective Operator Activation Checkpointing (`_apply_op_sac`) | Saving expensive attention outputs while recomputing every second `aten.mm` / `aten.linear` during backward |
| `efsdp` / `Shard(1)` Fallback & Explicit Prefetching | Switching expert sharding axis when `efsdp * ep > num_experts` and wiring manual prefetch chains for MoE layers |

- **Verified Upstream Survey:** `umar-jamil-distributed-training-concepts-research/research/deep-surveys/05-data-parallelism-fsdp-and-hsdp-sharding.md`
- **Pinned Source:** `raw-material/torchfeather/torchfeather/distributed/model_parallel.py` (SHA-256: `9c9d69635aaa7b61708ac28fb7f7cfc7346c2c904e99077a6ae953e9588302d0`)
- **Upstream MML Packet:** `umar-jamil-distributed-training-concepts-research/mml/05-data-parallelism-fsdp-and-hsdp-sharding.json`
- **Evidence Boundary:** `model_parallel.py` and `activation_checkpoint.py` define the exact FSDP2, HSDP, MoE sharding, and selective checkpointing logic; live wall-clock step times depend on physical cluster link bandwidths.
