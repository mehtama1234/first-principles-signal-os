# Deep Survey 02: Extending Text Length Beyond Training Limits

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `umar-jamil-distributed-training-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a model read a book four times longer than it trained on without losing track of nearby words or getting lost on distant ones?

Position tracking works like a set of clock hands that spin at different speeds for each word step. Fast hands track nearby words, while slow hands track where you are in the whole book. If you pass the page edge the model trained on, slow hands enter angles they never saw. You must stretch only the slow hands to stay inside the trained edge while leaving fast hands alone. That changes if you stretch every hand equally, which blurs nearby word order.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Added NTK-by-parts frequency-band partitioning (find_correction_range + linear_ramp_factor) and softmax temperature scaling (mscale) in precompute_freqs_cis and Attention.__init__.

**Why that mechanism works:** Dividing slow frequencies by rope_factor keeps their total phase rotation inside the pretrained range, while leaving fast frequencies unscaled preserves fine-grained local token spacing.

**Why this hits a hard limit (Hard Physical Boundary Law):** A model pretrained up to original_seq_len has never seen phase angles beyond that boundary on low-frequency dimensions, causing attention scores to collapse past the limit.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare needle-in-a-haystack retrieval and local copy accuracy at 4x original_seq_len between uniform linear scaling and YaRN; if uniform scaling matches YaRN on local syntax without extra training, selective band stretching is unnecessary.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Rotary Position Embedding (RoPE)** | complex-plane 2D clock rotations whose angle difference encodes relative token distance |
| **YaRN (NTK-by-parts)** | splitting fast and slow clock hands with a smooth ramp so only slow hands stretch |
| **mscale** | attention softmax temperature multiplier that restores score sharpness at longer lengths |

- **Original Course Title:** Deep Survey 02: Extending Text Length Beyond Training Limits (RoPE and YaRN)
- **Pinned Primary Source:** `raw-material/torchfeather/torchfeather/model/rope.py` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab02_rope_and_yarn_long_context_scaling.py`
