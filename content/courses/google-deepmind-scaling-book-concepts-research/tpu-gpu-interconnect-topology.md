# Deep Survey: TPU Torus vs. AI chips NVLink/InfiniBand Topology & Collectives

> **Core Limit:** Waiting and Moving Data  
> **Course:** `google-deepmind-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can spreading a job from eight chips to sixteen chips suddenly make every step slower instead of faster?

Inside one building, workers pass boxes down a wide hallway with almost no traffic. Adding a ninth worker forces boxes across a narrow bridge between rooms, causing a sudden slowdown. When every worker shares the same wide fabric, however, adding more rooms keeps pace instead of stalling.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Map high-frequency number grids or expert communication strictly inside the fast scale-up domain (intra-node NVLink or local TPU torus axes) and reserve slow scale-out links for low-frequency data or pipeline stages.

**Why that mechanism works:** Keeping frequent per-layer reductions on links with 3-9x higher bandwidth prevents slow cross-node NICs from serializing every layer's forward and backward pass.

**Why this hits a hard limit (Waiting and Moving Data):** It stops inter-node wire bandwidth from dominating step time across the entire cluster.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If running number grids parallelism at TP=16 across two 8-AI chips nodes connected by 50 GB/s InfiniBand achieves the same step-time scaling as TP=16 inside a single 72-AI chips NVLink domain, then the node-boundary bandwidth cliff is not governing collective time.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Scale-Up vs. Scale-Out Domain** | the wide building hallway versus the narrow bridge between buildings |
| **3D Torus ICI** | direct neighbor-to-neighbor hallways arranged in a three-dimensional grid |
| **Bisection Bandwidth** | the total traffic capacity across the narrowest cut splitting the cluster in two |
| **Node-Limited MoE Routing** | capping how many bridges any single token is allowed to cross |

- **Original Course Title:** Deep Survey: TPU Torus vs. GPU NVLink/InfiniBand Topology & Collectives
- **Pinned Primary Source:** `research/deep-surveys/tpu-gpu-interconnect-topology.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_tpu_gpu_interconnect_topology.py`
