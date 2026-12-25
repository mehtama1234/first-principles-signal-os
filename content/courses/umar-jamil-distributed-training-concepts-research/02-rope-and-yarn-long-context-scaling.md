# Why Stretching Only Slow Position Angles Lets a Model Read Four Times Longer Texts Without Blurring Nearby Words

> **Core Limit:** Hard Physical Boundary Law · **Course:** `umar-jamil-distributed-training-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does Reading a Text Four Times Longer Than Training Break a Language Model — and Why Does Uniformly Shrinking Positions Break Local Grammar?

To track word order without extra lookup tables, a language model groups numbers inside each word-piece into 2D pairs and rotates each pair by an angle that grows with the word's position. Fast-turning pairs complete many full circles over a short phrase and track adjacent words; slow-turning pairs turn less than one full circle across the whole training text and track broad document distance. Push text length past the training limit, and slow pairs rotate into angles the model never saw—while slowing every pair equally crams nearby words too close together and blurs local grammar.

## Why Unscaled Positions and Uniform Scaling Both Break Down

In the reference model, the rotated position slice holds 64 numbers, forming 32 separate 2D angle pairs computed in 32-bit precision with base 10,000.0 and an initial training length of 4,096 word-pieces. Because rotating two words' vectors makes their comparison score depend only on their relative distance, position tracking works cleanly up to 4,096 word-pieces.

When you feed the model 16,384 word-pieces—four times its original training length—two naive choices both fail:
- **Leaving rotation speeds untouched:** Every slow-turning pair only ever saw angles inside the 4,096-word range during training. Past 4,096 word-pieces, those slow pairs enter larger angles the model has never trained on, causing comparison scores to collapse.
- **Dividing every rotation speed by the same extension factor:** Slowing all 32 pairs equally keeps slow pairs inside their trained angle range, yet it also slows the fast-turning pairs by the exact same factor. A one-word step suddenly looks like a quarter-word step on the fast pairs, so neighboring words blur together and local grammar and exact copying fail.

A third problem appears at long lengths even if angles stay valid: each word-piece now compares itself against four times as many earlier words, spreading focus scores too thinly across the document.

## Why Splitting Rotation Pairs Into Three Speed Bands and Sharpening Focus Scores Fixes the Root Limit

The reference implementation fixes both failures by partitioning the 32 angle pairs into three bands whenever text length exceeds the 4,096-word training limit, using fast cutoff 32 full turns and slow cutoff 1 full turn (which maps to pair indices 10 and 23 out of 32):
1. **Fast pairs (32 or more full turns inside 4,096 words):** Left completely untouched at 1.0x speed, preserving sharp spacing between neighboring words.
2. **Slow pairs (fewer than 1 full turn inside 4,096 words):** Slowed down by 1 divided by the extension factor (1 / 40 = 0.025x), keeping their maximum turn inside the trained angle boundary.
3. **Middle pairs (indices 10 through 23):** Blended smoothly along a straight ramp between untouched and slowed speeds.

To fix the thinned-out focus scores across longer documents, the model also computes a length-based scaling multiplier (`0.1 * 1.0 * ln(40) + 1.0 = 1.3689`) and multiplies the comparison score scale by that factor squared (`1.3689 * 1.3689`), restoring sharp focus onto the right earlier words. Teams can therefore train cheaply at 4,096 word-pieces first—avoiding heavy quadratic comparison cost early—and then extend to 16,384 or 128,000+ word-pieces afterward.

This bottoms out in a **Hard Physical Boundary Law**: a model trained up to 4,096 word-pieces has a fixed seen-angle boundary on its slow position pairs. Stretching only the pairs that would cross that boundary—while leaving fast local pairs untouched—respects the long-range angle wall without destroying short-range resolution.

## Where This Stops Working — and How to Disprove It

Band-selective stretching still degrades if you push the extension factor to extreme lengths with zero brief follow-up training, because the middle ramp pairs and focus spread shift slightly from their original training distribution.

To disprove this explanation, measure prediction error and exact-phrase retrieval at 16,384 word-pieces (four times the 4,096 training length) after identical short fine-tuning under three setups: untouched rotation speeds, uniform scaling on all 32 pairs, and three-band selective scaling with score sharpening. If uniform scaling matches three-band scaling on local word-copying tasks, or if untouched rotations do not lose quality past 4,096 word-pieces, the claim that slow-angle boundaries and fast-angle resolution must be separated is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Rotary Position Embedding (RoPE) | Rotating 2D pairs of numbers in each token vector so comparison scores depend only on relative word distance |
| YaRN (Yet another RoPE extensioN / NTK-by-parts) | Splitting rotation pairs into fast (unscaled), middle (ramped), and slow (stretched) frequency bands using `beta_fast = 32` and `beta_slow = 1` |
| `precompute_freqs_cis` & `apply_rotary_emb` | Computing complex unit-circle rotation tables in `float32` and multiplying token pairs by them |
| `mscale` Softmax Temperature Scaling | Multiplying attention score scaling by `mscale^2` (`1.3689^2` at `rope_factor = 40`) to prevent attention scores from flattening at long lengths |
| `original_seq_len` vs. `max_seq_len` | The initial pretraining length boundary (`4096`) versus the extended target length (`16384`) |

- **Verified Upstream Survey:** `umar-jamil-distributed-training-concepts-research/research/deep-surveys/02-rope-and-yarn-long-context-scaling.md`
- **Pinned Source:** `raw-material/torchfeather/torchfeather/model/rope.py` (SHA-256: `b75bf5846278a2442e4e4f46dcf427ebb927163daf1d102c635160307e84758a`)
- **Upstream MML Packet:** `umar-jamil-distributed-training-concepts-research/mml/02-rope-and-yarn-long-context-scaling.json`
- **Evidence Boundary:** `rope.py` implements the exact frequency ramp and complex rotation math, but does not itself run live long-context retrieval benchmarks across extended text lengths.
