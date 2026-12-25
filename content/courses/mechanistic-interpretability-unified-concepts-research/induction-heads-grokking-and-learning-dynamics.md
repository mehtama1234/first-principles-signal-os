# Why Flat Test Scores Hide a Quietly Forming Rule Inside Training

> **Core Limit:** Feedback and Delay · **Course:** `mechanistic-interpretability-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Can an AI Model Seem Stuck at Guessing and Then Suddenly Master a Rule All at Once?

During training, an AI model can memorize every practice answer and reach zero practice error while still failing on new test questions. Its test score can sit completely flat for thousands of training steps, and then leap to near `100%` almost overnight. A similar sharp jump happens early in language-model training when a model suddenly starts copying patterns from earlier in the same text.

That jump is not a sudden bolt of insight. Underneath the flat test score, a compact general rule is already forming smoothly step by step. It stays invisible at the output only because loud, heavy memorized weights drown it out until slow weight shrinking clears them away.

## Why Watching Only External Test Scores Breaks Down

External training curves track only two summary numbers: practice error and held-out test score. On modular addition—adding two numbers and keeping the remainder after dividing by a fixed number such as `113`—memorizing individual pairs reaches zero practice error much faster than building a clean addition rule. Those memorizing weights are large, so they control the final scores and keep held-out accuracy near random guessing.

Because external test scores stay flat during this long plateau, watching only those curves makes it look as if the model has stopped learning. An engineer who stops training early cuts off a general rule that was already halfway built inside the weights.

## Why Tracking Internal Progress Measures Exposes the Hidden Rule

This training plateau hits a hard **Feedback and Delay** limit: external test accuracy lags far behind internal structure because oversized memorizing weights mask the smaller, cleaner rule until steady weight decay and loss-landscape geometry tip the balance.

Tracking internal progress measures across checkpoints reveals three overlapping continuous phases instead of one mysterious jump:
1. **Memorization:** Large lookup weights fit every practice pair to zero practice error while test error stays high.
2. **Quiet Rule Building:** Inside the weights, the model maps each number onto repeating circle angles and multiplies those wave values to add angles together. Measuring error using only those key wave patterns shows steady, smooth improvement long before external test accuracy moves.
3. **Cleanup:** Weight decay steadily shrinks large weights. Because the compact wave rule reaches zero practice error using much smaller total weight size than memorization, weight decay trims the memorized weights until the wave rule takes over the output and test accuracy snaps to near `100%`.

The same structural buildup drives pattern-copying units in language models up to `13 billion` weights: an earlier layer stamps each word with what came right before it, and a later layer matches the current word against earlier stamps to copy what followed. When both layers lock together, in-context pattern copying jumps sharply alongside a small bump in training error.

## Where This Stops Working — and How to Disprove the Cleanup Explanation

If training uses no weight shrinking or other pressure favoring compact weights over heavy memorization, the model can stay locked in the crammed lookup solution and never jump to the general rule. Also, exact neuron-by-neuron wave breakdowns are verified on small math tasks; at `13 billion` weights and above, researchers rely on macroscopic complexity and pattern-copying scores that still require targeted internal knockouts.

**Disproof test:** Track the error from keeping only the key wave patterns alongside total weight size during modular-addition training, and compare a run with weight decay against one without it. If the wave-only error does not drop smoothly before test accuracy jumps—or if removing weight decay still produces the same sudden jump—the cleanup explanation is disproven.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| :--- | :--- |
| **Grokking** | A long delay after memorizing practice answers where test scores suddenly jump once a compact rule takes over |
| **Fourier Multiplication Algorithm** | Adding circle angles with repeating wave values to compute remainder sums using small weights |
| **Induction Head** | A two-layer copying circuit that matches an earlier token and repeats what followed it |
| **Singular Learning Theory (SLT) / Local Learning Coefficient (LLC)** | A geometric complexity score measuring how compact and favored a hidden solution basin is |

- **Pinned Source:** `mechanistic-interpretability-unified-concepts-research/research/deep-surveys/induction-heads-grokking-and-learning-dynamics.md`
- **Source SHA-256:** `da40366d9d4ec6d50c6a434713d93bc9c13a757d8b6d2e0b8903f9800b26eee9`
