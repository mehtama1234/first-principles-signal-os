# Deep Survey: Dynamic Megakernel Compilation, Symbolic ML DSLs & Fleet Compiler Autotuning

> **Core Limit:** Waiting and Moving Data  
> **Course:** `mlsys-2026-systems-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can splitting a model into dozens of tiny separate AI chips steps waste time in pauses, and when does merging them into one steady worker win?

Stopping a whole team between every tiny chore creates a pause at every handoff. Even if each chore is quick, waiting for a fresh ticket from the manager and clearing the workbench wastes time. Merging chores into one steady worker lets each piece move forward the moment it is ready, while testing real timings beats a rough guess. This flips when each chore is already huge enough to keep every worker busy for a long stretch.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Event number grids compiles multi-reusable mapping rules graphs into a single persistent dynamic megakernel with tile-level producer-consumer events, Wave automates matrix-core addressing via a symbolic Python DSL, and CATWILD replaces static TPU compiler cost guesses with fleet autotuning.

**Why that mechanism works:** Tile-level events remove host dispatch gaps and grid-wide barriers between reusable mapping rules, while empirical autotuning measures real hardware timing instead of relying on inaccurate analytical models.

**Why this hits a hard limit (Waiting and Moving Data):** Removes idle wait time from kernel launch overhead, global barrier drains, and off-chip memory round-trips during low-latency word-by-word writing while reclaiming stranded fleet cycles across diverse TPU shapes.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If host launch latency and global barrier drain time were zero and intermediate activations stayed resident in squared-distance across launches, compiling an Event number grids megakernel would show no latency gain over discrete kernels.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Event Tensor Dynamic Megakernel** | one persistent AI chips worker using local tile handoff signals instead of global launch pauses |
| **Symbolic ML DSL (Wave)** | high-level tile math where the compiler writes hardware memory addresses automatically |
| **Fleet Compiler Autotuning (CATWILD)** | measuring real chip timings in production instead of trusting a static compiler guess |

- **Original Course Title:** Deep Survey: Dynamic Megakernel Compilation, Symbolic ML DSLs & Fleet Compiler Autotuning
- **Pinned Primary Source:** `research/deep-surveys/megakernel-dsl-and-compiler-autotuning.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_megakernel_dsl_and_compiler_autotuning.py`
