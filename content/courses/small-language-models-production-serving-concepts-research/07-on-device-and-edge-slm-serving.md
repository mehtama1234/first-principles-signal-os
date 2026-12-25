# Device Memory Ceilings, Memory Pipe Speed, and Chip Heat Govern On-Device Models More Than Raw Math Speed

> **Core Limit:** Hard Physical Boundary Law · **Course:** `small-language-models-production-serving-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a small text model that looks tiny on paper still run out of memory or slow to a crawl after two turns on a smartphone?

Moving a text model off cloud servers onto a smartphone, laptop, or 8-gigabyte, 15-watt embedded board removes network wait time, works offline, and keeps private data on the device.

Yet once a model runs locally, peak math speed stops being the main constraint. Three hard physical walls take over immediately:

1. **Total workspace memory:** Both the stored model weights and the growing saved conversation history must fit inside fixed device memory alongside the operating system, or the app crashes outright.
2. **Memory pipe speed:** Every single generated word requires reading the entire active weight set from memory into the processor, capping output speed at memory transfer rate divided by active weight bytes plus history bytes read.
3. **Chip heat:** Compact battery-powered devices cannot shed heat fast enough for continuous generation, forcing the chip to cut its own clock speed within seconds.

## Why Cold-Start Benchmarks and Naive Mobile Offloading Break

Real hardware profiling exposes three common traps in edge deployments:

- **Cold-start speed hides rapid heat slowdowns:** Testing a 4-bit 1.5-billion model across two flagship smartphones, a single-board computer, and a laptop showed heat is the binding limit on phones—a flagship phone lost nearly half its word-generation speed within just two back-and-forth turns.
- **Sending work to a dedicated mobile accelerator can backfire:** Stage-by-stage profiling found general phone processors beat mobile neural accelerators by up to 1.6 times when reading prompts, mobile accelerators added only 1.05 to 1.2 times speed during word writing, and aggressive offloading increased energy use by up to 51%. Poor runtime software stacks alone caused up to 10-fold speed-and-energy gaps on the same chip.
- **Sparse total weights still hit the memory wall:** A sparse 21-billion model that activates only 3.6 billion weights per word has small per-word math cost, yet still requires 16 gigabytes of memory even in 4-bit storage unless inactive expert blocks are streamed on demand from slower flash storage.

## Why Co-Designing Four-Bit Weights, Lean History Layers, and Heat-Aware Runtimes Fixes the Root Limit

These limits bottom out in a **hard physical boundary law**: fixed device memory, finite memory pipe speed, and strict heat budgets cannot be crossed without crashing or throttling.

Edge-ready models respect all three walls directly:

- **Shrink weight storage to 4 bits or fewer:** Protecting the top 0.1% to 1% of high-signal channels with 4-bit packing and fused unpacking delivers 3 to 4 times speedups over 16-bit serving and runs inside an 8-gigabyte, 15-watt embedded board. Native 1.58-bit ternary models deliver up to 10 times memory savings and 2.65 times faster processor speeds, while mixed-precision layer compression shrank a 0.6-billion model from 1.11 gigabytes to 0.19 gigabytes with 15.16 times faster word generation.
- **Replace most full-history layers with fixed-size state layers:** A 2.7-billion model using 80% running-state layers and 20% full-check layers needs only 1.55 gibibytes of memory at a 64,000-word context versus 7.50 gibibytes for an all-attention model. Other edge designs run inside 2 to 3 gigabytes of memory, or exceed 20 words per second on consumer processors inside roughly 1 gigabyte by pairing compact active slices with solid-state storage streaming.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Dropping below 4 bits per weight triggers sharp reasoning accuracy drops—especially on smaller models and harder multi-step tasks—requiring compression-aware training rather than simple post-training rounding. Streaming inactive expert blocks from flash storage avoids memory crashes but adds flash read delays.

**How to disprove it:** Measure sustained words per second, peak memory, and battery draw across ten consecutive long-context turns on the real target phone or 8-gigabyte board. If speed drops by half from chip heat or memory overflows before reaching the target document length, cold-start benchmark claims do not hold in live deployment.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **Activation-Aware Weight Quantization (AWQ)** | 4-bit weight compression protecting the top 0.1%–1% high-signal channels via activation magnitudes |
| **KV-Cache Memory Footprint** | Growing workspace memory holding prior conversation tokens during long-context generation |
| **Hybrid SSM / Gated DeltaNet Architecture** | Replacing most full-attention layers with fixed-state layers (`1.55 GiB` vs. `7.50 GiB` at 64K context) |
| **Thermal Throttling** | Chip heat buildup forcing a smartphone (e.g., iPhone 16 Pro) to lose nearly half its speed within two turns |
| **Sub-4-Bit QAT (`BitNet b1.58`, `EdgeRazor`)** | Training directly for 1.58-bit or mixed-bit weights to shrink edge memory up to 10x |

- **Primary Source:** `small-language-models-production-serving-concepts-research/raw-material/auto-ingested/slm-survey-2501-05465.txt`
- **Source SHA-256:** `96300574940a7792b73b4d9115dfa4d752a84ba73a3f22edcf788fdf22c322d3`
- **Inspection Scope:** `selected_sections_read`
