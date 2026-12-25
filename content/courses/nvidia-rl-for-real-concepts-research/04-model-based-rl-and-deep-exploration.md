# Deep Survey 04: Model-Based RL, Planning, and Deep Exploration

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `nvidia-rl-for-real-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can an agent reuse scarce real experience to plan ahead and aim its trials toward genuinely unknown paths instead of guessing blindly?

When real trials are scarce, guessing at random wastes almost every attempt before ever hitting a rare winning chain. Instead, you build a mental map to practice moves cheaply in imagination, and you add an optimism bonus that pulls you toward unknown places you have barely tested. The answer changes when your map has systematic errors or when endless random static tricks the bonus into staring at noise instead of real structure.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Combined learned world models and lookahead planning (MPC, MCTS, AlphaZero, MuZero, Dreamer) with uncertainty-directed exploration (UCB, Optimistic Q-Learning, and Random Network Distillation) across Lectures 06 and 07-08.

**Why that mechanism works:** Imagining trajectories inside a world model multiplies policy updates per real environment step, while propagating count-based or prediction-error optimism bonuses backward through step-ahead value updates guides the agent straight to under-sampled states instead of suffering exponential random-walk odds.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Directly attacks the sample-support limit: in physical robotics or long-horizon sparse tasks, real-world interaction samples are too scarce to cover every state-action sequence by undirected trial and error.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If undirected epsilon-greedy exploration solves deep combination locks (horizon H >= 10) in polynomial episodes, or if a model-based planner outperforms real-world rollouts even when its learned dynamics model systematically predicts the wrong sign of rewards, this explanation is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Model Predictive Control (MPC)** | practicing a sequence of moves on your map, executing only the first step, and replanning from the new reality |
| **Latent World Model (MuZero / Dreamer)** | a compressed mental map that predicts only what matters for scores and decisions instead of raw pixels |
| **Upper Confidence Bound (UCB)** | choosing the option with the highest score plus an unknown-path bonus that shrinks as you test it |
| **Random Network Distillation (RND)** | measuring how unknown a state is by how poorly a trained network mimics a fixed random target there |

- **Original Course Title:** Deep Survey 04: Model-Based RL, Planning, and Deep Exploration
- **Pinned Primary Source:** `research/deep-surveys/04-model-based-rl-and-deep-exploration.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab04_model_based_rl_and_deep_exploration.py`
