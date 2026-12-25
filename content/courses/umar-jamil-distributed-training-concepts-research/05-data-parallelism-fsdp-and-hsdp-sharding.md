# Deep Survey 05: Splitting Model Memory Across AI chips

> **Core Limit:** Waiting and Moving Data  
> **Course:** `umar-jamil-distributed-training-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a cluster of AI chips train a model that is too big for any single chip's memory, without spending all their time passing weights over slow cables?

Each AI chips keeps only a small split of the model in its own memory and borrows missing pieces right before each layer runs. Once that step ends, it drops the borrowed pieces and shares only its updates. When the link between boxes is slow, you split weights only inside each fast box and keep full copies across boxes.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Instead of every AI chips storing a full copy of parameters, gradients, and weight-update states, FSDP splits across chips them across ranks, gathers weights right before each layer runs, and scatters summed gradients right after backward; HSDP restricts this splitting across chips to fast intra-node links and replicates across nodes.

**Why that mechanism works:** splitting across chips cuts static memory per AI chips by the shard group size, while keeping sharded gathers inside fast NVLink islands avoids waiting on slow inter-node network links during every layer.

**Why this hits a hard limit (Waiting and Moving Data):** Removes the single-AI chips memory wall while bounding the network waiting time caused by moving full layer weights across slow inter-node fabrics.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If you run full FSDP across slow inter-node Ethernet on a model that already fits in one node's memory, step time will worsen compared to HSDP or DDP because inter-node AllGather waiting exceeds compute time.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **DDP (Distributed Data Parallel)** | every worker keeps a full copy on their desk and averages updates once per step |
| **FSDP (Fully Sharded Data Parallel / ZeRO-3)** | workers split weights, gradients, and weight-update states, fetching pieces just in time |
| **HSDP (Hybrid Sharded Data Parallel)** | split inside a fast room (intra-node NVLink) and copy across rooms (inter-node DP) |
| **AllGather / ReduceScatter** | collectives that borrow missing splits before a step and return summed updates after |
| **Selective Activation Checkpointing (SAC)** | discarding cheap intermediate results and recomputing them during backward to save desk space |

- **Original Course Title:** Deep Survey 05: Splitting Model Memory Across GPUs (Data Parallelism, FSDP, and HSDP)
- **Pinned Primary Source:** `raw-material/torchfeather/torchfeather/distributed/model_parallel.py` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab05_data_parallelism_fsdp_and_hsdp_sharding.py`
