# Why High Test Scores Hide Fragile Shortcuts Inside AI Models

> **Core Limit:** Missing or Mixed Information · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can Two Models Score the Exact Same on a Test While One Breaks in a New Setting?

A test score only tells you what an AI model guessed, not which clue it read to reach that guess. Two medical image models trained to spot lung disease on chest scans can earn the exact same test score inside the same hospitals. One model reads the actual lung tissue. The other reads a printed hospital tag from wards that treat sicker patients.

Inside those same hospitals, both models look identical. Move them to a new clinic with different tags, and the shortcut model fails. Language models do the same thing: a model can guess the right next word from a memorized surface habit instead of tracking who did what in the sentence.

## Why Output Checks and Passive Readouts Cannot Catch Hidden Shortcuts

Checking only final answers catches a shortcut only if you already guessed the shortcut in advance and built a test that breaks it. Looking inside the model with a small classifier that reads middle-layer numbers is still not enough. That readout only proves a clue is present somewhere in the numbers. It does not prove later layers actually read that clue to make the decision.

Even watching where a model's internal reader looks can fool you. In a 12-layer language model with 144 reader units and 124 million learned weights, one unit looks at the right name `83.1%` of the time and adds `+3.06` raw score points toward it. Yet until you deliberately edit that internal signal and watch the output move, causal proof is still zero.

Relying on final probabilities also hides what happens inside. Near `0%` or `100%`, probabilities flatten out. A raw score gap of `3` points already puts `95.3%` of the two-choice probability on the leading name, so big internal shifts can look tiny if you only watch probabilities.

## Why Deliberate Internal Swaps and Straight-Line Score Gaps Close the Blind Spot

This problem hits a hard **Missing or Mixed Information** limit. Final outputs and passive readouts mix genuine clues with background passengers that happen to travel alongside them. To separate what is merely present from what is actually used, researchers climb a five-step evidence ladder: final behavior, input sensitivity, passive readouts, internal concept directions, and finally deliberate internal edits.

At the top step, you build paired normal sentences that differ in exactly one word—such as swapping which name repeats in a sentence where one person gives a book to another. Across 160 such pairs in a 12-layer model, the model answers all 160 clean and all 160 swapped sentences right (`93.8%` top choice across a 50,257-word vocabulary). Instead of saturated probabilities, you measure the raw score gap between the two candidate names: `+3.90` on clean sentences and `-3.97` on swapped sentences, a clean `7.86`-point straight-line span. Because that raw gap adds up cleanly across internal parts, swapping one internal value directly proves whether the model truly reads that clue.

## Where This Evidence Stops Working — and How to Disprove a Claim

If a background shortcut stays locked to the true label in every future setting, test scores alone will never expose it—yet the model remains fragile the moment that background link breaks. Even a clean internal edit only proves how the model behaves on that specific sentence contrast and phrasing; passing on 160 single-template pairs does not automatically prove the same wiring runs on other templates or model families.

**Disproof test:** Swap the internal signal claimed to carry the genuine clue across minimal paired inputs, and separately swap a suspected background cue. If editing the claimed genuine clue leaves the raw score gap unchanged while editing the background cue flips the answer, the genuine-mechanism claim is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Shortcut Learning** | Relying on an easy background cue that matches during training but breaks in a new setting |
| **Hierarchy of Evidence** | Five-step ladder from watching test answers up to proof by deliberate internal change |
| **Linear Probe** | A small classifier checking whether a clue can be read out, without proving the model uses it |
| **Indirect Object Identification (IOI)** | A sentence test where changing one repeated name flips which person receives the object |
| **Logit Difference (LD)** | The raw gap between two answer scores before probability squashing hides large internal shifts |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/evidence-hierarchy-and-shortcuts.md`
- **Source SHA-256:** `01d42d3c96db6c84c0db9358143f1ba6e549d8b124ef6f5f5dc78ab8986da296`
- **Verification Lab:** `mechanistic-interpretability-unified-concepts-research/labs/lab01_evidence_hierarchy_and_shortcuts.py`
