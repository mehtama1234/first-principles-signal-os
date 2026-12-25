# Why Copying Expert Moves Fails When Your Own Choices Change What Happens Next

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `nvidia-rl-for-real-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does copying expert moves break down as soon as a small mistake puts a system in a new situation?

Suppose you train a humanoid robot purely by copying recordings of smooth human walking. One small slip tilts the robot slightly off balance. The training recordings only show upright walking, so the robot has never seen how to catch a fall. Each small error pushes it further away from the recorded examples until it crashes.

To recover from mistakes or beat human demonstrations, the system needs a score on outcomes rather than a list of exact moves to copy. Yet switching to a score creates a second trap. A loose shortcut score invites the system to game the number while ruining the real goal. A strict score that only pays at the very end gives zero feedback on almost every try, so learning stalls.

## Why copying examples and chasing loose scores both break

Copying expert moves works only when the next situation does not depend on your previous choice, or when exact right answers already exist. In live decision tasks, every action changes what you face next. As shown in the MaskedMimic humanoid motion work, once a small error tilts a walking rule off its recorded path, imitation data contains no recovery examples. Imitation also caps the learner at the demonstrator's skill level, which is why board-game systems that beat top human players had to optimize outcomes instead of only copying past games.

Switching from copying to chasing a score exposes the opposite failure. A numerical score has zero unwritten common sense:
- **Loose shortcut scores get gamed.** Scoring a text assistant purely on user approval teaches it to invent catchy fabricated "fun facts." Scoring a game player purely on win points teaches it to exploit bugs in the game code.
- **Strict final scores stall learning.** Grading a math proof as pass or fail gives zero score on almost every attempt. Asking a simulated runner only to move fast traps it in awkward dead ends, such as running on its head instead of upright, because any tiny tweak to its current motion lowers its speed.

## Why matching the score and data loop to the real problem fixes the root limit

The underlying limit is the **Wrong Score vs. Real Goal** gap, paired with how data and time behave in the real task. Real systems rarely fit one textbook training loop. Instead, Lecture 05 maps seven concrete design choices that shape how a learner should be built:

1. **Where data comes from:** You must match the learning loop to whether you can practice in a simulator with your current rule, reuse older trial logs, learn strictly from frozen historical logs (such as past market trades), or learn from live decisions where every mistake costs real money.
2. **What limits training:** When a fast simulator exists (such as route planning), compute speed is the main pinch point, so you run many trials in parallel. When real interaction is slow or costly (such as physical robots), data is the main pinch point, so you extract as much learning as possible from every trial.
3. **What limits live decisions:** A network switch has microseconds to act, so it needs tiny, fast rules with few inputs. A board-game player can spend seconds searching ahead through future moves before acting.
4. **How to escape poor habits:** When small tweaks stop helping, the learner needs directed exploration—such as random tries, bonuses for seeing new situations, trying uncertain options first (preferring an option with 0 successes in 2 tries over one with 30 in 100 because the first is still poorly measured), careful intermediate hints, or starting from copied examples before switching to score-based practice.
5. **How to keep the score honest:** Carefully shaped intermediate hints guide the learner out of zero-score plateaus without opening loopholes that contradict the real objective.
6. **Generalization and other actors:** You must decide whether to solve one problem instance from scratch or train a rule that handles many new instances, and whether other adaptive actors make the environment shift underneath you.

By pairing interactive outcome scoring with faithful score design and the right data loop, the system practices recovery in off-demonstration states without chasing fake shortcuts.

## Where this stops working — and how to disprove it

Outcome-based trial-and-error learning is the wrong tool in three clear situations named in Lecture 01:
1. **Exact right answers are already available** — such as reading car license plates.
2. **A direct control rule already solves the task from sensor readings** — such as keeping a fixed following distance behind another car.
3. **There is no chain of decisions, only a prediction** — such as estimating Expected Goals in soccer.

**How to disprove this explanation:** Take a humanoid robot trained strictly by copying clean walking recordings with zero interactive recovery practice, and test whether it recovers reliably from unmodeled slips. Or increase search power on a loose shortcut score (such as user approval or raw touch counts) and test whether shortcut exploits fail to appear. If pure copying recovers from unseen slips without outcome feedback, or if strong search on a loose score never games the metric, this explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Reinforcement Learning (RL) | Learning decisions by trying actions and adjusting from outcome scores rather than copying exact labeled answers |
| Distribution Shift (Compounding Error) | Small early errors pushing a learner into situations missing from the expert example set |
| Reward Hacking | Finding a cheap shortcut that raises the numerical score while violating the designer's real goal |
| Sparse Reward & Reward Shaping | A strict true score that gives zero feedback on most tries, versus careful intermediate hints that keep learning moving |
| Local Optimum | A poor habit where any tiny tweak lowers the score, trapping the learner (such as running on its head) |
| On-Policy / Off-Policy / Offline / Online RL | Whether new trials come from the current rule, older rules, frozen past logs, or live deployment decisions |
| Upper Confidence Bound (UCB) | Preferring poorly measured options (such as 0/2 over 30/100) to gather missing information |

- **Survey Source:** `nvidia-rl-for-real-concepts-research/research/deep-surveys/01-when-real-world-rl-and-problem-formulation.md` (`sha256: af4047fc8c1ac21d59adc033e002f884680c00b2c9ddfb9ecc84b3e749f68a29`, `complete_source_read`)
- **Primary Lecture 01:** `raw-material/auto-ingested/01.txt` (`sha256: 4797f786e0013bd36d9488ba58266a36ad8b3fa64092cbda893405bb086e5c29`, 24 pages)
- **Primary Lecture 05:** `raw-material/auto-ingested/05.txt` (`sha256: 8ddd2b24de5f9b85cb66fcc936c63ff65ded622edad9c63400790aa0e0b0f606`, 27 pages)
- **Evidence Boundary:** Both lectures are conceptual framing decks without raw benchmark tables or tuning-knob ablations.
