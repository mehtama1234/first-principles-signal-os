# Compressing Saved Word States Breaks the Memory-Wire Wall

> **Core Limit:** Waiting and Moving Data · **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Do Large Language Models Spend More Time Moving Past Notes Than Doing Math?

Every time a language model writes one new word in a long conversation, it must look back at the saved states of every earlier word. On modern AI chips, multiplying numbers is hundreds of times faster than hauling bytes from main chip memory across the memory wires to the math units.

Because each new word only produces one small lookup list, the math circuits finish their work almost instantly and then sit idle waiting for the memory wires to stream gigabytes of model weights and saved past-word states. Compressing those saved states into a compact shared summary, keeping block math inside fast on-chip memory, and activating only a small slice of model weights per word directly cut the bytes moved on every step.

## Why Counting Only Math Steps Misleads Engineers on Real Chips

Word-to-word comparison gives every word direct one-hop access to every earlier word in a sequence, avoiding older step-by-step memory bottlenecks. That flexibility creates two distinct data-movement walls on real silicon:

1. **Quadratic score tables during training and prompt reading:** For a sequence of length $L$, naive word comparison writes the full $L \times L$ table of word-pair scores out to slow main chip memory and reads it back. Even though multiplying numbers is fast, moving $L \times L$ temporary tables clogs the memory wires.
2. **Linearly growing saved states during word-by-word writing:** Generating word $t$ requires reading the saved key and value states for all $t - 1$ earlier words out of main chip memory. As conversations stretch to tens of thousands of words and user batches grow, those saved-state bytes swamp both main-memory space and wire speed.

Naive math-step counting predicts that small-batch word generation should be fast because it performs very few multiplications. On real hardware, the opposite happens: the chip spends most of its clock cycles waiting on main-memory reads.

## Why On-Chip Tiling, Compact State Summaries, and Selective Weights Cut Wire Traffic

Modern designs attack the **Waiting and Moving Data** wall on two fronts simultaneously:

1. **Hardware-pipelined on-chip blocks during reading and training:** Splitting sequences into small blocks that stay inside tiny fast on-chip memory keeps main-memory traffic growing straight with $L$ instead of quadratic. Newer asynchronous designs overlap memory copies with table math and special-function exponentials: on H100 chips, this lifts hardware use from 35% to **75%** (**740 trillion half-precision math steps per second**, a **1.5× to 2.0×** speedup) and reaches roughly **1.2 quadrillion 8-bit math steps per second** with **2.6× lower rounding error** than baseline 8-bit word comparison. On newer B200 chips—where math speed doubled faster than on-chip memory wire speed and exponential units—larger tiles and software-emulated exponentials reach **1,613 trillion 16-bit math steps per second** (**71% utilization**), up to **1.3×** faster than vendor libraries and **2.7×** faster than standard compiled code.
2. **Compact low-rank saved states and selective specialist layers during writing:** Instead of saving separate full key and value lists for every comparison head, compressing them into one compact shared summary shrinks the bytes hauled per word. Pairing that compact state with selective specialist layers—where a **671-billion-weight** model activates only **37 billion weights per word**—slashes both saved-state reads and active weight reads. Trained on **14.8 trillion words** with balance rules that avoid unstable loss penalties, that full run finished in **2.788 million H800 chip-hours** with zero irrecoverable training spikes or rollbacks.

## Where Shrinking Memory Traffic Stops Working — and How to Disprove It

Compressing saved word states and active weights only speeds up word generation while **memory-wire speed is the active ceiling**:

- **Crossing into the math-bound regime:** If state compression and large user batches push the ratio of math steps per byte moved above the chip's hardware balance point, the math circuits themselves become the new ceiling and further byte compression stops adding speed.
- **Short contexts:** On very short conversations, saved-state bytes are tiny compared to model weights, so compressing saved states barely changes total wire traffic.

**How to disprove this explanation:** Measure bytes moved from main chip memory per generated word across context lengths from 512 to 32,768 words for standard multi-head comparison, grouped-query comparison, and compact low-rank comparison under a fixed memory-wire-speed ceiling. If shrinking saved-state bytes per word does *not* raise word-generation speed proportionally in the memory-bound regime, the data-movement explanation is wrong.

## Formal Names & Verified Sources

| Formal Technical Term | Plain-Language Meaning |
| :--- | :--- |
| **Scaled Dot-Product Attention & KV Cache** | Comparing each token against all prior tokens and saving past Key/Value tensors in HBM to avoid recomputation during decode. |
| **FlashAttention-3 (`arXiv:2407.08608`)** | Hopper H100 tiled attention using warp specialization, overlapped matmul/softmax, and FP8 incoherent processing (740 TFLOPs/s FP16, ~1.2 PFLOPs/s FP8). |
| **FlashAttention-4 (`arXiv:2603.05451`)** | Blackwell B200 tiled attention using async MMA, larger tiles, software exponentials, and 2-CTA MMA (1,613 TFLOPs/s BF16, 71% utilization). |
| **Multi-head Latent Attention (MLA) & GQA** | Compressing keys and values into a compact low-rank latent vector (MLA) or sharing KV heads across query groups (GQA) to cut HBM decode traffic. |
| **DeepSeek-V3 & DeepSeekMoE (`arXiv:2412.19437`)** | 671B-parameter sparse MoE activating 37B params/token with auxiliary-loss-free load balancing and multi-token prediction (14.8T tokens, 2.788M H800 GPU hours). |

- **Pinned Source:** `d2l-dive-into-deep-learning-concepts-research/research/deep-surveys/attention-kv-cache-and-transformers.md`
- **Source SHA-256:** `b4aab3a1992ed6be4f83027450b747f6d853afcac17e51eed3017881819f73ea`
