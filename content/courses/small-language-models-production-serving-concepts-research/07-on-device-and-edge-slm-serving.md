# Deep Survey 07: On-Device and Edge SLM Serving

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `small-language-models-production-serving-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a small language model that looks tiny on paper still run out of memory or slow to a crawl after two turns on a smartphone?

Running a model directly on a phone or laptop hits three hard physical walls: total memory, memory bandwidth, and chip heat. Lowering weight precision and shrinking conversation history lets the model fit under the memory ceiling and stream faster. Even then, heat buildup forces phones to slow down sharply within just a couple of back-and-forth turns.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Co-design on-device small models with 4-bit or lower-bit weight number rounding (such as AWQ, MXFP4, or ternary weights), hybrid step-by-step system or convolution layers that shrink attention cache growth, and hardware-aware runtimes instead of porting full-precision all-attention transformers.

**Why that mechanism works:** Packing each weight into 4 bits cuts memory footprint and per-token memory reads by roughly 4 times, while replacing most full-attention layers with step-by-step system or short-convolution layers prevents the conversation cache from ballooning at long context lengths.

**Why this hits a hard limit (Hard Physical Boundary Law):** It directly respects the hard physical boundary constraints of consumer devices—fixed 8 to 24 GB RAM ceilings, finite memory bandwidth per generated token, and strict thermal envelopes that throttle sustained mobile speed by nearly half within two iterations.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Measure sustained tokens per second, peak RAM, and energy across ten consecutive long-context turns on a target smartphone or 8 GB edge board; if throughput drops by 50% due to thermal throttling or memory overflows before target context length, cold-start benchmark claims do not hold in deployment.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Activation-Aware Weight Quantization (AWQ)** | 4-bit weight compression that protects the top 0.1%-1% salient channels using activation magnitudes |
| **KV-Cache Memory Footprint** | the growing workspace memory needed to store prior conversation tokens during generation |
| **Hybrid SSM / Gated DeltaNet Architecture** | replacing most full-attention layers with fixed-state layers so 64K-token context fits in ~1.55 GiB instead of ~7.50 GiB |
| **Thermal Throttling** | chip heat buildup forcing a smartphone to lose nearly half its sustained token speed within two iterations |

- **Original Course Title:** Deep Survey 07: On-Device and Edge SLM Serving
- **Pinned Primary Source:** `raw-material/auto-ingested/slm-survey-2501-05465.txt` (`sha256: pinned-in-course...`)
