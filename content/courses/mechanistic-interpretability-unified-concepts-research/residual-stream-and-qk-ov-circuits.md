# How Layered Models Add Signals Together — and Why Direct Accounting Misses Indirect Steps

> **Core Limit:** Missing or Mixed Information · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can You Measure Which Late Units Wrote an Answer When Every Layer Adds to the Same Running Sum?

In a 12-layer language model, each word position carries a running list of `768` numbers. Neither the reader blocks nor the position-local memory blocks overwrite that list. Each block reads the current list, computes an update, and adds its update straight onto the running sum.

Because the final list is literally the starting word-and-position numbers plus every block's added update, you can project each block's output onto the final word-picking table to see who pushed the score toward the right answer. Inside each of the `144` reader units (`12` per layer, each `64` numbers wide), the job splits cleanly in two: one set of weights scores earlier words to decide *where to look*, and a second set decides *what to copy* into the running sum.

## Why Naive Layer Comparisons and Direct Credit Scores Break Down

Two common mistakes turn this clean sum into misleading conclusions:

1. **Comparing raw layer heights across depth:** Before picking a word from the `50,257`-word vocabulary, the model rescales the running list by dividing out its overall spread. Applying that final readout early after each layer across `160` name-tracking prompts stays flat near `0` through layer `7`, rises to `1.5` after layer `7`, spikes to `16.8` after layer `9`, and drops to `3.90` at layer `11`. That `16.8` peak does not mean layer `9` is four times more confident than the final output—different layers have different overall list sizes, so rescaling makes raw heights incomparable across depth.
2. **Assuming direct credit captures every important unit:** Although the final list is a sum of block writes, each block's write depends nonlinearly on everything written earlier. Measuring only each unit's direct push onto the final score assigns zero credit to early units whose entire job is steering *where* a later unit looks.

## Why Splitting Where-to-Look From What-to-Copy and Freezing the Final Scale Clarify the Sum

This decomposition tackles a **Missing or Mixed Information** limit: without separating each block's added write and splitting where-to-look from what-to-copy, `768` shared numbers across `144` units form an unreadable tangle.

Holding the prompt's final rescaling factor fixed turns the final raw score gap into an exact sum of per-unit direct writes. Across `160` clean name-tracking prompts, a handful of late units dominate: unit `9.9` writes `+3.06`, unit `9.6` writes `+1.18`, and unit `10.0` writes `+0.69` toward the right name, while negative units `10.7` (`-2.15`) and `11.10` (`-0.87`) push against it.

Looking at unit `9.9`'s where-to-look scores explains how it copies the unrepeated name: exponential weighting turns even a modest score gap of `4.0` versus `2.0` into `88.1%` weight on the leader and `11.9%` on the runner-up. In the real model across all `160` prompts, unit `9.9` places `83.1%` of its looking weight on the unrepeated name (median `85%`, minimum `50%`), versus `5.2%` on the first mention of the repeated name and `2.1%` on its second mention.

## Where Direct Accounting Stops Working — and How to Disprove It

Early-layer word readouts safely show *where* an answer begins to appear, not its calibrated strength. Direct per-unit accounting and looking weights are strictly observational: they cannot credit upstream units that act indirectly by changing later queries or keys, and they cannot prove a high-writing unit is causally relied on without running an internal swap.

**Disproof test:** Freeze the final rescaling factor and sum the starting number list plus every block's direct write; if that sum fails to match the exact final raw score gap, the decomposition has an error. Conversely, swap an early unit that scores near `0` on direct credit; if the final answer collapses, direct accounting alone is proven incomplete.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Residual Stream** | The shared `768`-number running sum at each word position that every layer reads from and adds to |
| **QK Circuit ($W_{QK}$)** | The where-to-look weights of an attention head that score earlier word positions |
| **OV Circuit ($W_{OV}$)** | The what-to-copy weights of an attention head that move weighted content into the running sum |
| **Logit Lens** | Applying the final word readout early after each layer to spot where the answer first appears |
| **Direct Logit Attribution (DLA)** | Splitting the final raw score gap into each head's direct write with final rescaling held fixed |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/residual-stream-and-qk-ov-circuits.md`
- **Source SHA-256:** `6cfcea12c32389534d58df645d1da7cfb5217c89679ce4413014339789590e5b`
- **Verification Lab:** `mechanistic-interpretability-unified-concepts-research/labs/lab02_residual_stream_and_qk_ov_circuits.py`
