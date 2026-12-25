# Deep Survey 04: Speculative Drafting with SLMs & EAGLE-3

> **Core Limit:** Feedback and Delay  
> **Course:** `small-language-models-production-serving-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a tiny helper guess several words ahead so a giant model writes up to six times faster without changing a single final answer?

Normally a big model must wait to read all its weights just to pick one next word. A fast helper writes several words as a guess using deep clues from the big model, and the big model runs one parallel check to keep every exact match. Speed gains vanish whenever the helper stops matching the big model's choices.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** EAGLE-3 drops the feature-prediction loss constraint used in EAGLE/EAGLE-2, fuses low-, mid-, and high-layer target hidden states into the drafter, and runs multi-step rollout during training ('training-time test') so the draft head predicts tokens directly.

**Why that mechanism works:** Removing the feature-matching constraint stops choking draft expressiveness as training data grows, multi-layer clues give the drafter context beyond the immediate next token, and feeding the drafter's own step-1 outputs back during training eliminates train-to-test rollout drift.

**Why this hits a hard limit (Feedback and Delay):** Serial autoregressive decoding pays a full target-model weight-read delay per token; raising multi-step draft acceptance length amortizes one target-model verification pass across multiple accepted tokens, cutting feedback_or_delay up to 6.5x at batch 1 and raising throughput 1.38x at batch 64.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Scale training data 8x for EAGLE-2 (with feature loss), EAGLE without feature loss (no training-time test), and EAGLE-3; if EAGLE-3 fails to increase step-2 acceptance rate (1-alpha) or fails to beat EAGLE-2's accept length as data scales, the explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Lossless Speculative Sampling** | letting a small helper guess ahead and running one parallel check that guarantees an exact match to the target distribution |
| **Training-Time Test** | feeding the drafter's own multi-step guesses back into itself during training so step-2 inputs match live live answering |
| **Multi-Layer Feature Fusion** | combining low, middle, and high internal clues from the target model instead of only its final layer |
| **Dynamic Draft Tree & Tree Attention** | pruning low-confidence guess branches and checking surviving branches together in one target pass |

- **Original Course Title:** Deep Survey 04: Speculative Drafting with SLMs & EAGLE-3
- **Pinned Primary Source:** `raw-material/auto-ingested/eagle3-speculative-decoding-2503-01840.txt` (`sha256: pinned-in-course...`)
