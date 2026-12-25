# Deep Survey 08: Deployment Guardrails & Open-Weight Tamper Resistance

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why do safety rules baked into a model's weights break so easily under clever inputs or weight edits?

Teaching a model polite refusal rules only trains a thin habit, not deep locks on what it knows. In hosted apps, you need active probes and an outside wrapper to catch sneaky inputs, while open weights can have refusal stripped in minutes of tuning. Harder weight locks resist tuning longer, but they carry a real tradeoff in everyday helpfulness and still face adaptive attacks.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Production hosted stacks pair continuous offensive scanning (NVIDIA Garak, 50+ probe modules) with runtime programmable enforcement (NeMo Guardrails), while open-weight safety research introduces meta-learned Tamper-Resistant Safeguards (TAR).

**Why that mechanism works:** Garak + NeMo Guardrails test and enforce policies across the full application boundary (RAG, tools, encodings) without retraining weights, while TAR adversarially trains weights against simulated fine-tuning attackers so harmful capabilities are not trivially recovered.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** Exposes the incentive_or_proxy_gap: static refusal benchmarks measure a narrow behavioral proxy, whereas real adversaries optimize against the full system boundary or directly against open weights.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If standard RLHF refusal training blocked 100% of indirect RAG injections, encoding bypasses, and weight fine-tuning attacks with zero drop in benign task accuracy, external runtime guardrails, continuous probing, and TAR training would be redundant.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **NVIDIA Garak Vulnerability Scanner** | automated offensive probes testing the whole app for prompt injection, jailbreaks, and leaks |
| **NeMo Guardrails** | an external programmable wrapper enforcing input, dialog, and tool policies at runtime |
| **Tamper-Resistant Safeguards (TAR)** | meta-learned weight locks trained against simulated fine-tuning attackers with a benign-accuracy tradeoff |

- **Original Course Title:** Deep Survey 08: Deployment Guardrails & Open-Weight Tamper Resistance
- **Pinned Primary Source:** `research/deep-surveys/deployment-guardrails-and-open-weight-safety.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab08_deployment_guardrails_and_open_weight_safety.py`
