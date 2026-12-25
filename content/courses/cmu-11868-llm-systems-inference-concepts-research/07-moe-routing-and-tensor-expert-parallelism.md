# Deep Survey 07: split-expert Routing and number grids-Expert Parallelism

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## If a giant workshop splits specialists across different rooms so each job only visits a few of them, why can one crowded room still stall the entire workshop?

A router sends each job to only a few specialist rooms instead of every room, which keeps total work small. Every team must still wait at the end of a step until the slowest room finishes and sends results back across the wall between buildings. If too many jobs crowd into one popular room, or if rooms sit across slow walls, the whole workshop stalls.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Sparse Mixture-of-Experts replaces each dense feed-forward layer with many smaller expert networks (plus shared experts) sharded across AI chips via Expert Parallelism, while keeping number grids Parallelism inside a single server node for shared attention layers.

**Why that mechanism works:** Each token activates only a small subset of experts (for example, 8 of 256 routed experts in DeepSeek-V3), decoupling total model parameter capacity from per-token floating-point operations.

**Why this hits a hard limit (Hard Physical Boundary Law):** Crossing AI chips and node boundaries requires synchronous all-to-all dispatch and combine collectives; hardware topology boundaries and per-device load balance directly bound tail latency when one overloaded expert becomes a straggler.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If routing skew (max-to-mean tokens per expert) is removed by balanced load distribution and all-to-all traffic stays within high-bandwidth intra-node NVLink, straggler stall and cross-node communication penalties will collapse to the uniform theoretical floor.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Expert Parallelism (GShard / DeepEP / EPLB)** | placing different specialist rooms on separate AI chips and balancing their crowds |
| **Tensor Parallelism (Intra-Node)** | splitting shared matrix math only across AI chips inside the same fast-linked server |
| **All-to-All Dispatch and Combine** | two synchronized trips sending jobs across device walls to specialist rooms and bringing results back |
| **Expert-Level & Device-Level Balance Loss** | penalties that keep the router from crowding all jobs into a few rooms |

- **Original Course Title:** Deep Survey 07: MoE Routing and Tensor-Expert Parallelism
- **Pinned Primary Source:** `raw-material/auto-ingested/llmsys-17-moe-3aa3125f9ccdd4bb7109ef077fbe9260.txt` (`sha256: pinned-in-course...`)
