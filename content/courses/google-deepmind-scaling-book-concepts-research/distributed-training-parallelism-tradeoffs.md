# Every Way of Splitting Training Work Hits a Coupled Hardware Wall

> **Core Limit:** Hard Physical Boundary Law · **Course:** `google-deepmind-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a cluster layout that ran smoothly on one machine crash out of memory or stall on another?

Training a large model across hundreds or thousands of chips means balancing four separate ways of splitting the work: splitting training examples across copies of the model, splitting model weights across chips, splitting each layer's inner math across chips, and splitting layers into sequential stages. Each split relieves one physical wall only by pushing closer to another.

Copying a winning split from a blog post onto a cluster with a different total batch size, prompt length, or cable speed routinely causes immediate memory crashes or drops useful chip speed below 25 percent. The layout has to sit inside every physical limit at once.

## Pushing Any Single Split Too Far Triggers Memory Crashes or Stalls

Each of the four splits runs into its own hard ceiling:

- **Copying the full model onto every chip:** Works only when the model weights and update tracking state fit in one chip's memory. At roughly 16 bytes per parameter, a 70-billion-parameter model needs about 1.1 trillion bytes—far past a single chip holding 80 to 192 billion bytes.
- **Splitting weights across chips and fetching them per layer:** Cuts per-chip memory linearly, but forces every chip to pull weights across the wires before each layer. If splitting across too many chips shrinks each chip's local batch of words below the wire-speed balance point, every layer stalls waiting for weights to arrive.
- **Splitting each layer's inner math across chips:** Shrinks activation memory and cuts per-chip batch size, but triggers two cross-chip sums per layer. Past roughly 8 chips on standard switched servers (or 8 to 16 chips on direct-wired grids), layer-by-layer wire traffic exceeds layer math.
- **Splitting layers into sequential stages:** Moves only small activation handoffs between stages, making it fit slower cross-rack cables. However, while the first and last micro-batches fill and drain the chain, chips sit idle for a bubble share equal to `(stages - 1) / (stages - 1 + micro_batches)`.

## Solving All Four Boundaries Together Keeps Every Chip Fed

Over 4,100 empirical experiments across up to 512 AI chips confirm there is no single universal split. Instead, engineers solve all four inequalities together:

1. **Meet the memory floor first.** Ensure the product of weight splits, layer-math splits, and sequential stages brings per-chip weights plus activations safely under fast chip memory capacity.
2. **Keep high-frequency splits inside fast links.** Keep per-layer math splits strictly inside the fast local server domain (at most 8 chips on standard 8-chip servers), and cap weight-splitting so each chip's local batch of words stays above the wire-transfer balance point.
3. **Use outer links for low-frequency handoffs.** Place sequential layer stages or pure data copies across slower cross-server links, and supply far more micro-batches than stages (or use bidirectional stage schedules) to shrink startup and drain bubbles. For example, a 671-billion-parameter split-expert model trained across 2,048 chips used zero per-layer math splitting, combining 16 bidirectional pipeline stages, 64-way expert splitting capped at 4 servers per word, and data splitting to stay inside every wire boundary at once.

This directly obeys a **Hard Physical Boundary Law**: memory capacity, global batch size, wire speed, and stage count form a tight feasible zone where violating any single inequality stalls the entire cluster.

## Where This Stops Working — and How to Disprove It

Global batch size cannot be raised without limit just to keep weight-splitting fed, because past the statistical batch limit, larger batches waste total training math per unit of learning progress. If the allowed global batch size is too small for the total chip count, no static layout can keep every chip math-bound at once. Analytical bounds also do not capture slow outlier chips, network congestion jitter, or uneven expert loads.

**Disproof test:** Double the number of chips sharing split weights past the point where each chip's local word count drops below the wire-speed balance point. If step-time scaling stays flat with no drop in useful math rate, then the coupled wire-speed boundary is not binding.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Pure Data Parallelism (DP) | Copying full weights onto every chip and averaging gradients once per step |
| Fully-Sharded Data Parallelism (FSDP / ZeRO-3) | Splitting weights and optimizer state across chips, fetching weights per layer via `AllGather` |
| FSDP Critical Batch Size | Minimum per-chip tokens ($B_{\text{local}} \ge \frac{C_{\text{peak}}}{W_{\text{ICI}}} \cdot \text{bytes/weight}$) needed to hide weight fetches |
| Tensor Parallelism (TP / Megatron) | Splitting hidden layer dimensions across fast intra-node links ($Y \le 8$ on Hopper) |
| Pipeline Parallelism (PP) & Bubble Fraction | Splitting layers into $P$ stages with idle bubble $\frac{P - 1}{P - 1 + M}$ across $M$ micro-batches (shrunk by DualPipe) |
| 4D/5D Parallelism Feasible Polytope | The coupled memory, batch-size, bandwidth, and bubble inequalities across DP, FSDP, TP, PP, and EP |

- **Primary Source:** `research/deep-surveys/distributed-training-parallelism-tradeoffs.md`
- **Source SHA-256:** `af2bbb522f19275f527572fdab0d5bf8455fa4980062770c83c8890398a3c45b`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab05_distributed_training_parallelism_tradeoffs.py`
