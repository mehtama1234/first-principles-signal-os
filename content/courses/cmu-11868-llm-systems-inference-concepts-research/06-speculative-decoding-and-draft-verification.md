# Deep Survey 06: Speculative Decoding and Draft Verification

> **Core Limit:** Feedback and Delay  
> **Course:** `cmu-11868-llm-systems-inference-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a slow, careful expert write a page much faster without lowering quality when every word depends on the word before it?

Instead of making the slow expert write one word at a time, a fast helper writes a short draft of several words ahead. The expert can check the whole draft in one quick pass, cutting the wait whenever the helper guesses well. This trick fails if the helper rarely makes a match, because the expert must throw away the guesses and pay for both steps.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Speculative decoding pairs a small, fast draft model (or a lightweight EAGLE feature-prediction head with tree attention) that proposes k candidate tokens sequentially with a large target large text AI that validates all k tokens in a single parallel forward pass.

**Why that mechanism works:** In low-batch autoregressive decoding, the target AI chips is memory-bandwidth bound when reading weights for one token at a time; causal attention lets one weight load score k drafted tokens simultaneously, turning k sequential target passes into one.

**Why this hits a hard limit (Feedback and Delay):** Autoregressive generation forces a strict step-by-step feedback loop where token t+1 cannot start until token t finishes; parallel verification amortizes that serial delay across multiple accepted tokens per target pass.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If the draft-target acceptance rate drops so low that expected accepted tokens per step no longer exceed (k * draft_time + verify_time) / baseline_token_time—or if the target AI chips is already compute-bound at large batch sizes—speculative decoding becomes slower than standard autoregressive decoding.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Speculative Decoding (Draft-and-Verify)** | letting a fast helper write a short draft that the large model checks in one parallel pass |
| **Draft Length (N or k)** | number of guessed words the helper writes ahead before each check |
| **Acceptance Rate (alpha)** | chance that a guessed word matches what the target model approves |
| **EAGLE (Feature-Level Drafting + Tree Attention)** | a tiny draft layer that guesses the target model's final-layer features and checks branching guesses in one pass |

- **Original Course Title:** Deep Survey 06: Speculative Decoding and Draft Verification
- **Pinned Primary Source:** `raw-material/auto-ingested/llmsys-09-decoding-cac2cd9402765ff5e6c24f7baffd321c.txt` (`sha256: pinned-in-course...`)
