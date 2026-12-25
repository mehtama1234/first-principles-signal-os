# Cutting a Shared Summing Edge Forces Cross-Chip Merges While Outer Cuts Stay Silent

> **Core Limit:** Waiting and Moving Data · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does splitting a distributed table multiplication along one dimension require zero network chatter while splitting the shared summing dimension forces every chip to merge partial answers?

In high-level code, multiplying two tables looks identical whether those tables sit on one chip or across a hundred chips. Underneath, every distributed multiplication follows one sharp physical rule based on which dimension gets cut across chips.

When you split only an outer dimension (the rows of the first table or the columns of the second table), every chip already holds all the numbers needed to finish its own slice of the final answer. Zero bytes cross the network. When you split the shared inner dimension that gets summed away, each chip only computes an incomplete partial sum, forcing every chip to exchange and merge subtotals across the wires before moving on.

## Accidental Resharding and Full Broadcasts Silently Double Network Traffic

A single misplaced split annotation can make an automatic scheduler insert an unplanned full-table gather inside every model layer, silently cutting cluster speed in half. Even when engineers intend to split the shared summing edge, using a monolithic sum-and-broadcast wastes half the wire budget whenever the next layer can consume a split result.

Every distributed table multiply reduces to four physical communication patterns on a ring of $N$ chips with link speed $W$ moving a table of $S$ bytes:
- **Gather all slices onto every chip:** Costs `(N - 1) / N * (S / W)`, which approaches `S / W` regardless of chip count $N$ on a one-way ring (and half that on a two-way ring).
- **Sum partial results and scatter distinct slices:** Costs `S / W`, leaving each chip with its own `1 / N` share of the summed output.
- **Sum and broadcast the full total everywhere:** Equivalent to a sum-and-scatter followed by a gather, costing `2 * S / W`—double the bytes.
- **Swap which dimension is split across chips:** Each chip sends `(N - 1) / N` of its local slice to peers, costing roughly `S / (4 * W)` on a balanced two-way ring.

## Tracking Shared Versus Outer Edges Minimizes Cross-Chip Bytes

Labeling every table dimension with the physical chip axis it sits on lets engineers and build tools eliminate unnecessary wire movement:

1. **Keep the shared summing edge unsplit whenever possible.** Splitting outer edges lets each chip multiply locally with zero network chatter.
2. **Replace full sum-and-broadcast with sum-and-scatter plus gather.** Keeping intermediate layer values split between layers eliminates redundant copies and lets build tools overlap slice transfers with local table multiplies.
3. **Pair two-layer feed-forward splits.** Split the first weight table by output columns (zero network traffic) and the second by input rows so only one cross-chip merge occurs across the entire two-layer block.

This directly targets **Waiting and Moving Data**: it strips away redundant wire bytes so multi-chip multiplications stay math-bound.

## Where This Stops Working — and How to Disprove It

The clean ring-speed rule (`S / W` independent of chip count $N$) holds only when tables are large enough that per-hop startup delay (`N * hop_latency`) stays negligible compared to transfer time. For tiny messages, extra hops slow rings down linearly with $N$. The balanced all-to-all bound also assumes even slices; skewed split-expert assignment creates heavy stragglers that blow past ideal ring time.

**Disproof test:** Measure total cross-chip bytes and ring transfer time for multiplying two tables across 8 chips under three layouts: outer-edge splitting, shared-edge sum-and-scatter, and shared-edge sum-and-broadcast. If sum-and-broadcast fails to move roughly twice the bytes of sum-and-scatter, or if outer-edge splitting fails to move zero bytes, then the distributed multiplication rules are wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Contracting vs. Non-Contracting Axis | The shared summing dimension ($J$) that forces a merge versus independent outer dimensions ($I, K$) |
| Named Sharding Notation ($A[I_X, J_Y]$) | Labeling each tensor dimension with the physical device mesh axis it is split across |
| `AllGather` (AG) & `ReduceScatter` (RS) | Gathering all shards onto every chip (~$S/W$) versus summing partial products into distinct shards (~$S/W$) |
| `AllReduce` (AR = RS + AG) | Summing partial products and replicating the full output everywhere (~$2S/W$) |
| `AllToAll` (A2A) | Re-sharding a tensor from one axis to another (used in MoE token routing and Ulysses sequence parallelism) |

- **Primary Source:** `research/deep-surveys/sharded-matmuls-and-collectives.md`
- **Source SHA-256:** `b55a68e6b9c96b43a3c1115c58911e420f921fa66e68ba0a49a3c71c056f06b4`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab03_sharded_matmuls_and_collectives.py`
