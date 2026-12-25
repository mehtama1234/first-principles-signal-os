# Deep Survey: Zero-Overhead eBPF/Stack Profiling, ML Productivity on-time completed work, Determinism & Resilient Serving

> **Core Limit:** Missing or Mixed Information  
> **Course:** `mlsys-2026-systems-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can fleet dashboards report high chip activity while real useful output lags, and how do low-overhead tracing, exact math checks, and fault-tolerant serving close the blind spot?

A busy chip is not the same as useful progress. Chips stay busy spinning on wait loops, redoing lost work after one bad card crashes, or stalling on slow data feeds. Without a lightweight trace that sees both host and chip, teams chase fake busyness while silent rounding drift breaks repeatability. This changes when you measure useful output end to end, keep spare fault paths ready, and verify exact math order.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** ML Fleet Efficiency replaces hardware utilization with ML Productivity on-time completed work; ProfInfer (eBPF) and XProf give low-overhead full-stack host+device visibility; RaidServe keeps number grids-parallel serving alive across AI chips failures; Hawkeye reproduces AI chips number grids Core arithmetic bit-for-bit on CPUs.

**Why that mechanism works:** Direct eBPF and OpenXLA tracing exposes hidden host/compiler/straggler stalls without perturbing serving latency, RaidServe avoids full replica halts and KV recomputation on single-AI chips loss, and Hawkeye pins exact rounding and accumulation order.

**Why this hits a hard limit (Missing or Mixed Information):** Closes the ability to tell what is happening inside from outside readings blind spot between deceptive hardware busyness and true useful fleet progress, while turning silent AI chips non-determinism and TP fragility into measurable, controllable engineering properties.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If raw AI chips duty cycle correlated 1-to-1 with useful tokens per dollar across stragglers, faults, and recompilations, and greedy decoding never drifted across batch sizes, ML Productivity on-time completed work, ProfInfer, and Hawkeye would reveal no hidden losses.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **ML Productivity Goodput (ML Fleet Efficiency)** | true useful ML progress after subtracting stragglers, stalls, and fault losses |
| **eBPF Inference Profiling (ProfInfer)** | lightweight OS-level tracing across host and AI chips boundaries without slowing traffic |
| **Full-Stack OpenXLA Profiling (XProf)** | unified host and accelerator timeline with automated bottleneck diagnosis |
| **Bit-Exact GPU-to-CPU Arithmetic Reproduction (Hawkeye)** | measuring exact chip rounding and sum order to replay AI chips math identically on CPUs |
| **Fault-Tolerant TP Serving (RaidServe)** | keeping multi-AI chips serving alive across a card failure without redoing all KV notes |

- **Original Course Title:** Deep Survey: Zero-Overhead eBPF/Stack Profiling, ML Productivity Goodput, Determinism & Resilient Serving
- **Pinned Primary Source:** `research/deep-surveys/fleet-profiling-goodput-and-resilient-serving.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab08_fleet_profiling_goodput_and_resilient_serving.py`
