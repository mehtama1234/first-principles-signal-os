# Why Sending Routed Words to Specialist Chips Still Stalls Everyone on the Busiest Chip and Row-Padding Rules

> **Core Limit:** Waiting and Moving Data · **Course:** `umar-jamil-distributed-training-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does Spreading Specialists Across Separate Chips Force a Two-Step Exchange, Row-Count Padding, and Waiting on the Most Crowded Chip?

When a selective specialist layer holds dozens or hundreds of small specialists, copying every specialist onto every chip wastes memory, yet slicing each tiny specialist across chips starves the math circuits. Putting whole specialists on separate chips solves memory waste, but creates a dynamic traffic problem: a word sitting on Chip 0 may need a specialist living on Chip 3. Every layer must therefore exchange counts first, ship variable numbers of words directly to the chips owning their chosen specialists, pad each specialist's rows to hardware multiples of 8, and ship the answers back—leaving the whole cluster waiting on whichever chip received the largest crowd.

## Why Fixed-Slot Swaps and Naive All-to-All Diagrams Break Down

Textbook diagrams often show every chip sending equal-sized blocks to every other chip. Real routed specialist layers break that assumption in three ways:
1. **Variable traffic splits:** Different words pick different specialists on every step. If you force fixed maximum slots per specialist, empty slots waste math when loads are balanced, and popular specialists silently drop excess words when loads spike.
2. **Straggler waiting on the hottest chip:** In the worked 4-chip example (16 words, 4 chosen specialists per word, 12 total specialists), Chip 0 sends `[8, 8, 10, 6]` (32 rows total), while Chips 0 through 3 receive **31, 29, 35, and 33** rows respectively. Even though the average load is 32 rows per chip, all four chips must wait at the return step until Chip 2 finishes its 35-row queue—adding 9.38 percent straggler wait across the entire cluster.
3. **Hardware multiple-of-8 padding overhead:** Fast batched grid-multiply routines require every local specialist's row count to be a multiple of 8. Padding irregular counts up to multiples of 8 adds dummy zero rows: in the verified lab example, Chip 0's 31 real word rows expand to **48 aligned rows**, a 54.84 percent padding overhead at small batch sizes.

## Why Two-Step Variable Exchanges, Aligned Reordering, and Optional 2D Expert Slicing Fix the Root Limit

The reference implementation handles dynamic specialist dispatching without dropping a single word through four coordinated steps:
1. **Split incoming words first:** When expert width-splitting is off and specialist layers borrow chips from the width-split group, the system splits incoming words across those borrowed chips first so duplicate words are never shipped twice.
2. **Trade headcounts before shipping words:** Every chip first exchanges its per-specialist word counts in a quick equal-sized swap so every receiver knows the exact variable row counts coming from every sender.
3. **Ship, reorder by specialist, and pad to multiples of 8:** A variable-length all-to-all swap moves the actual word vectors grouped by sender chip. A fast reordering routine rearranges those rows by local specialist ID and pads each specialist's block up to a multiple of 8 using a dummy zero row. After the batched multiply runs, the un-reordering step strips the dummy zero rows and restores sender order, and a second swapped exchange returns every answer to its home chip.
4. **Add 2D slicing when one specialist is too big for one chip:** If individual specialists grow too large for a single chip's memory, a two-dimensional specialist grid spreads specialists across one axis and slices each specialist's weight tables across the second axis (marking routed inputs for cross-slice summing during backward). Production designs also overlap these network swaps with always-active shared specialist math and pair them with out-of-graph load balancing to cap straggler skew.

This bottoms out in **Waiting and Moving Data**: total layer speed is set by dynamic cross-chip word movement, multiple-of-8 row padding, and the single slowest chip's maximum queue length rather than the cluster average.

## Where This Stops Working — and How to Disprove It

Variable-length exchanges require a host synchronization step to read incoming row counts, and severe traffic skew still stalls every other chip at the return barrier. Furthermore, keeping whole specialists on single chips fails memory limits whenever an individual specialist exceeds one chip's capacity unless two-dimensional expert width-splitting is turned on.

To disprove this explanation, replay the 4-chip traffic table (`[8, 8, 10, 6]` sent by Chip 0; `[31, 29, 35, 33]` received across Chips 0–3) and pad each local specialist to a multiple of 8. If every chip finishes in 32 rows of time with 0 percent straggler wait, or if batched multiplies run at full hardware speed with zero padding rows, this movement, skew, and padding explanation is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Expert Parallelism (EP) | Placing disjoint whole subsets of routed experts (`num_experts // ep_degree`) onto separate GPUs |
| Variable-Split `all_to_all_single_autograd` | Two-step metadata-then-payload rank-to-rank token dispatch and combine that avoids dropping tokens |
| `TOKEN_GROUP_ALIGN_SIZE_M = 8` (`_permute` / `_unpermute`) | Triton kernel reordering received tokens by local expert ID and padding each expert to multiples of 8 for `torch._grouped_mm` |
| `ReordererSequenceParallel` | Splitting tokens across borrowed `tp_mesh` ranks before dispatch when `etp_enabled = False` |
| Expert Tensor Parallelism (`ETP`) | Slicing oversized individual experts across a 2D `("ep", "etp")` sub-mesh (`Shard(0)` on `ep`, `Shard(1)`/`Shard(2)` on `etp`) |

- **Verified Upstream Survey:** `umar-jamil-distributed-training-concepts-research/research/deep-surveys/11-expert-parallelism-all-to-all-and-etp.md`
- **Pinned Source:** `raw-material/torchfeather/torchfeather/distributed/expert_parallel.py` (SHA-256: `afed23eca13e203a4a1c9b617d019f97e7a864aecf1571926786e304f05f1839`)
- **Upstream MML Packet:** `umar-jamil-distributed-training-concepts-research/mml/11-expert-parallelism-all-to-all-and-etp.json`
- **Evidence Boundary:** `expert_parallel.py`, `utils.py`, and `kernels.py` establish the exact split math, `[31, 29, 35, 33]` skew example, multiple-of-8 padding, and 2D ETP slicing; live InfiniBand/NVLink transfer latency depends on cluster hardware.
