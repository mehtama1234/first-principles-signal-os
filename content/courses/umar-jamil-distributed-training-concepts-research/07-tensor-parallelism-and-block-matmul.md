# Why Pairing a Column Split With a Row Split Cuts Intra-Layer Chip Syncs Down to One

> **Core Limit:** Waiting and Moving Data · **Course:** `umar-jamil-distributed-training-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Two Chips Split a Two-Step Grid Calculation and Combine Their Totals Only Once at the End — and Why Must That Split Stay Inside One Fast Server Box?

When a single layer's weight table is too wide or slow for one chip, you split each grid-of-numbers multiply across multiple chips. Splitting the first weight table by output columns lets every chip compute its own slice of the middle result independently with zero cross-chip messages. Splitting the second weight table by matching input rows turns those local slices directly into partial totals that need only one cross-chip sum at the very end. Because that single sync still sits directly on the critical waiting path of every layer, crossing slower inter-server cables turns a sub-millisecond wait into a 19-times slowdown.

## Why Naive Layer Splitting Forces Too Many Syncs or Duplicates Memory

Block-table math establishes a sharp rule for splitting a grid multiplication across two chips:
- **Splitting along output columns:** Chip 0 computes the left columns and Chip 1 computes the right columns. Their outputs never overlap, so zero bytes cross the wire.
- **Splitting along the inner summed dimension (rows of the second table):** Chip 0 computes the first half of each dot product and Chip 1 computes the second half. Neither chip holds the true answer until they sum their partial results across the wire.

If you split both steps the wrong way, chips must pause and sync after every single step inside a layer. Even when you pair column-first and row-second correctly, a second hidden waste appears: standard diagrams leave the normalization and skip-connection steps copied identically on every chip, duplicating that saved layer-output memory across all chips in the group.

## Why Column-Then-Row Pairing Plus Sequence-Sliced Norms Fixes the Root Limit

The reference implementation pairs a column-split first projection with a row-split second projection across both feed-forward blocks and multi-head comparison blocks:
1. **Feed-forward block:** Input word activations start split along text length across the two chips, so each chip runs normalization on its own word slice independently. One gather step assembles the full word sequence before the weighted multiplication layers. Both gate and up projection tables are split along output columns, giving each chip half of the 16 intermediate channels so the per-element curved gating step runs completely locally with zero network traffic. The down projection table is split along input rows, producing partial sums that one sum-and-scatter step merges and splits directly back into sequence-sliced activations before the skip-connection add.
2. **Multi-head comparison block:** Query, key, and value weight tables are split along output columns, giving each chip half of the comparison heads (2 local heads per chip out of 4). Each chip runs local causal comparisons independently on its own heads with zero traffic. The output projection table is split along input rows, followed by one sum-and-scatter back to sequence-sliced activations.

Keeping normalization and skip connections sliced along text length removes all duplicated intermediate memory for **zero extra network bytes**, because a ring full-sum already consists of one sum-and-scatter plus one gather.

This bottoms out in **Waiting and Moving Data**: pairing column-parallel and row-parallel splits cuts synchronous waiting inside each block to the theoretical minimum (one gather and one sum-and-scatter), while matching the group size to fast internal server wires keeps that wait tiny—0.0652 milliseconds per layer across 8 chips inside one box versus 1.2583 milliseconds across 16 chips spanning inter-server cables, a 19.29-times slowdown in the verified lab model.

## Where This Stops Working — and How to Disprove It

Intra-layer weight splitting requires the chip group size to evenly divide both the number of comparison heads and the hidden width. More importantly, because every layer pauses for a synchronous network sum on its critical path, stretching this split beyond a single 8-chip fast-wire server box onto slower inter-server cables makes communication waiting dominate step time.

To disprove this explanation, compare an 8-chip intra-server split against a 16-chip inter-server split with identical per-layer message sizes, and compare the split block output against a single unsplit grid multiply. If the split output differs from the single-chip answer beyond floating-point rounding (`2.22e-16`), or if moving across a 19-times slower inter-server cable does not slow per-layer sync time proportionally, this explanation is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Tensor Parallelism (TP) | Splitting individual layer weight matrices across `P` GPUs inside a fast intra-node NVLink group (`TP <= 8`) |
| Column-Parallel Linear (`Shard(0)`) | Slicing a weight table by output columns so each GPU computes non-overlapping middle channels with zero sync |
| Row-Parallel Linear (`Shard(1)`) | Slicing the next weight table by input rows to match the local middle channels, producing `Partial()` sums merged once |
| Sequence Parallelism (SP) | Keeping `RMSNorm` and residual activations `Shard(1)` along tokens via `AllGather` + `ReduceScatter` (same bytes as `AllReduce`, `P`x less norm memory) |
| `DTensor` (`Shard` / `Replicate` / `Partial`) | PyTorch distributed tensor metadata tracking how each dimension is split, copied, or awaiting a collective sum |

- **Verified Upstream Survey:** `umar-jamil-distributed-training-concepts-research/research/deep-surveys/07-tensor-parallelism-and-block-matmul.md`
- **Pinned Source:** `raw-material/torchfeather/minimal_examples/tp_attention.py` (SHA-256: `bfd0fbf243f7a91573b72ae1bfc56aea4af0fd6b8143deb643d6a04510fe80f5`)
- **Upstream MML Packet:** `umar-jamil-distributed-training-concepts-research/mml/07-tensor-parallelism-and-block-matmul.json`
- **Evidence Boundary:** `tp_attention.py` and `tp_swiglu.py` verify exact numerical equivalence against single-rank execution on CPU/gloo; the 0.0652 ms vs. 1.2583 ms (19.29x) intra-node vs. inter-node comparison comes from the verified lab bandwidth model.
