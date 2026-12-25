# Why Waiting for the Final Score Hides Which Early Move Actually Helped

> **Core Limit:** Feedback and Delay · **Course:** `nvidia-rl-for-real-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a learner not tell which early move helped when the final score arrives much later?

Suppose a soccer player makes a sharp forward pass, and twenty seconds later a striker misses the shot because of a gust of wind or a diving goalkeeper. The final score for the possession is zero. If you only judge the pass by the final score, you blame a good pass for bad luck that happened much later.

Now add a second problem: real tasks have far too many situations to list in a lookup table. Even a small building with 2 elevators and 10 floors has about 10 billion distinct combinations of elevator positions and waiting passengers. Large games and physical robots have even more. Waiting for final scores floods learning with late random noise, while lookup tables cannot even fit in memory.

## Why lookup tables and raw final-score updates break

Lookup-table planning works cleanly on tiny worlds. In Lecture 02's 4-situation ring example (with moves +1 or -1, future weight 1/2, and step scores equal to the spot number 0 through 3), you can solve exact long-term scores directly: 5/3, 7/3, 11/3, and 13/3. Repeated one-step updates shrink the gap to the true scores by half on every sweep.

Real systems break that clean setup in three ways:
1. **Explosion of situations:** A lookup table needs at least one slot per situation. At 10 billion elevator-and-passenger combinations (10,000 elevator states times 1,000,000 user states), visiting and storing every slot is impossible.
2. **Past scores add pure noise:** When updating an early move using the whole run's score, rewards earned before that move had nothing to do with it. Including them adds pure random scatter to every update.
3. **Unshifted scores praise bad moves:** Lecture 03 gives a clear 1-step example with two moves scoring 4 and 8. Both numbers are positive. If a small sample happens to try only the worse move four times in a row, raw positive scores push the learner to pick the worse move even more often.

## Why step-ahead guesses and baselines fix the delay limit

The root bottleneck is **Feedback and Delay**: waiting for distant outcomes mixes an early choice with every later choice and random event. Lectures 02 and 03 show how four stacked changes cut through that delay without needing a giant table:

1. **Replace giant tables with smooth predictors:** Instead of storing a separate number for all 10 billion situations, train a compact predictor that estimates the future score of similar situations, or directly adjust the move-picking rule itself.
2. **Count only future scores:** When judging a move at step `t`, drop all scores earned before step `t`. Only outcomes after the move can belong to it. This keeps the average update exact while cutting scatter.
3. **Compare against a situation baseline:** Subtract the average expected score of the current situation before rewarding or penalizing a move. In the two-move example (scores 4 and 8, average 6), subtracting 6 turns the feedback into -2 for the worse move and +2 for the better move. Mediocre moves stop getting praised.
4. **Blend short-step guesses with longer runs:** Instead of waiting until the end of the play, judge a move by its immediate score plus how much the predicted value of the next situation went up. For the soccer pass, the next situation has a much higher scoring chance, so the pass gets positive credit even if the striker later slips. A tunable blending dial lets you mix 1-step updates with multi-step runs, balancing late random noise against errors in your running guess.

## Where this stops working — and how to disprove it

Short-step guessing trades away late random noise for **guess error**. When your running score predictor is freshly initialized or badly miscalibrated, trusting 1-step comparisons too heavily feeds the predictor's own mistakes straight into the decision rule. Furthermore, as Lecture 02 warns on page 72, once you replace an exact lookup table with a restricted predictor class, the mathematical guarantee that repeated updates settle to the exact best scores no longer holds.

**How to disprove this explanation:** Run a long-horizon noisy decision task with equal trial budgets, comparing raw full-run updates (no baseline, no step-ahead predictor) against baseline-subtracted blended updates. If raw full-run updates match or beat the baseline-and-blend method at the same sample budget, this explanation is wrong. Likewise, if pure 1-step updates still learn cleanly when the running predictor is badly biased, the noise-versus-guess-error tradeoff does not hold.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Markov Decision Process (MDP) | A step-by-step decision setup where the current situation holds what you need to predict the next transition and score |
| Bellman Equation & Contraction Operator | The step-ahead rule linking a situation's value to immediate score plus discounted next-situation value, shrinking errors by factor $\gamma$ per sweep |
| Value Iteration / Policy Iteration / Q-Learning | Lookup-table methods that sweep step-ahead updates to find exact best values and moves |
| Deep Q-Network (DQN) | Replacing a giant value lookup table with a neural network predictor |
| Reward-to-Go (REINFORCE) | Crediting a move only with scores earned after it, dropping earlier scores |
| Actor-Critic Baseline | Subtracting a situation's expected value $V(s)$ so only better-than-expected moves get pushed up |
| Generalized Advantage Estimation (GAE) / TD($\lambda$) | A blending dial between 1-step guess comparisons (low noise, higher guess bias) and full-run outcomes (zero guess bias, high late noise) |

- **Survey Source:** `nvidia-rl-for-real-concepts-research/research/deep-surveys/02-foundations-bellman-and-value-approximation.md` (`sha256: b1ee35f9ed6eeb389f91d6178b1d4ef30157d51b5708b1ea909510a5abcda114`, `complete_source_read`)
- **Primary Lecture 02:** `raw-material/auto-ingested/02.txt` (`sha256: 4feac8e1b9853df0af41ac8bd8c1f19e4a66f5360e2678b652e838e7ca8b9ce8`, 77 pages)
- **Primary Lecture 03:** `raw-material/auto-ingested/03.txt` (`sha256: 758c227e8f1d0c374f7719095d7905bdb86de83e962525a70a88e17f1f81332d`, 40 pages)
- **Evidence Boundary:** Both lectures provide analytical derivations and worked examples rather than large-scale runtime benchmarks; tabular contraction guarantees do not automatically carry over to neural predictors.
