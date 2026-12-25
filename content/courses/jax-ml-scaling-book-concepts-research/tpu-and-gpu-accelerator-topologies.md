# Mapping Frequent Splits Across Slow Cross-Rack Links Stalls Every Chip

> **Core Limit:** Waiting and Moving Data · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does mapping high-frequency model splits across slow inter-node cables instead of fast local links waste most of a cluster's math power?

High-level model code looks identical no matter how chips are wired together, yet physical datacenter wiring has a steep speed hierarchy. Inside a local group of chips, short direct cables move 450 to 900 billion bytes per second per chip. Across separate server racks, network links often drop to around 50 billion bytes per second—an order-of-magnitude cliff.

When a training layout places frequent per-layer exchanges across those slower cross-rack links, every chip finishes its local matrix math and then sits idle waiting on messages over the narrow wire.

## Ignoring Asymmetric Silicon and Multi-Tier Wiring Collapses Utilization

Two physical realities inside and between modern AI chips break naive hardware-agnostic code:

1. **Steep inter-chip bandwidth cliffs:** Standard server clusters connect 8 chips (or 72 chips inside newer rack-scale fabrics) through fast local switches, then fall back to slower multi-tier datacenter networks across servers. By contrast, direct-wired 2D and 3D grid supercomputers connect each chip straight to its nearest neighbors with uniform link speed and use optical switches to rewire 4,096-chip slices around failed cubes and match job shapes—at less than 5 percent of system cost and less than 3 percent of power, delivering 2.1x higher speed and 2.7x higher speed per watt than the prior generation, alongside specialized embedding cores that speed up embedding workloads 5x to 7x using 5 percent of chip area and power.
2. **Asymmetric scaling inside each chip:** On newer flagship chips, matrix-multiply circuits doubled in speed while on-chip shared memory bandwidth and special math units (like exponentials) scaled more slowly. Older kernel designs stall on those slower support units until engineers redesign asynchronous pipelines and emulate exponentials in software—reaching 1,613 trillion 16-bit math operations per second (71 percent utilization).

## Matching Each Communication Pattern to Its Physical Link Tier Keeps Circuits Fed

Keeping large clusters busy requires aligning software communication frequency directly with hardware wire tiers:

1. **Confine per-layer math splits to fast local links.** Keep high-frequency per-layer sums strictly inside the fast local server fabric or nearest-neighbor grid links where bandwidth is 450 to 900 billion bytes per second per chip.
2. **Reserve outer datacenter links for infrequent updates.** Place batch-level weight-gradient averages and sequential pipeline handoffs onto slower cross-rack cables where exchanges happen far less often and can overlap with compute.
3. **Use reconfigurable optics or wider local fabrics to expand fast domains.** Optical circuit switches dynamically shape 3D grid slices without expensive multi-tier electrical switches, while 72-chip switched racks push the local bandwidth cliff outward.

This directly addresses **Waiting and Moving Data**: it prevents narrow cross-rack links and slower on-chip support units from starving matrix circuits.

## Where This Stops Working — and How to Disprove It

If an entire model and batch fit comfortably inside one fast local domain (such as a single 8-chip server or a 64-chip direct-wired cube), cross-rack cable limits never activate. Likewise, hardware advances like optical switches or redesigned attention pipelines only pay off when user code actually maps frequent splits onto the fast links.

**Disproof test:** Run an 8-way per-layer split across fast 450 billion bytes per second local links and compare it against running the exact same split across 50 billion bytes per second cross-server links at fixed model width. If moving the frequent sync onto the slower cables fails to inflate communication time by roughly 9x and sharply cut useful math utilization, then the physical wiring hierarchy explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| TPU Systolic MXU, VPU & SparseCores | Large $128 \times 128$ matrix arrays, vector units, fast on-chip VMEM, and 5%-area embedding units (5x–7x speedup) |
| TPU v4 3D Torus ICI & OCS (`arXiv:2304.01433`) | Direct neighbor Inter-Chip Interconnect plus Optical Circuit Switches (<5% cost, <3% power, 2.1x perf, 2.7x perf/W over v3) |
| GPU SMs, NVLink/NVSwitch vs. InfiniBand Fat-Tree | Streaming Multiprocessors with fast intra-node/NVL72 fabric versus narrower cross-node RDMA links |
| Asymmetric Hardware Scaling (`arXiv:2603.05451`) | Blackwell B200 Tensor Cores outpacing SRAM bandwidth and exponential units; FlashAttention-4 hits 1,613 TFLOPs/s (71% BF16) |
| Bisection Bandwidth | Total traffic capacity across the narrowest cut dividing a cluster in half ($O(N^{(k-1)/k})$ on a $k$-D torus) |

- **Primary Source:** `research/deep-surveys/tpu-and-gpu-accelerator-topologies.md`
- **Source SHA-256:** `09563fe2581c639a91102c5a3a45457941f7940f152cd368d3dd0b0d9a7187dd`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab02_tpu_gpu_topologies.py`
