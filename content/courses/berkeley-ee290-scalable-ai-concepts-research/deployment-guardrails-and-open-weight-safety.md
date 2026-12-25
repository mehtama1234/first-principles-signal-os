# Why Minutes of Retraining Can Erase Months of Safety Training

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `berkeley-ee290-scalable-ai-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why do safety rules baked into a model's weights break so easily under clever inputs or weight edits?

Teaching a text model to refuse harmful requests only builds a thin surface habit, not a deep lock on what the model knows. A model can score high on a static safety test and still fail within minutes once deployed in a real application or released as downloadable weights.

Safety depends sharply on what an attacker can touch. Hosted apps face hidden instructions tucked inside retrieved documents and overly broad tool access. Open-weight releases hand attackers full edit access to the weights themselves, where a few dozen retraining steps on uncensored text strip refusal habits cleanly away.

## Why Static Refusal Tests Fail Against Real Attackers

Both hosted and open-weight failures stem from measuring the wrong thing. Defenders score a base model on a fixed list of known harmful prompts. Real attackers never stay inside that list—they optimize directly against whatever boundary they can reach:

- **Hosted applications:** Even when attackers only send inputs, the live app includes system instructions, document search pipelines, and external tools. Attackers hide commands inside retrieved documents, disguise requests with unusual encodings, or push connected tools past their intended scope. A base-model refusal score ignores all of those paths.
- **Open-weight releases:** Once weights are public, anyone can run direct weight updates on private machines. Standard refusal training suppresses bad replies on the surface without removing the underlying capability, so brief adversarial retraining reverses it reliably.

## Why Layered Probing, Runtime Wrappers, and Tamper-Resistant Locks Address the Root Limit

The core limit is **Wrong Score vs. Real Goal** (`incentive_or_proxy_gap`): a static safety score on known prompts is a weak stand-in for surviving an active adversary. Durable defense matches each threat model with its own structural boundary:

- **Continuous full-app scanning:** Automated vulnerability scanners—packing **50+ probe modules**—attack the entire live endpoint, including document search and tool calls, turning safety into an ongoing scan-and-patch loop instead of a one-time pre-release score.
- **External programmable wrappers:** Independent runtime rails sit outside the model weights to enforce input rules, topic bounds, and tool permissions. When a new exploit appears, teams patch the wrapper immediately without retraining the base model.
- **Tamper-resistant weight locks:** For open-weight releases, two-stage adversarial training simulates retraining attackers during training so weights resist having safeguards stripped. In reported tests across dangerous biology, chemistry, and cyber domains, these weight locks survived **26 retraining attackers** over hundreds of steps, keeping harmful recall near random chance.

That weight-level hardening carries a real cost: an average **10.6% drop** in normal helpful task accuracy.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** Weight-level locks are not permanent armor. Later 2026 evaluations show that adaptive attacks and non-retraining bypasses can still break hardened open weights, proving open-weight defense remains an ongoing arms race. Weight locks therefore cannot replace runtime isolation and external wrappers in hosted applications.

**How to disprove this explanation:** Show that standard refusal training alone blocks 100% of disguised encodings, hidden document injections, and direct weight-retraining attacks with zero drop in normal task accuracy. If that holds, then external runtime wrappers, continuous vulnerability probing, and tamper-resistant training are unnecessary.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| NVIDIA Garak Vulnerability Scanner | Automated offensive scanner (v0.17.1, 50+ probe modules) testing live endpoints including RAG and guardrails |
| NeMo Guardrails | External programmable runtime wrapper enforcing input/output policies, topic bounds, and tool authorization |
| Tamper-Resistant Safeguards (TAR) | Two-stage meta-learning adversarial training that hardens open weights against fine-tuning removal (ICLR 2025 / `arXiv:2408.00761`) |
| Indirect RAG Prompt Injection | Malicious instructions hidden inside retrieved external documents that hijack a hosted application's model or tools |
| RLHF / DPO Refusal Training | Standard post-training alignment that builds surface refusal habits easily stripped by adversarial fine-tuning |

- **Primary Source:** `research/deep-surveys/deployment-guardrails-and-open-weight-safety.md`
- **Source SHA-256:** `d40f3ec57d047e14a11e1ae7f2206fb14ee5c1e3a4066cb89340358c9defe5ff`
- **Citations:** UC Berkeley EE 290/194 Fall 2026 (`raw-material/auto-ingested/syllabus-f2026.txt`, L24–L25), Tamirisa et al. (ICLR 2025 / `arXiv:2408.00761`), `TamperBench` (Feb 2026), `arXiv:2605.26526` (Oct 2026), NVIDIA Garak & NeMo Guardrails (`raw-material/frontier-sources/08-guardrails-garak-open-weight-safety.md`).
