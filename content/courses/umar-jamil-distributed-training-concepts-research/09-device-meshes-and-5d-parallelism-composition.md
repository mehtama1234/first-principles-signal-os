# Why Combining Five Parallel Splitting Rules on One Cluster Fails Unless Every Axis Divides Cleanly and Matches Cable Speed

> **Core Limit:** Hard Physical Boundary Law · **Course:** `umar-jamil-distributed-training-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Must Five Simultaneous Model-Splitting Directions Obey Strict Whole-Number Divisibility and Cable Ordering on One Chip Grid?

Frontier training runs split work along five directions at the exact same time: layers across stages, copies across data groups, weights across memory groups, long documents across sequence chunks, and single weight-grid multiplies across width slices—plus sending words to specialist groups. Every splitting count must multiply cleanly to the exact total number of chips, every sequence length and head count must divide with zero remainder, and the most frequent cross-chip splits must sit on fast internal server wires rather than slow inter-server cables. Violate even one boundary rule and the run either crashes on startup or slows down by five to ten times.

## Why Treating Each Splitting Method Separately Breaks Down

Studying layer-splitting, weight-splitting, document-splitting, width-splitting, and expert-splitting in isolation hides how tightly they constrain one another on real hardware. Four exact divisibility walls govern every run:
1. **Total chip product:** The five dense splitting counts must multiply exactly to total cluster size (`dp_replicate * dp_shard * cp * tp * pp == world_size`). For example, on 64 chips: `2 * 2 * 2 * 4 * 2 = 64`.
2. **Document-length divisibility:** Sequence length must divide evenly by `tp * cp * 2`. With `tp = 4` and `cp = 2`, every document length must be a multiple of `16`, because sequence-sliced norms split by `tp` and load-balanced causal document splitting divides each sequence into `2 * cp` chunks. Feeding a length of 24 leaves ragged leftovers and fails immediately.
3. **Comparison-head divisibility:** Total comparison heads must divide evenly by `tp` so every chip holds an equal whole number of heads.
4. **Expert-borrowing conservation:** Selective specialist layers borrow chips from the weight-split, document-split, and width-split axes while preserving the exact product `dp_shard * cp * tp == efsdp * ep * etp` (`2 * 2 * 4 = 16`). If expert width-splitting matches dense width-splitting (`4`), then 2-way expert splitting leaves 2-way expert weight splitting (`2 * 2 * 4 = 16`); if expert width-splitting is disabled (`1`), 16-way expert splitting leaves 1-way expert weight splitting (`1 * 16 * 1 = 16`).

Hardware topology adds an equally rigid rule: width-splitting fires synchronous network sums inside every single layer, so placing it across slow inter-server cables instead of fast internal server wires causes a five-to-ten-times slowdown.

## Why One Synchronized Multi-View Chip Grid Applied in Strict Order Fixes the Root Limit

The reference framework solves this by building one flat list of all chips and reshaping it into synchronized coordinate views rather than disconnected worker lists:
- **Data-loading view:** Groups chips working on the same document slice so they read the exact same text batch, while a paired loss view sums valid word-pieces globally.
- **Dense-layer view:** Merges the weight-split and document-split axes so dense layers split weights across both (`2 * 2 = 4` ways in the 64-chip example) while keeping width-splitting on the innermost fast-wire axis.
- **Selective-expert view:** Re-maps the exact same 64 chips so specialist layers trade width-split and document-split chips for extra expert chips without breaking global agreement.

Applying these splits also requires a strict four-step sequence:
1. Apply width and sequence splitting on the innermost fast-wire group, leaving shared compact projections unsplit.
2. Apply specialist expert splitting on the selective-expert view.
3. Wrap each block with selective memory recomputation and per-block compilation (allowing changing word counts per specialist on expert blocks).
4. Apply weight splitting last—over the dense group for standard layers, and over the expert weight group for routed specialists (automatically switching from splitting along expert count to splitting along hidden width whenever the group exceeds local experts, so no chip gets an empty slice, and disabling post-forward weight release whenever layer pipelining is active).

This bottoms out in a **Hard Physical Boundary Law**: exact integer divisibility across cluster size, head counts, sequence chunks, and expert borrowing—combined with fast-inner versus slow-outer cable placement—forms a rigid structural boundary that every multi-axis training run must satisfy.

## Where This Stops Working — and How to Disprove It

This grid layout breaks whenever cluster size, head count, or sequence length violates exact divisibility, or when expert weight-splitting exceeds local expert count without switching its slicing dimension to avoid empty chips.

To disprove this explanation, take a 64-chip grid (`pp = 2, dp_replicate = 2, dp_shard = 2, cp = 2, tp = 4`) and test (1) a sequence length not divisible by `tp * cp * 2 = 16` (such as 24), and (2) both expert-borrowing layouts (`etp = 4, ep = 2 -> efsdp = 2` and `etp = 1, ep = 16 -> efsdp = 1`). If sequence length 24 runs cleanly without a divisibility error, or if `efsdp * ep * etp` fails to match `dp_shard * cp * tp = 16`, this boundary explanation is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| `DeviceMesh` (`ParallelDims`) | Reshaping one flat world GPU list into synchronized `dataloading_mesh`, `dense_mesh`, and `sparse_mesh` coordinate views |
| 5D Parallelism (`pp`, `dp_replicate`, `dp_shard`, `cp`, `tp`) | Splitting layers, data copies, sharded weights, sequence chunks, and intra-layer matrices simultaneously |
| `seq_len_divisor` (`tp * cp * 2`) | Exact sequence-length divisibility rule preventing ragged slices across Sequence Parallelism and load-balanced Context Parallelism |
| Expert Borrowing Invariant (`dp_shard * cp * tp == efsdp * ep * etp`) | Re-indexing dense ranks into sparse expert meshes without changing total GPU count or breaking alignment |
| `Shard(0)` -> `Shard(1)` Fallback | Switching FSDP sharding of `GroupedExperts` from expert axis to hidden axis when `efsdp_degree > num_local_experts` |

- **Verified Upstream Survey:** `umar-jamil-distributed-training-concepts-research/research/deep-surveys/09-device-meshes-and-5d-parallelism-composition.md`
- **Pinned Source:** `raw-material/torchfeather/torchfeather/distributed/parallel_dims.py` (SHA-256: `a8b0e849fd9c669ee2640f13d6f2c4407001d953b5bd5c8f5442b55f13ef4764`)
- **Upstream MML Packet:** `umar-jamil-distributed-training-concepts-research/mml/09-device-meshes-and-5d-parallelism-composition.json`
- **Evidence Boundary:** `parallel_dims.py`, `parallelize.py`, and `model_parallel.py` establish exact mesh construction, borrowing invariants, and divisibility checks; live NVLink vs. InfiniBand wall-clock speeds require a physical multi-node cluster.
