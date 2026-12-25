# Splitting Chip State and Separating Reading from Writing Cuts Hardware Stalls

> **Core Limit:** Waiting and Moving Data · **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does Treating Chip Speed as One Fungible Pool Stall Both Training and Serving?

Peak chip math speed rarely tells you how fast an AI system actually runs. What governs real speed is how many math steps the chip completes for every byte hauled across memory wires and network cables.

In training, duplicating full copies of weights, gradients, and update tables across every chip wastes scarce chip memory and blocks larger models. In live serving, mixing heavy prompt-reading jobs with word-by-word writing jobs on the same chips causes incoming prompts to freeze every active writer. Splitting training states cleanly across chips and placing prompt reading and word writing onto separate chip pools directly removes those movement and queueing stalls.

## Why Unfused Operations, Duplicated Training States, and Shared Serving Pools Waste Silicon

Modern AI workloads run into three distinct data-movement walls:

1. **Unfused chip steps:** Running simple element-by-element math as separate steps reads and writes full number tables to slow main chip memory on every tiny step. Worse, on newer chips like B200, raw table-multiply speed doubled faster than on-chip memory wire speed and special exponential circuits, turning non-multiply stalls into major bottlenecks.
2. **Duplicated training memory:** Standard data-parallel training keeps a full copy of model weights, gradients, and update-rule tables on every chip, multiplying memory waste by the number of chips in the cluster.
3. **Cross-stage serving interference:** Live serving splits into two opposite hardware regimes. Reading an entire prompt in parallel does heavy table math and sets the first-word wait time. Writing one word at a time per user does tiny single-row math while waiting on memory wires, setting the between-word pace. Sharing one chip pool lets every incoming long prompt freeze active writers and locks both stages into the exact same chip-splitting layout.

## Why Fused On-Chip Steps, Partitioned Training State, and Separate Serving Pools Lift Real Output

Three coordinated system changes directly attack the **Waiting and Moving Data** wall:

1. **Fuse operations inside fast on-chip memory:** Combining adjacent steps into fused on-chip routines keeps intermediate numbers next to the math units instead of bouncing them to main chip memory, while co-designing chip routines for newer hardware minimizes stalls on slower special-function units.
2. **Partition training state across chips:** Instead of duplicating weights, gradients, and update tables on every chip, partitioning those three tables evenly across $N$ chips cuts per-chip memory by up to $N\times$. Overlapping cross-chip gather and scatter steps with forward and backward math hides the network traffic behind active computation.
3. **Split prompt reading and word writing onto separate pools:** Assigning prompt reading and word writing to dedicated chip pools lets each pool pick its own chip-splitting layout for its exact time target—eliminating cross-stage freezes while placing matching layers close together so saved word states move over fast links. In verified OSDI benchmarks, splitting the two pools served up to **7.4× more requests** or met **12.6× tighter speed targets** while keeping **over 90% of requests** within response-time limits.

## Where Partitioning and Pool Splitting Stop Working — and How to Disprove It

Separating states and pools trades local stalls for cross-chip data transfer, which sets a clear boundary:

- **Slow cross-chip links:** If sending saved word states between reading chips and writing chips—or gathering partitioned training weights across nodes—takes longer than the local stalls it removes, splitting adds delay instead of cutting it.
- **Very short prompts:** When incoming prompts are tiny, reading a prompt barely pauses active writers, so separate pools pay transfer overhead without removing meaningful freezes.

**How to disprove this explanation:** Simulate mixed prompt-reading and word-writing traffic under strict first-word and between-word targets, comparing shared chips against split pools while counting exact state-transfer time. If separating math-heavy reading from memory-wire-heavy writing does *not* cut tail between-word stalls and raise on-time completed work when transfer time is shorter than shared-chip freezes, the waiting-and-movement explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **Roofline Model & Kernel Fusion (`arXiv:2603.05451`)** | Comparing FLOPs per byte moved against peak compute and HBM bandwidth; fusing ops in SRAM to hide asymmetric B200 scaling. |
| **ZeRO / FSDP State Sharding** | Partitioning optimizer moments, gradients, and weights across $N$ GPUs and overlapping all-gather / reduce-scatter with compute. |
| **Prefill vs. Decode Phase Conflict** | Compute-bound parallel prompt reading (TTFT) colliding with memory-bandwidth-bound single-token generation (TPOT). |
| **DistServe Disaggregated Serving (`arXiv:2401.09670`)** | Separate prefill and decode GPU pools with phase-specific parallelism serving up to 7.4× more requests or 12.6× tighter SLOs (>90% compliant). |

- **Pinned Source:** `d2l-dive-into-deep-learning-concepts-research/research/deep-surveys/hardware-roofline-sharding-and-disaggregated-serving.md`
- **Source SHA-256:** `b1e7ebf3c1c07715dc276a679b40a4a2a1fea1b15de68ec0356acf096fa451ae`
