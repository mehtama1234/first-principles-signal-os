# Deep Survey 11: Sending Tokens to Experts Across AI chips

> **Core Limit:** Waiting and Moving Data  
> **Course:** `umar-jamil-distributed-training-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? When specialists live on different AI chips, how do you send every word to the right specialist and bring the answers back without everyone waiting on one overloaded chip?

Each AI chips first trades quick headcounts so everyone knows how many items to send and receive, then ships each word directly to the AI chips holding its specialist. After the specialists finish, a second swap returns answers to their senders. Wait time shrinks only when words are balanced across AI chips and packed to hardware alignment.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** ExpertParallel replaces dense AllReduce with a two-stage variable-split all_to_all_single dispatch/combine, Triton-based _permute alignment to multiples of 8, and optional ExpertTensorParallel (ETP) 2D splitting across chips.

**Why that mechanism works:** splitting across chips whole experts across EP ranks eliminates expert-weight duplication while variable-split All-to-All avoids fixed-capacity token drops, and ETP slices oversized experts across a 2D (ep, etp) sub-mesh.

**Why this hits a hard limit (Waiting and Moving Data):** Reduces the waiting or movement limit where cross-rank token transfers, uneven hot-expert queues, and unaligned memory blocks stall distributed split-expert execution.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If all ranks had to wait equally long regardless of token skew, or if unaligned token counts ran grouped matrix multiplies at full number grids-core speed without padding, data movement and alignment would not be the bottleneck.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **ExpertParallel (all_to_all_single_autograd)** | Direct rank-to-rank token swap that sends each token only to the desk owning its chosen expert. |
| **TOKEN_GROUP_ALIGN_SIZE_M = 8** | The block-size packing rule ensuring every local expert's token count is a multiple of 8 for grouped GEMM. |
| **ExpertTensorParallel (ETP)** | Slicing each individual expert's weight matrices across a 2D (ep, etp) sub-mesh when one desk is too small. |

- **Original Course Title:** Deep Survey 11: Sending Tokens to Experts Across GPUs (Expert Parallelism and All-to-All)
- **Pinned Primary Source:** `raw-material/torchfeather/torchfeather/distributed/expert_parallel.py` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab11_expert_parallelism_all_to_all_and_etp.py`
