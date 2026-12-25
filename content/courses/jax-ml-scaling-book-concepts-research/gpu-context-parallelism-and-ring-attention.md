# Straight Sequence Splits Leave Early Chips Idle Under Causal Masking

> **Core Limit:** Waiting and Moving Data · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does splitting a long causal document evenly by word count across chips make the last chip do seven times more math than the first chip?

When training sequences grow from thousands of words to 64,000 or 1 million words, intermediate activations overflow a single chip's memory even after splitting weights and layers. Clusters must split the sequence itself across multiple chips, keeping each chip's local query slice resident while passing key and value blocks around a ring of chips asynchronously.

Splitting a long document into straight equal quarters looks balanced by word count, yet breaks completely under causal attention. Because each word only attends to itself and earlier words, the actual math forms a lower triangle—tiny at the start of the document and massive at the end.

## Contiguous Chunks Create Up to Sevenfold Compute Imbalance

Across 4 chips holding straight consecutive quarters of a causal sequence, chip 0 handles only the tiny upper tip of the attention triangle, while chip 3 handles the wide bottom base. Chip 0 executes roughly 7x fewer causal attention operations than chip 3, finishes almost immediately, and sits idle waiting at the synchronization barrier for chip 3 to catch up.

Real training batches compound this problem by mixing short 512-word documents with 128,000-word code repositories, leaving static straight sequence splits idle on most chips.

## Symmetric Early-Late Pairing Around a Ring Equalizes Every Chip's Work

A simple re-indexing fixes the triangular math imbalance completely without sending a single extra byte over the wires:

1. **Slice into twice as many chunks and pair early with late.** Instead of dividing a sequence into $N$ straight pieces for $N$ chips, divide it into $2N$ chunks and pair chunk $i$ with chunk $2N - 1 - i$ on chip $i$. For 4 chips and 8 chunks, chip 0 gets chunks `[0, 7]`, chip 1 gets `[1, 6]`, chip 2 gets `[2, 5]`, and chip 3 gets `[3, 4]`.
2. **Rotate saved key-value blocks asynchronously around the ring.** Because every symmetric pair sums to the exact same past context length, every single chip performs the exact same number of causal attention operations—eliminating the 2x to 7x causal straggler wait while overlapping ring transfers behind local blockwise attention math.
3. **Adapt ring group sizes dynamically for mixed document lengths.** Pairing symmetric chunking with per-microbatch flexible ring grouping on uneven batches delivers up to 1.47x higher average throughput (and 2.24x on heavily skewed batches) over static plans.

This directly resolves **Waiting and Moving Data**: equalizing causal math across every chip eliminates barrier idle time while keeping ring transfers overlapped.

## Where This Stops Working — and How to Disprove It

For bidirectional (non-causal) attention where every word attends to every other word in the sequence, the attention matrix is a full square rather than a triangle; straight contiguous splitting is already perfectly balanced and symmetric pairing adds no benefit. Symmetric pairing also balances work within a single long sequence, but cannot alone fix imbalance across different-length documents packed into the same batch without dynamic microbatch grouping.

**Disproof test:** Count the exact number of lower-triangular causal attention pairs computed on each chip across 4 chips for a 4,096-word sequence under (a) straight contiguous quarters (`0..1023`, `1024..2047`, `2048..3071`, `3072..4095`) versus (b) symmetric early-late pairing (`[0,7]`, `[1,6]`, `[2,5]`, `[3,4]`). If symmetric pairing fails to equalize causal math across all 4 chips and sharply cut the slowest chip's step time, then the triangular causal-skew explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Context Parallelism (CP) | Sharding the sequence-length axis across $N_{\text{CP}}$ GPUs so 64K–1M+ token activations fit in HBM |
| Ring Attention | Keeping local Queries ($Q_i$) resident while asynchronously rotating Key/Value ($K_j, V_j$) chunks around a ring |
| Zig-Zag (Striped) Ring Attention | Pairing chunks `(i, 2*N_CP - 1 - i)` per GPU so every chip executes identical lower-triangular causal FLOPs |
| Flexible Context Parallelism (`arXiv:2602.21788`) | Dynamic per-microbatch Ring-CP grouping delivering 1.47x average (2.24x skewed) speedup on variable-length batches |

- **Primary Source:** `research/deep-surveys/gpu-context-parallelism-and-ring-attention.md`
- **Source SHA-256:** `bb9429c65f12be5d4b1bf7e2ab793830a902fec371d2ae1797971fcb7413d614`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab11_gpu_context_parallelism_ring_attn.py`
