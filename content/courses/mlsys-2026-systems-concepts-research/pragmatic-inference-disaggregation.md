# Deep Survey: Pragmatic prompt-reading-word-by-word writing splitting into separate pools, Superchip Rotary Scheduling & Cold Starts

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `mlsys-2026-systems-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does separating prompt reading from word-by-word writing fix one stall yet create idle machines or slow startups unless the split adapts?

Putting a heavy reader and a steady writer on the same desk causes stalls whenever a long book arrives. Splitting them onto separate desks stops that clash, but the reader must now ship heavy notes across the room. If traffic shifts from long prompts to long answers, fixed desks sit idle while slow startup blocks new helpers. This changes when workers can switch roles fast and ship notes over a fast link.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Beyond the Buzz maps the throughput-interactivity Pareto frontier of P/D splitting into separate pools, TriInfer extends it to Hybrid Encode-prompt-reading-word-by-word writing (EPD) for multimodal models, SuperInfer adds rotary KV scheduling on coherent superchips, and Breaking the Ice profiles vLLM V1 cold-start overhead.

**Why that mechanism works:** Separating compute-heavy encoding and prompt-reading from memory-bound word-by-word writing stops long prompts from preempting active word-by-word writing tokens, while hybrid role switching and rotary superchip memory prevent stranded pools and head-of-line blocking.

**Why this hits a hard limit (Hard Physical Boundary Law):** Resolves conflicting time to first word and TBT service boundaries without wasting AI chips pools on static P/D splits or losing autoscaling elasticity to slow torch.compile cold starts.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If input-to-output length ratios were permanently fixed, saved prompt memory transfer took zero time, and spinning up a fresh vLLM worker took under 100 milliseconds, static splitting into separate pools would always dominate colocation and hybrid role switching.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Prefill-Decode Disaggregation (Beyond the Buzz)** | splitting prompt reading and token writing onto separate AI chips pools |
| **Hybrid EPD Disaggregation (TriInfer)** | separating image encoding, text reading, and text writing across flexible pools |
| **SLO-Aware Rotary Scheduling (SuperInfer)** | rotating active memory notes cleanly across coherent CPU-AI chips links without stalling |
| **vLLM Cold-Start Latency (Breaking the Ice)** | startup delay from weight loading, compilation, and graph capture during autoscaling |

- **Original Course Title:** Deep Survey: Pragmatic Prefill-Decode Disaggregation, Superchip Rotary Scheduling & Cold Starts
- **Pinned Primary Source:** `research/deep-surveys/pragmatic-inference-disaggregation.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab05_pragmatic_inference_disaggregation.py`
