# TPU & AI chips Microarchitecture, Torus/OCS Interconnects & NVLink Fabrics

> **Core Limit:** Waiting and Moving Data  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does mapping high-frequency model splits across slow inter-node cables instead of fast local links waste most of a cluster's math power?

Inside a local neighborhood of chips, wide private lanes move huge traffic almost instantly, while crossing to another rack squeezes through a narrow bridge. Splitting a layer's tightest work across that narrow bridge stalls every chip waiting on replies. Keeping frequent chatter inside the fast neighborhood and saving bridges for rare updates keeps the cluster busy, unless optical switches widen the paths.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** TPU pods wire chips in 2D/3D toruses with Optical Circuit Switches (OCSes), while AI chips clusters pair fast intra-node NVLink domains with slower inter-node InfiniBand/RoCE fat-trees.

**Why that mechanism works:** Aligning high-frequency collectives (number grids parallelism) to fast local ICI/NVLink lanes and lower-frequency collectives (data/pipeline parallelism) to scale-out bridges matches each communication volume to the physical link tier that can sustain it without stalling compute.

**Why this hits a hard limit (Waiting and Moving Data):** It removes cross-rack link saturation and respects asymmetric hardware scaling (e.g. Blackwell B200 number grids cores outpacing memory/non-matmul units in arXiv:2603.05451, and TPU v4 OCS pods scaling to 4,096 chips at <5% cost in arXiv:2304.01433).

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare an 8-way number grids Parallel AllReduce mapped onto 450 GB/s intra-node NVLink/ICI versus 50 GB/s inter-node scale-out links at fixed model width; if moving TP onto the slower bridge did not inflate collective time ~9x and collapse MFU, the topology-hierarchy explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **TPU 3D Torus ICI & Optical Circuit Switches (OCS)** | direct neighborhood lanes between TPU chips plus reconfigurable optical switches connecting 64-chip cubes |
| **GPU NVLink / NVSwitch vs. InfiniBand Fat-Tree** | wide local lanes inside a AI chips node versus narrower cross-node network bridges |
| **Asymmetric Hardware Scaling** | matrix math units doubling faster than memory bandwidth or special-function units across chip generations |
| **Bisection Bandwidth** | total traffic capacity across the narrowest cut dividing a cluster in half |

- **Original Course Title:** TPU & GPU Microarchitecture, Torus/OCS Interconnects & NVLink Fabrics
- **Pinned Primary Source:** `research/deep-surveys/tpu-and-gpu-accelerator-topologies.md` (`sha256: pinned-in-course...`)
