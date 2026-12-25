# Unoverlapped Cross-Chip Sums Can Waste Half of Every Step

> **Core Limit:** Waiting and Moving Data · **Course:** `google-deepmind-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can splitting one large multiplication across several chips waste half of every step waiting on messages?

Multiplying two large number tables requires matching the columns of the first table with the rows of the second table and adding the products along that shared inner edge. When you split those tables across multiple chips, the communication cost depends entirely on whether that shared inner edge gets cut.

If the shared inner edge stays intact on every chip, each chip multiplies its local slice with zero messages. If both tables are cut along that shared inner edge, each chip only computes a partial sum. No chip holds the true answer until those partial sums travel across the wires and get added together. When chips finish all their math first and only then start shipping numbers, math time and wire time add directly together.

## Serialized Reductions Turn Overlap Into Pure Idle Time

In default distributed execution, chips often complete a full matrix multiply, pause all math circuits, run a global sum-and-broadcast across the network, and only resume math after every byte returns. When math time equals wire time, adding them sequentially cuts hardware utilization from 100 percent down to 50 percent.

Two extra mistakes multiply that waste:
- **Redundant intermediate syncs:** Splitting two back-to-back weight layers in the same direction forces a full cross-chip sync after every single layer instead of once per pair.
- **Broadcasting what stays split:** Running a full sum-and-broadcast when the next layer only needs a split slice moves twice as many bytes over the wires as necessary.

## Pairing Complementary Splits and Chunking Transfers Hides Wire Time

Three concrete structural changes collapse wasted wire waiting back toward the physical ceiling:

1. **Pair column-split and row-split layers.** In a two-layer feed-forward block, split the first weight table by output columns (zero communication because the shared inner edge is untouched) and split the second weight table by input rows. That eliminates the middle sync completely, leaving only one cross-chip sum at the end of the two-layer block.
2. **Scatter partial sums instead of broadcasting them.** When downstream layers accept split outputs, sum and deliver each chip only its own piece. That cuts wire traffic exactly in half compared to summing and copying the full result to every chip.
3. **Break work into chunks so math and wires run together.** By slicing a matrix multiply into staggered chunks—or splitting forward and backward passes into fine stages running on dedicated communication units while math circuits keep multiplying—the chip ships chunk $k+1$ while multiplying chunk $k$. Total step time drops from math time plus wire time to the larger of the two, doubling speed when math and wire time are equal.

This attacks **Waiting and Moving Data** directly by overlapping wire transfers behind active multiplication.

## Where This Stops Working — and How to Disprove It

Overlap can only hide wire time up to the length of the math time; if wire time strictly exceeds math time, even perfect overlap remains stuck at wire time. Slicing work into too many tiny chunks also backfires: every extra chunk adds kernel launch delay and network header overhead, and tiny matrix tiles under-fill hardware math circuits, creating a practical sweet spot often around 4 to 8 chunks. Dedicating compute units solely to communication also trims peak math capacity slightly.

**Disproof test:** Set up a balanced workload where math time equals wire transfer time, and replace a serialized global sum with chunked overlapped execution. If total step time fails to fall below 75 percent of the unoverlapped sum of math time plus wire time, then chunked overlap is not hiding wire movement.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Contracting Dimension ($J$) | The shared inner edge of two matrices that is summed away during multiplication |
| Named-Axis Sharding ($A[I_X, J_Y]$) | Notation tracking which matrix dimension is split across which physical chip mesh axis |
| Megatron-Style MLP Pairing | Column-parallel first layer ($W_{\text{in}}[D, F_Y]$) paired with row-parallel second layer ($W_{\text{out}}[F_Y, D]$) |
| ReduceScatter vs. AllReduce | Summing and delivering each chip only its needed shard (1x bytes) versus copying the full sum everywhere (2x bytes) |
| Collective Matmul / DualPipe | Chunking matrix multiplies or bidirectional micro-batches (e.g., DeepSeek-V3's 20 warp-specialized SMs) to overlap collectives with GEMMs |

- **Primary Source:** `research/deep-surveys/sharded-matmul-and-collectives.md`
- **Source SHA-256:** `16a14edec6a5b24bfa660dea9eda1b5c14846d743e3955e5fcc07730dc63e058`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab03_sharded_matmul_and_collectives.py`
