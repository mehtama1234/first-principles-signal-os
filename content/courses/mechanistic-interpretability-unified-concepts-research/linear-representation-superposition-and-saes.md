# How a Narrow Layer Packs Thousands of Rare Ideas Into Shared Numbers

> **Core Limit:** Hard Physical Boundary Law · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can a Small Bundle of Numbers Store Far More Ideas Than There Are Slots?

A 12-layer language model has only `768` number slots at each word position, yet it tracks hundreds of thousands of facts, topics, and grammar rules. Giving every idea its own private slot is impossible.

Instead, the model assigns each idea a slanted pattern across all `768` slots. In high-dimensional space, you can fit far more *nearly* non-overlapping directions than strictly perpendicular ones. Because almost all ideas stay quiet on any single word, the faint bleed-through between slanted directions stays small enough for a simple zero-cutoff filter to block it.

## Why Reading Individual Neurons One by One Breaks Down

The natural first instinct is to inspect one neuron at a time and write down what it detects. That fails because packed directions do not line up with single neurons. One neuron participates in many unrelated ideas at once: in a small language model, a single neuron fired on academic citations, English dialogue, web requests, and Korean text; in an image model, one neuron fired on both cat faces and the fronts of cars.

Overlap creates direct cross-talk whenever two slanted directions fire together. If two unit directions sit `60` degrees apart, their overlap is `0.5`; when both fire at strength `1.0`, reading either direction gives `1.5` instead of `1.0`. Even when three directions sit `120` degrees apart in a two-slot plane (overlap `-0.5`), a zero-cutoff filter cleans up the `-0.5` bleed-through only while a single idea fires alone. As soon as two overlapping ideas fire at the same time, their bleed-through adds up and corrupts the readout.

## Why Expanding Into a Wide Mostly-Quiet Dictionary Unpacks Overlapping Ideas

This packing problem is forced by a **Hard Physical Boundary Law**: a layer's fixed channel width (`768` slots) is vastly smaller than the number of concepts the model must represent.

To unpack those overlapping directions, researchers train a separate, much wider two-step translator on one layer's internal numbers. It maps the narrow `768`-slot state into thousands or millions of candidate directions, uses a cutoff penalty so only a handful of directions stay non-zero for each word, keeps every output direction at unit length so the translator cannot cheat the penalty, and rebuilds the original numbers from that small active set.

In a one-layer model, this unpacked a `512`-neuron layer into over `4,000` cleaner directions—such as DNA sequences, legal text, Hebrew script, and web requests. At production scale on a middle layer of a large frontier model, dictionaries of `1 million`, `4 million`, and `34 million` directions isolated specific multilingual and visual concepts—such as a single Golden Gate Bridge direction that fired on English text, foreign-language articles, and bridge photos—alongside code bugs and deception cues.

## Where Wide-Dictionary Unpacking Stops Working — and How to Disprove It

Packed slanted directions break down whenever overlapping concepts occur together often instead of staying rare. Straight-line dictionaries also miss concepts stored on curved loops, such as days of the week arranged on a circle. Even where straight-line packing holds, wide dictionaries leave behind uncaptured leftover signal that still affects behavior, split one idea into finer sub-pieces as dictionary width grows, and suffer from specific directions swallowing broader ones.

Recent evidence in routed split-expert models (`Qwen3.6-35B-A3B`) also reopened the unit-of-analysis question: zeroing the weakest `92%` of routed neuron outputs per input raised language error by only `2.9%`, and a single pattern accounted for at least `90%` of knockout damage in `69%` of studied neuron poles (with `2.8` patterns on average, `95%` judge accuracy, and `73%` simulated damage recovery).

**Disproof test:** Replace a model's live layer numbers with the wide dictionary's reconstruction and run causal edits on the claimed concept direction. If the leftover error still carries the deciding behavior, or if a circular concept cannot be edited cleanly by any small straight-line sum, then straight-line dictionary unpacking is insufficient for that concept.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Linear Representation Hypothesis** | Storing concepts as fixed slanted directions summed across shared number slots |
| **Polysemanticity** | One neuron firing on several unrelated concepts because packed directions overlap |
| **Superposition** | Packing more rare concepts than available slots using nearly perpendicular directions and a zero cutoff |
| **Sparse Autoencoder (SAE)** | A wide translator trained with an $L_1$ sparsity penalty and unit-norm decoder columns to unpack overlapping directions |
| **Feature Splitting & Feature Absorption** | One concept breaking into sub-features as width grows, or a narrow feature swallowing a broader one |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/linear-representation-superposition-and-saes.md`
- **Source SHA-256:** `873b13425a680b89e91a82c107ed19725ecc782edfcfde978e5302974d60c10e`
