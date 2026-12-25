# Why Passing Long-Document Chunks Around a Ring Still Leaves Early Chips Idle Until Causal Work Is Rebalanced

> **Core Limit:** Hard Physical Boundary Law · **Course:** `umar-jamil-distributed-training-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Multiple Chips Share a Million-Word Document Without Building the Full Comparison Table — and Why Do Early-Chunk Chips Still Sit Idle?

When a single document reaches 128,000 to 1,000,000 word-pieces, its saved per-word notes exceed one chip's memory. Splitting the document across `P` chips and passing key-and-value chunks around a ring lets every chip compute exact comparisons incrementally using running rescaled totals. Yet because language models forbid peeking at future words, contiguous splitting gives the first chip only 1 block of real work while the last chip computes all `P` blocks—leaving early chips idle at ring barriers until the triangular workload is split into balanced regions.

## Why Contiguous Ring Splits and Head-Count Swaps Both Hit Hard Boundaries

Two standard ways of splitting long documents across `P` chips both run into rigid structural walls:
1. **Contiguous ring passing hits causal work skew:** In the reference 4-chip ring (sequence length 8, 2 word-pieces per chip), each chip keeps its own query words in place and rotates its key-and-value chunk to the next chip `(rank + 1) % P` across 4 steps. Whenever a received chunk comes from a later position in the document (`owner > rank`), the chip skips it because causal rules forbid looking ahead. That means Chip 0 computes only 1 block and skips 3, Chip 1 computes 2, Chip 2 computes 3, and Chip 3 computes all 4. In the 4-chip lab check, that triangular `1 : 2 : 3 : 4` skew creates a 4.0-times work imbalance and drops active cluster usage to 62.5 percent because early chips wait at every ring barrier.
2. **All-to-all head swapping hits a head-count ceiling:** An alternative method swaps every chip from "split by document length" to "split by comparison head" so each chip runs full-sequence comparisons locally in one shot. That hits a hard physical count ceiling: you cannot split `n_kv` key-value heads across more than `n_kv` chips (`P <= n_kv`). Modern grouped-query models often use only 8 key-value heads, making it impossible to scale head-swapping to 16 chips without duplicating key-value data.

## Why Online Running Rescaling Plus Balanced Region Tasks Fixes the Root Limit

Two mechanisms work together to break both boundaries cleanly:
1. **Exact running score rescaling:** As each key-and-value block arrives around the ring, each chip updates three running numbers per query word: the highest score seen so far, the running sum of weighted scores, and the running weighted output. Whenever a new block raises the maximum score, the chip multiplies its prior running sums by `exp(old_max - new_max)` before adding the new block, and divides by the final running sum at the end. In the verified lab check, this matches full unsplit single-chip comparisons to `3.33e-16` floating-point precision without ever storing the full `S * S` score grid.
2. **Balanced region task decoupling:** Rather than forcing rigid contiguous ring chunks where Chip 0 finishes four times sooner than Chip 3, striped/zig-zag placement (for fixed-length texts) or fine-grained region task decoupling (for variable-length packed documents across both training and live generation) assigns equal triangular slices to every chip—driving imbalance from 4.0x down to 1.0x and lifting active usage from 62.5 percent to 100 percent while scaling cleanly past the `n_kv` head-count wall.

This bottoms out in a **Hard Physical Boundary Law**: single-chip memory bounds maximum document length, causal masking imposes a triangular `1 : 2 : ... : P` work boundary on contiguous splits, and key-value head count imposes a strict `P <= n_kv` ceiling on head-swapping.

## Where This Stops Working — and How to Disprove It

If comparisons are bidirectional (no causal look-ahead mask) on fixed-length documents, contiguous ring chunks already give every chip identical work, so region rebalancing adds negligible speedup. Conversely, head-swapping remains simple and fast inside a single server whenever `P <= n_kv`, which is why >128K-word runs often combine head-swapping inside a box with ring or region-balanced splitting across boxes.

To disprove this explanation, run 4-chip causal ring comparisons on contiguous chunks (`[1, 2, 3, 4]` active blocks per chip) versus balanced region placement, and attempt head-swapping at `P = 16` chips with `n_kv = 8` key-value heads. If contiguous causal ring passing exceeds 62.5 percent active block usage, or if head-swapping runs at 16 chips on 8 heads without duplicating keys and values, this explanation is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Context Parallelism (CP) | Splitting a long token sequence across `P` GPUs so each holds `S / P` tokens |
| Ring Attention & Online Softmax Rescaling | Keeping local `Q` fixed and rotating `(K, V)` around a ring while rescaling `running_max`, `running_sum`, and `running_values` by `exp(old_max - new_max)` |
| Causal Masking Skew | The `1 : 2 : ... : P` triangular work imbalance on contiguous shards (`4.0x` skew, `62.5%` active usage at `P = 4`) |
| DeepSpeed Ulysses (`P <= n_kv`) | `AllToAll` swap from sequence-split to head-split, hard-bounded by the number of GQA key-value heads |
| LiquidCP (`MegaRing` / `MegaDCP`) | Fine-grained region task decoupling that balances causal work (`1.0x` skew, `100%` usage) even on packed variable-length documents |

- **Verified Upstream Survey:** `umar-jamil-distributed-training-concepts-research/research/deep-surveys/08-context-parallelism-ring-attention-and-liquidcp.md`
- **Pinned Source:** `raw-material/frontier-sources/context-parallelism-ring-ulysses-liquidcp.md` (SHA-256: `412768dcef8109668f6015990e1d2eff4e7e5aa0ce30b3924a5755bc7780be42`)
- **Upstream MML Packet:** `umar-jamil-distributed-training-concepts-research/mml/08-context-parallelism-ring-attention-and-liquidcp.json`
- **Evidence Boundary:** The local frontier source and `ring_attention.py` establish the exact online rescaling math, causal-skip imbalance, Ulysses `n_kv` bound, and LiquidCP architecture; live cluster speedups depend on sequence length and interconnect topology.
