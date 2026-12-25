# Deep Survey 10: Multiagent UMF, Partial ability to tell what is happening inside from outside readings & Specification Error

> **Core Limit:** Missing or Mixed Information  
> **Course:** `princeton-warren-powell-sda-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## A regional warehouse asks headquarters for extra supplies because running out hurts the field team more than headquarters. How should a planner model what each side actually knows and why classic belief-tree methods break?

Every side in a system holds a different view of the world and builds its own belief from partial clues. When a field team faces higher penalties for running short, it pads its request with upward bias. A central planner who ignores that bias or assumes a perfect model of the world suffers from a structural mismatch. However, if both sides share honest costs and direct measurements, the bias disappears.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Powell's multiagent UMF separates the environment (agent q=0) from each controlling agent q with its own state S_t^q = (R_t^q, I_t^q, B_t^q) and explicit information/bias flows (z_t^{qq'i}, beta^{qq'i}, delta^{qq'i}), replacing intractable POMDP belief-space step-ahead value equations.

**Why that mechanism works:** Instead of forcing exact evidence-updating updates over a high-dimensional hidden state under an assumed-exact model, UMF explicitly tracks what each agent observes, its belief state, structural specification error, and strategic reporting bias so policies can filter or hedge against distorted signals.

**Why this hits a hard limit (Missing or Mixed Information):** Prevents information bottlenecks, reporting delays, and strategic signal distortion from cascading into upstream over-ordering or misallocation.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a central planner using raw, unadjusted field requests achieves identical total cost to a planner that estimates and corrects for field-agent request bias in the Two-Agent Newsvendor game, modeling inter-agent bias is unnecessary.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Multiagent UMF (S_t^q)** | Tracking what each separate side owns, sees, and believes instead of one giant shared state |
| **POMDP Intractability** | Why updating exact probabilities over every hidden world state fails to scale in real problems |
| **Specification Error** | A structural mismatch between the planner's simplified equations and the environment's true physics |

- **Original Course Title:** Deep Survey 10: Multiagent UMF, Partial Observability & Specification Error
- **Pinned Primary Source:** `research/deep-surveys/10-multiagent-umf-and-partial-observability.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab10_multiagent_umf_and_partial_observability.py`
