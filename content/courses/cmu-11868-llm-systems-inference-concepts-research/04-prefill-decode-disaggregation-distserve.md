# Deep Survey 04: prompt-reading-word-by-word writing splitting into separate pools & on-time completed work Optimization

> **Core Limit:** Feedback and Delay  
> **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can an AI server hit high total output per second while users still suffer long freezes before the first word or choppy pauses between words?

Reading a long prompt is heavy math work, while writing one word at a time is quick memory work with a tight deadline. Putting both jobs on the same chip makes every incoming reader pause all active writers, ruining user deadlines even when total output looks high. Splitting readers and writers into separate lanes removes those pauses, unless prompts are tiny or sending notes between lanes is too slow.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** DistServe (and datacenter orchestrators like NVIDIA Dynamo) disaggregates prompt-reading and word-by-word writing onto separate AI chips instances with independent parallelism plans (xPyD), transferring the initial saved prompt memory layer-by-layer over NVLink or InfiniBand.

**Why that mechanism works:** Separating compute-bound prompt-reading from memory-bandwidth-bound word-by-word writing eliminates bidirectional batch interference (new prefills no longer stall active word-by-word writing steps and ongoing decodes no longer delay prefills) and lets each pool choose its own parallelism strategy to meet time to first word and time per word independently.

**Why this hits a hard limit (Feedback and Delay):** Interactive serving is governed by dual phase-specific latency deadlines (on-time completed work = requests/s meeting both time to first word and time per word speed targets); eliminating cross-phase delay spikes and coupled over-provisioning delivers 2.0-4.48x per-AI chips on-time completed work over shared on the same chips vLLM without buying extra AI chips solely to absorb interference.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Serve a workload of very short prompts (where prompt-reading takes less time than one word-by-word writing step) or connect prompt-reading and word-by-word writing AI chips over a slow link where saved-memory handoff exceeds the time to first word/time per word budget; if splitting into separate pools still beats colocation in per-AI chips on-time completed work there, the interference-delay explanation is wrong.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **TTFT, TPOT & Goodput** | first-word deadline, between-word deadline, and the rate of requests meeting both deadlines |
| **Prefill-Decode Interference** | a heavy prompt reader freezing active word writers when both share one chip |
| **Prefill-Decode Disaggregation (DistServe xPyD)** | splitting prompt reading and word writing into separate AI chips lanes with tailored parallelism |
| **Bandwidth-Aware Placement & NIXL KV Transfer** | placing matching model layers on fast links so notes move between lanes faster than one writing step |

- **Original Course Title:** Deep Survey 04: Prefill-Decode Disaggregation & Goodput Optimization (DistServe)
- **Pinned Primary Source:** `research/deep-surveys/04-prefill-decode-disaggregation-distserve.md` (`sha256: pinned-in-course...`)
