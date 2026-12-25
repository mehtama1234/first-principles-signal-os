# Crossing a Node Boundary Drops Inter-Chip Speed by Three to Nine Times

> **Core Limit:** Waiting and Moving Data · **Course:** `google-deepmind-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can spreading a job from eight chips to sixteen chips suddenly make every step slower instead of faster?

When a model outgrows one chip, the cables connecting chips replace on-chip memory wires as the speed ceiling. Software often shows a cluster as a flat list of identical devices, hiding a sharp physical divide in the cables underneath.

Inside a single server box of eight chips, dedicated short-range cables carry hundreds of gigabytes per second between every pair of chips. Adding a ninth chip forces traffic out of that box onto longer datacenter network cables that are 3x to 9x slower. Every layer that waits for all chips to sync now runs at the speed of the slowest cross-box cable.

## Treating a Two-Tier Cluster as a Flat List Exposes the Bandwidth Cliff

Modern AI clusters follow two very different wiring designs, and ignoring either one stalls the entire machine:

- **Two-tier switched servers:** Inside an eight-chip server, fast internal switches give each chip 450 billion bytes per second of one-way bandwidth on older flagship servers, and up to 900 billion bytes per second one-way (1.8 trillion bytes per second round-trip) inside newer 72-chip racks. Across separate servers, traffic drops onto network cards running around 50 billion bytes per second per chip. Splitting a layer across 16 chips on two 8-chip boxes pushes per-layer traffic over that 3x to 9x cliff.
- **Direct neighbor-to-neighbor grids:** Other clusters wire each chip directly to its nearest neighbors in a 2D or 3D loop with no central electrical switches. Every chip has uniform link speed to its neighbors, scaling cleanly to 9,216 chips with 9.6 trillion bits per second of link capacity per chip. However, messages must hop across intermediate chips, and global all-to-all swaps hit a narrow cross-section limit that grows linearly with ring length on a 1D loop.

When engineers split frequent per-layer math across slow cross-box cables—or route split-expert words uniformly across dozens of servers—every chip stalls waiting for the weakest wire.

## Matching Communication Frequency to Physical Wire Tiers Removes the Stall

The fix is to place high-frequency, per-layer exchanges strictly inside the fast local wiring domain and reserve slower outer links for infrequent or easily overlapped traffic:

1. **Keep per-layer splits inside the fast domain.** On 8-chip servers, keep per-layer matrix splits within the 8 local chips; on 72-chip switched racks (with 130 trillion bytes per second of total internal switch capacity), that fast domain expands to 72 chips. On direct-wired 3D grids, map frequent exchanges along local grid axes so ring transfers split across multiple axes at once.
2. **Bound cross-box routing for split-expert models.** On servers with a 3.2x gap between internal links (160 billion bytes per second) and cross-box links (50 billion bytes per second), capping each word to visit at most 4 servers lets fast internal links absorb most of the traffic.
3. **Reserve outer links for coarse syncs.** Pipeline handoffs and batch-level gradient averages happen far less often and can overlap with math across slower cross-box cables.

This directly targets **Waiting and Moving Data**: it aligns data movement volume with the physical capacity of each wire tier.

## Where This Stops Working — and How to Disprove It

Expanding the fast switched domain to 72 chips—or using uniform 3D grids across thousands of chips—pushes the bandwidth cliff outward, but does not remove physical hop delay or cross-section limits during global all-to-all swaps. Topology-aware placement also fails to help if software libraries do not overlap transfers with math.

**Disproof test:** Run a 16-way per-layer split across two 8-chip servers linked by 50 billion bytes per second network cards, and compare step-time scaling against running the exact same 16-way split inside a single 72-chip switched rack. If both achieve the same step-time scaling, then the cross-box bandwidth cliff is not governing collective time.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Scale-Up vs. Scale-Out Domain | Fast intra-node/rack links (NVLink / local ICI) versus slower cross-node network links (InfiniBand / RoCE) |
| 3D Torus ICI & OCS | Direct neighbor-to-neighbor Inter-Chip Interconnect links arranged in a 3D loop, reconfigured by Optical Circuit Switches (TPU v4, v5p, v7 Ironwood) |
| NVLink / NVSwitch (GB200 NVL72) | All-to-all switched GPU fabric (450 GB/s uni on H100; 900 GB/s uni / 1.8 TB/s bi per GPU, 130 TB/s aggregate across 72 GPUs) |
| AllGather / ReduceScatter / AllReduce | Collective ring/switch patterns costing ~1x (AllGather/ReduceScatter) or ~2x (AllReduce) tensor size divided by link bandwidth |
| AllToAll & Bisection Bandwidth | Full cross-chip shuffle limited by the narrowest wire cut splitting a cluster in half (grows linearly with $N$ on a 1D ring) |
| Node-Limited MoE Routing | DeepSeek-V3's router cap limiting each token to at most 4 nodes on H800 (160 GB/s NVLink vs. 50 GB/s IB) |

- **Primary Source:** `research/deep-surveys/tpu-gpu-interconnect-topology.md`
- **Source SHA-256:** `26585976358d38dd327b068703256c609b27d1e16c931a9e0cfb9acc32c6c56a`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab02_tpu_gpu_interconnect_topology.py`
