# Checking Five Guessed Words Uses Idle Math Inside One Memory Read

> **Core Limit:** Waiting and Moving Data · **Course:** `jax-ml-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does checking five drafted words in parallel cost nearly the same step time as generating one word during low-batch serving?

Live text serving runs across two opposite physical phases. Reading the user's prompt processes all input words in parallel, sitting well past the chip's balance point so math circuits stay busy and set the wait for the first word. Writing the reply produces just one word per user per step, dragging every model weight and every saved prompt history across memory wires while leaving almost all math circuits idle.

Because reading 140 billion bytes of 16-bit weights off fast chip memory dominates step time at small batch sizes (well below roughly 240 words per step), the chip has huge spare math capacity sitting unused on every single step. Passing 5 drafted candidate words through the full model in one parallel check reuses that exact same weight read, costing nearly the same wall-clock time as checking 1 word.

## Single-Word Generation and Shared Pools Leave Both Speed and Economics Broken

Serving fleets are priced in words per second per dollar inside strict worst-case wait targets for both the first word and every word after. Two naive habits break that tradeoff:

- **Generating strictly one word per memory pass:** Even if you only want one user's reply as fast as possible, hauling the entire weight table across memory wires for every single word puts a hard physical speed ceiling on reply rate.
- **Mixing prompt reading and reply writing on one chip pool:** Long prompt bursts saturate math circuits and stall active word-by-word replies sharing the same chips, blowing tail-latency promises even when average output looks high.

## Speculative Verification, Weight Shrinking, and Split Pools Break the Memory Wall

Three concrete physical levers work together to push both reply speed and total chip output outward:

1. **Draft cheaply and verify in parallel using spare math.** A lightweight prediction head fused with multi-layer features proposes several candidate words cheaply, and the full target model checks all of them in a single parallel pass using exact rejection math so the final output probabilities remain bit-for-bit identical to the full model. In recent benchmarks, this direct feature-fused drafting cuts reply latency by up to 6.5x (roughly 1.4x faster than prior drafting designs) and still delivers 1.38x higher total output at batch size 64.
2. **Shrink or split weights to speed up each memory pass.** Rounding weights from 16-bit to 8-bit halves the bytes read per step (doubling low-batch speed directly), while splitting weights across multiple chips multiplies combined memory bandwidth until cross-chip syncs overtake memory reads.
3. **Separate prompt reading from reply writing onto dedicated pools.** Isolating the two phases eliminates cross-phase stalls and lets each pool choose its own chip-splitting layout, serving up to 7.4x more requests or meeting 12.6x tighter wait targets while keeping more than 90 percent of users on time.

This directly solves **Waiting and Moving Data**: it turns idle math cycles inside each memory read into multiple accepted words per pass while stopping prompt bursts from blocking replies.

## Where This Stops Working — and How to Disprove It

Speculative verification stops paying off once serving batch sizes climb near or past the chip's math-versus-memory balance point—because math circuits are no longer spare—or on unpredictable tasks where draft acceptance drops near zero. That is why latency speedups of up to 6.5x at batch 1 narrow to 1.38x at batch 64.

**Disproof test:** Take a 70-billion-parameter 16-bit model (140 billion bytes of weights on 3.35 trillion bytes per second of memory bandwidth) at batch size 1, and compare standard 1-word generation against parallel verification of 5 drafted words accepting an average of 3.5 words per step. If checking 5 words in parallel fails to stay memory-bandwidth-bound (nearly identical step time to 1 word) and cut milliseconds per accepted word by more than 3x, then the spare-math memory-ceiling explanation is wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Prefill (TTFT) vs. Decode (TPOT) | Compute-bound prompt reading (Time-to-First-Token) versus memory-bandwidth-bound generation (Time-per-Output-Token) |
| Speculative Decoding (`arXiv:2503.01840`, EAGLE-3) | Lightweight multi-layer feature-fusion drafting + parallel verification (up to 6.5x latency speedup; 1.38x throughput at batch 64 in SGLang) |
| Exact Rejection Sampling | Mathematical verification rule guaranteeing identical output distribution to the unassisted target model |
| Prefill-Decode Disaggregation (`arXiv:2401.09670`, DistServe) | Separate GPU pools serving up to 7.4x more requests or 12.6x tighter SLOs (>90% TTFT/TPOT compliance) |
| Weight Quantization & TP Decode Sharding | Halving weight bytes (BF16 → INT8/FP8) or multiplying aggregate HBM bandwidth across $N_{\text{TP}}$ chips |

- **Primary Source:** `research/deep-surveys/llm-inference-prefill-decode-and-latency.md`
- **Source SHA-256:** `5c75357d8686b19586edc424ec4afbedc003140d8e7e2bc0f25705a7ea26e514`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab06_inference_prefill_decode_speculative.py`
