# Deep Survey: live answering speed-vs-memory ceiling — prompt-reading vs. word-by-word writing, KV-Cache & Batching

> **Core Limit:** Waiting and Moving Data  
> **Course:** `google-deepmind-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can a model read a thousand-word prompt in a blink yet spend much longer per word while writing its reply?

While reading a prompt, the reader scans every word on the page in one pass after pulling the book off the shelf once. While writing a reply, the reader makes full trips back to the shelf and reloads old notes just to write one word. When old notes are compressed tightly, however, each trip carries far fewer bytes and writing speeds up.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Compress per-token saved prompt memory via Grouped-Query Attention (GQA) or Multi-head hidden Attention (MLA) and batch word-by-word writing steps up to the fast chip memory capacity ceiling.

**Why that mechanism works:** Shrinking KV bytes per token directly cuts fast chip memory reads on every word-by-word writing step and frees fast chip memory space for larger word-by-word writing batches that amortize weight fetches across more sequences.

**Why this hits a hard limit (Waiting and Moving Data):** It relieves the fast chip memory bandwidth and capacity movement wall that throttles autoregressive token generation.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If doubling word-by-word writing batch size from 16 to 32 at 32K context length fails to increase attention throughput while weight memory bandwidth is not saturated, then per-sequence saved prompt memory reads are not capping word-by-word writing attention intensity.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Prefill vs. Decode** | reading the whole page at once versus writing one word per shelf trip |
| **KV Cache** | the growing stack of past notes reloaded on every generated word |
| **Grouped-Query / Multi-head Latent Attention (GQA / MLA)** | shrinking saved notes so each shelf trip moves far fewer bytes |

- **Original Course Title:** Deep Survey: Inference Roofline — Prefill vs. Decode, KV-Cache & Batching
- **Pinned Primary Source:** `research/deep-surveys/inference-prefill-decode-roofline.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab06_inference_prefill_decode_roofline.py`
