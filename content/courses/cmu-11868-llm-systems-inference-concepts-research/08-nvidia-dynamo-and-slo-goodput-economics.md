# Optimizing Raw Speed Breaks User Deadlines and Raises Real Cost

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can a Cluster Ship More Words per Second Yet Lose Money on Every Real User?

Engineering teams often measure an AI serving cluster by raw output—total requests or words finished per second—as a shortcut for cost per request. Yet interactive products like chat, live code completion, and multi-step assistants only earn revenue from replies that arrive inside strict time limits for both the first word and the steady pace of each following word.

When a shared cluster cranks up group sizes to push raw words per second higher, heavy prompt-reading jobs stall active word-writing jobs. Tail delays blow past user limits, and **on-time completed work** collapses even while the raw speed chart climbs. Optimizing the wrong score makes the true dollar cost per usable reply skyrocket.

## Why Chasing Raw Output Fails Under Mixed Interactive Workloads

Datacenter AI serving operates under brutal physical and economic pressure: model math demand has grown **4.2× per year**, and power (over 150 megawatts at 100,000-chip scale) is becoming the hard ceiling. Across that fleet, traffic mixes wildly different jobs—from offline training (which cares only about raw volume) to live code completion (which demands instant responses), with inputs stretching past 1 million words and long multi-step outputs.

Chasing raw total output on shared chips fails for two coupled reasons:

1. **Wrong metric hides missed promises:** Raw speed counts late replies as successes. A cluster that doubles raw words per second by piling more users onto shared chips can silently fail most users' first-word or between-word speed targets, driving up dollars per on-time reply.
2. **Coupled hardware forces interference:** Prompt reading is math-heavy while word writing is memory-wire-heavy. Forcing both onto the same chips means every long incoming prompt freezes active writers, and both stages are locked into the same chip count and splitting layout even though each stage wants a different setup.

## Why Fleet-Wide Pool Splitting, Cache-Aware Routing, and Live Planning Align Cost with Promises

Datacenter serving orchestrators directly fix the **Wrong Score vs. Real Goal** gap by scheduling the entire fleet around on-time completed work instead of raw volume:

1. **Separate reading and writing pools with live autoscaling:** Prompt reading and word writing run on independent chip pools with their own layouts. An online planner tracks live first-word and between-word delays, forecasts incoming demand using time-series predictors, and resizes reading and writing pools independently to hold deadlines. In a verified production deployment, live planning cut first-word wait by **80%** while using **5% fewer chips**.
2. **Fast offline search over cluster layouts:** Instead of burning **2 days** of expensive chip sweeps to guess the best split for a model, workload length, and speed target, an offline profiler searches the trade-off curve in **under 1 minute on a laptop** and outputs a ready-to-run cluster plan.
3. **Cache-aware fleet routing:** Rather than spreading requests blindly across servers, the router tracks which servers already hold matching opening word states and balances prefix hit rate against live queue load. In a verified 480-billion-parameter production test, cache-aware routing delivered **2× faster first-word wait**, **1.5× faster word-by-word pace**, and **1.6× higher words per second**.
4. **Four-tier memory offloading and fault-tolerant orchestration:** Saved word states spill cleanly across four tiers—fast chip memory, host server memory, local solid-state drives, and network storage—using a unified cross-node transfer layer. Combining split pools with multi-tier offloading delivered **2.2× faster first-word wait** across multi-turn chat, coding, and agent workloads, while topology-aware cluster scheduling migrates in-flight requests word-by-word if a server fails.

## Where Deadline-Driven Fleet Splitting Stops Working — and How to Disprove It

Fleet-wide splitting and live planning only beat simpler shared setups when **strict user time targets exist** and **traffic stays balanced**:

- **Offline batch jobs with no deadline:** For background jobs like offline post-training where raw volume *is* the real goal, shared chips match or beat split pools on dollars per million words without paying any cross-node state-transfer cost.
- **Short prompts and static ratios:** When prompts are very short and rarely reused, moving saved states across nodes adds delay without removing meaningful pauses. Likewise, a fixed ratio of reading chips to writing chips wastes hardware whenever traffic shifts abruptly from long-document reading to long-output reasoning unless the online planner resizes pools quickly.
- **Routing hotspots:** A cache-aware router that sends every matching prompt to one worker without weighing live queue depth will overload that worker and break its own deadlines.

**How to disprove this explanation:** Remove all first-word and between-word deadlines (treating every finished reply as equally valuable regardless of delay), or feed tiny prompts whose reading time never delays active writers. If split pools and deadline-driven planning still lower dollars per million words over shared chips there, the proxy-metric and interference explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **Goodput vs. Raw Throughput (TTFT / TPOT SLOs)** | Requests per second meeting both first-token and per-token latency targets (`$/good request`) versus raw total requests/sec. |
| **NVIDIA Dynamo Control & Data Plane** | Datacenter serving orchestrator layering P/D disaggregation, KV-aware routing, SLA planning, and tiered KV offloading over vLLM/SGLang/TensorRT-LLM. |
| **Online Planner & Offline AIConfigurator** | Live ARIMA/Prophet SLA autoscaler (80% TTFT drop with 5% fewer GPUs) and `<1 min` laptop config optimizer (vs. 2 days GPU sweeps). |
| **G1–G4 Tiered KV Memory & NIXL** | Spilling KV blocks across HBM (`G1`), Host DRAM (`G2`), Local SSD (`G3`), and Network Storage (`G4`) via a unified cross-node transfer API. |
| **Grove Orchestration (`PodClique` / `ScalingGroup`)** | Topology-aware Kubernetes scheduling with request cancellation and token-level migration on worker failure. |

- **Pinned Sources:**
  - `cmu-11868-llm-systems-inference-concepts-research/raw-material/auto-ingested/llmsys-26-dynamo-vikram-mailthody-0ddbeb69382d5c168b6d4636a82185.txt` (SHA-256: `1252b2cc96dadab0430db0b19d6c1ebbf6c96b987c6d12da75be13204c9f048e`)
  - `cmu-11868-llm-systems-inference-concepts-research/raw-material/auto-ingested/llmsys-30-serving-c4a70ab21cde01fb60068a256c6e163a.txt` (SHA-256: `05acbb11f0ad31c0d6a4347f5b603445633dd168e29c1d9ec5e87ed62f007605`)
- **Verification Lab:** `cmu-11868-llm-systems-inference-concepts-research/labs/lab08_dynamo_slo_goodput_economics.py`
