# Deep Survey 03: 5D Parallelism & Interconnect Economics

> **Core Limit:** Waiting and Moving Data  
> **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can splitting one big job across more machines actually stall the whole cluster?

Splitting a model across machines frees memory, but every split creates new handshakes across the bridge between them. If heavy handshakes cross a narrow bridge or a pipeline leaves workers waiting on the slowest machine, total speed drops. Adding machines pays off only when heavy handshakes stay on fast local links and batches stay large enough to keep everyone busy.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** 5D parallelism (DP, FSDP/ZeRO, TP, PP, EP) maps each splitting across chips axis onto matching hardware interconnects—keeping number grids Parallelism inside fast NVLink nodes while running FSDP, Pipeline, and Expert Parallelism across slower InfiniBand links with overlapped communication.

**Why that mechanism works:** splitting across chips weight-update states and weights cuts per-AI chips static memory from 16 bytes/param to fit 80 GiB fast chip memory, while confining blocking per-layer AllReduces to 900 GB/s NVLink prevents 10x slower inter-node links from stalling every layer.

**Why this hits a hard limit (Waiting and Moving Data):** Directly addresses the waiting_or_movement bottleneck across multi-tier cluster interconnects and synchronous pipeline/straggler barriers.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If inter-node InfiniBand bandwidth equaled intra-node NVLink bandwidth and hardware had zero stragglers or failures, placing number grids Parallelism across nodes would show no communication cliff.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **FSDP / ZeRO-3** | splitting across chips model state across AI chips and gathering weights on demand |
| **Tensor Parallelism (TP) AllReduce** | frequent per-layer handshakes that require a wide local NVLink bridge |
| **1F1B Pipeline Bubble** | startup and cooldown waiting time proportional to (PP-1)/(M+PP-1) |

- **Original Course Title:** Deep Survey 03: 5D Parallelism (DP/FSDP/TP/PP/EP) & Interconnect Economics
- **Pinned Primary Source:** `research/deep-surveys/multi-dimensional-parallelism-and-communication.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab03_multi_dimensional_parallelism_and_communication.py`
