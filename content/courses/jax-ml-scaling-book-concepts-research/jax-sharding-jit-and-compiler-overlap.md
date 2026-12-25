# JAX `jit`, Explicit splitting across chips, XLA Fusion & Compute-Communication Overlap

> **Core Limit:** Feedback and Delay  
> **Course:** `jax-ml-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does reading a single loss scalar back to Python every step drain the accelerator queue and waste huge fractions of a cluster's speed?

Fast frameworks let the host drop work tickets ahead of time so the accelerator kitchen never runs dry, while compiling bundles many small steps into one fast pass. Asking Python to print a loss number forces the host to stop and wait for a receipt from every chip before sending the next ticket. Moving logging out of the hot loop keeps queues full, unless steps already take many seconds.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** JAX traces pure Python into whole-graph XLA executables (`jax.jit`) with asynchronous host-device dispatch, reusable mapping rules fusion, explicit `shard_map` collectives, and Python-embedded kernel DSLs (Pallas / CuTe-DSL).

**Why that mechanism works:** Whole-graph compilation fuses memory-bound elementwise ops into single SRAM passes and lets the CPU enqueue future steps asynchronously without draining the hardware queue, while explicit `shard_map` prevents silent GSPMD resharding copies and enables async collective overlap.

**Why this hits a hard limit (Feedback and Delay):** It eliminates host-dispatch feedback stalls, un-fused fast chip memory round-trips, and exposed collective barriers across large accelerator pods.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Simulate a 100-step loop comparing eager un-fused ops plus per-step host-barrier sync against JIT-fused async dispatch (logging every 50 steps) with 80% collective overlap; if removing host barriers and fusing ops did not cut exposed stall time sharply, the dispatch-delay explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Asynchronous Host-Device Dispatch** | dropping future step tickets into the accelerator queue without waiting for receipts |
| **XLA Operator Fusion** | bundling consecutive small ops into one fast on-chip pass without fast chip memory round-trips |
| **GSPMD vs. Explicit `shard_map`** | automatic compiler splitting across chips propagation versus explicit per-chip collective control |
| **Kernel DSLs (Pallas / CuTe-DSL)** | Python-embedded low-level kernel languages for async SRAM pipelining |

- **Original Course Title:** JAX `jit`, Explicit Sharding (`shard_map`), XLA Fusion & Compute-Communication Overlap
- **Pinned Primary Source:** `research/deep-surveys/jax-sharding-jit-and-compiler-overlap.md` (`sha256: pinned-in-course...`)
