# Proving Which Internal Step Actually Drives an AI Answer

> **Core Limit:** Feedback and Delay · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Watching Internal Signals Never Prove Which Step Actually Made the Decision?

An AI model produces an answer by passing lists of numbers through many stacked layers across every word in a sentence. Many internal parts light up at the same time as the right answer appears. Some of those parts truly carry the deciding signal. Others only move alongside it without affecting the final word at all.

To prove which internal step actually drives the answer, you must test it with a controlled swap. Take two normal sentences that differ in only one key word and therefore flip the right answer. Run the second sentence, copy one internal number list from the first run into a single spot, and measure how much of the answer gap shifts back.

## Why Zeroing Out Parts or Testing Only One Spot Breaks Down

The usual shortcut is to wipe an internal part to zero and see if the model breaks. That test is misleading. Setting internal numbers to zero pushes downstream layers into strange combinations they never see during normal reading. The output can turn into nonsense even when that part was not carrying the target decision at all.

A second shortcut is to check only the final word position or to assume separate parts add up cleanly. In a 12-layer language model solving a name-tracking sentence across 15 word positions, a part that works on an early word scores `0.00` when tested at the final word. Meanwhile, fast single-pass straight-line estimates break down around sharp switching steps inside word-matching layers.

## Why Paired Swaps Across Layers and Word Positions Expose the True Path

Replacing zeroing with a swap from a valid paired sentence keeps every internal number inside the model's normal working range. Every difference between the two runs traces directly back to the one word that changed. Measuring the recovered share of the full `7.86`-point raw score gap puts every site on the same clear scale from `0` (no effect) to `1` (full recovery).

This directly tackles the root limit of **Feedback and Delay**. A deciding signal does not jump straight to the final word. Across 180 layer-and-position checks in a 12-layer model, the deciding name signal stays parked at the repeated subject word through layer 7 (recovering roughly `0.9` to `1.0` there and `0` at the end). Between layers 7 and 9, specific reader units move it to the final word: at layer 8 the signal splits (`0.67` at the repeated name, `0.30` at the end), and by layer 9 almost all of it sits at the end (`0.93` at the end, `0.04` at the repeated name). Swapping one key unit (unit `9.9`) at the final word moves the raw score gap from `-3.97` to `-2.22`, recovering `1.75 / 7.86 = 0.22` of the full gap.

To verify that an internal group of numbers actually implements a clean rule—such as a carry digit in two-digit addition or a positional pointer in a sentence—researchers also check that each swap pair changes the target variable, flips the rule's predicted answer, and separates that rule from rival explanations.

## Where Paired Swaps Stop Working — and How to Disprove a Path Claim

A single-site swap reads `0` whenever you test the wrong word position or when backup units downstream absorb or cancel the change. Effects also fail to add linearly: swapping three name-moving units together recovers `0.36`, which is larger than the `0.31` sum of their separate swaps. On mirror-symmetric sentence pairs, copying clean values into the twin run matches the reverse direction within `0.003`, so running both directions does not give two independent proofs.

**Disproof test:** Build sentence pairs that change the claimed internal variable, flip the candidate rule's output, and rule out rival variables. Swap the proposed internal direction between those runs. If the model's actual output shift fails to match the candidate rule's predicted shift, the claimed internal mechanism is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Activation Patching (Interchange Intervention)** | Swapping one internal number list from a valid paired run into another to measure causal shift |
| **Recovered Fraction ($R$)** | The share of the full clean-to-counterfactual raw score gap restored by a single swap |
| **Attribution Patching** | A fast first-order linear estimate of all swaps at once that must be verified by exact swaps near sharp switches |
| **Causal Abstraction** | Checking whether swapping an internal neural direction matches swapping a variable in a clear step-by-step rule |
| **Distributed Alignment Search (DAS)** | Finding a rotated internal direction whose swaps match the target rule while keeping model weights frozen |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/activation-patching-and-causal-abstraction.md`
- **Source SHA-256:** `c687ab11b811d505d505a05ef8828a5d5de9d7fe2db5ca10b00bbf0d7289c1e5`
- **Verification Lab:** `mechanistic-interpretability-unified-concepts-research/labs/lab03_activation_patching_and_causal_abstraction.py`
