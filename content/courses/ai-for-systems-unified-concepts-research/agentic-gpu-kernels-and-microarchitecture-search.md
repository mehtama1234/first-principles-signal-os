# Agentic AI chips Kernels and Microarchitecture Search

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `ai-for-systems-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does tuning only the software, or only the chip, stop gaining speed? How do exact measurements let search programs get past that limit safely?

Every chip has a hard limit. Its small fast memory, its data paths, and its power supply set that limit. Tuning only the software or only the hardware gets stuck at this boundary. A live counter shows which limit is holding things back. A strict test rejects broken code before the next step. The answer changes if the test leaves out real chip limits. Then winning designs fail on real chips.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Two research systems changed how this tuning is done. A AI chips kernel is a small program that runs on a graphics processing unit (AI chips), a chip that does many calculations at once. Kernel Foundry (arXiv:2605.30359) first finds why a kernel is slow, and only then edits it. The paper reports 99% (Measured) correctness for the kernels it produced. ArchAgent (arXiv:2602.22425) searches over CPU microarchitecture, the internal design of a processor. It checks each design in ChampSim, a program that imitates a processor step by step. Together they let people tune the software and the chip design at the same time. This is called co-design.

**Why that mechanism works:** Hardware counters show where the program waits before any edit is proposed. A counter is a built-in tally that the chip keeps. It can show waits on memory bandwidth, the rate at which data moves from memory. It can show bank conflicts, when two requests hit the same memory section at once. It can show register spills, when working values do not fit in the fastest storage. Automatic equivalence tests check that new code gives the same answers as the old code. Cycle-level simulators replay the chip one clock tick at a time. Both reject invalid builds. This lets software plans and hardware budgets change together across the boundary.

**Why this hits a hard limit (Hard Physical Boundary Law):** Tuning one layer alone cannot pass the fixed limits set by the layer next to it. These limits are on-chip memory size, register count, and data rate. Changing both layers together moves the limit itself. Chip area, power, and correctness still stay inside hard bounds.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare two setups under the same total chip area and power budget. One tunes only the kernel software on a fixed chip. The other tunes the software and the static random-access memory (SRAM) budget together. SRAM is the fast memory on the chip. If software-only tuning reaches the same throughput, meaning work done per second, this explanation is wrong. It is also wrong if blind, unguided kernel edits match the 99% correctness of diagnosis-first editing.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **ArchAgent (AlphaEvolve + ChampSim)** | an evolving search over C++ processor design rules, each checked by step-by-step trace tests (arXiv:2602.22425) |
| **Kernel Foundry** | counter-guided rewriting of AI chips kernels with automatic answer checks, reaching 99% (Measured) correctness (arXiv:2605.30359) |
| **Roofline & On-Chip SRAM Constraint** | the hard limit set by peak math speed, memory data rate, and the on-chip memory budget |
| **Feedback Loop Crisis** | fast creation of candidate designs that then waits on slow simulators, compilers, and final chip checks (arXiv:2602.15241) |

- **Original Course Title:** Agentic GPU Kernels and Microarchitecture Search
- **Pinned Primary Source:** `research/deep-surveys/agentic-gpu-kernels-and-microarchitecture-search.md` (`sha256: pinned-in-course...`)
