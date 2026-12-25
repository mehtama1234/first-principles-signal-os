# Why Compressing Past-Word Notes Speeds Up Writing Yet Spikes Memory If Copied Directly Into Training

> **Core Limit:** Waiting and Moving Data · **Course:** `umar-jamil-distributed-training-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why Does a Memory-Saving Trick That Shrinks Saved Past Notes by 56 Times During Writing Actually Waste Memory During Training?

When a language model generates a reply one word-piece at a time, it saves summary vectors for every earlier word so it does not recompute them on every step. Standard multi-head setups store two separate vectors for every comparison head on every past word—32,768 numbers per word per layer at large scale—forcing the chip to stream gigabytes of past notes across a narrow memory wire just to write one word. Compressing every past word into one shared 576-number summary and folding expansion weights into neighboring weight tables cuts those memory reads by 56.89 times during writing. Yet copying that exact folded path straight into training widens every head's saved intermediate values fourfold and spikes peak training memory by 20 to 34 percent.

## Why Standard Saved Notes Stall Writing — and Why Folding Weights Early Breaks Training

In a standard large model with 128 comparison heads of width 128 each, saving separate key and value vectors for every head costs `2 * 128 * 128 = 32,768` numbers per word per layer. During word-by-word writing, the chip must pull that entire growing table out of main memory on every single generated word, stalling the fast math circuits while bytes crawl across the memory wire.

Compressing each word's 2,048-number list into one shared 512-number compact summary plus one shared 64-number position slice (576 numbers total across all heads) shrinks the saved table by 56.89 times (32,768 down to 576). Keeping the 64-number position slice separate is mandatory: word-order rotations depend on each word's exact position, so if rotations sat inside the 512-number summary, you could not merge the expansion tables into the query and output tables ahead of time. Because multiplying grids of numbers can be regrouped—`(A * B) * C = A * (B * C)`—the writing path merges the key expansion table directly into the query weights and the value expansion table directly into the output weights, reading only the tiny 576-number shared cache (zero-padding the 512-number value slice to 576 so fast comparison routines run without altering any math, then slicing the zeros back off).

However, running that exact merged path during training creates the opposite problem. During training, the chip must save every layer's intermediate comparison values until the backward learning step arrives. In merged mode, every single head's query and output expands from head width 128 up to the 512-wide shared summary—four times wider per head across all 128 heads. At 16,384-word scale across 8 sequence-parallel chips, that expansion adds 9.2 gigabytes to 19.2 gigabytes of peak saved memory (a 20 to 34 percent jump), causing out-of-memory crashes.

## Why Using Two Separate Paths for Training and Writing Fixes the Root Limit

The reference design fixes this trade-off by keeping the exact same stored weights while switching execution order between training and live writing:
1. **Live word-by-word writing (merged path):** Pre-merges the key and value expansion tables into the query and output weights once, so every generated word streams only 576 shared numbers per past word from main memory instead of 32,768.
2. **Training (explicit unmerged path):** Keeps the 512-number compact summary and 64-number position slice only as the compact transport layer—in multi-chip sequence-parallel training, chips exchange only the compact 512-number summary across network links (cutting network traffic by 1.98 times), then expand keys and values locally on each chip so saved backward values stay at narrow 128-wide head size (matching explicit memory within 0.5 percent).

This bottoms out in **Waiting and Moving Data**: single-word writing is bounded by bytes moving from main chip memory, while multi-chip training is bounded by both chip-to-chip link traffic and saved backward memory. Regrouping the exact same grid multiplication differently for each regime removes the active choke point in both without changing a single mathematical result.

## Where This Stops Working — and How to Disprove It

Weight merging cannot be applied to the 64-number position slice because position-dependent rotations sit directly between the two compared vectors. Moreover, merged mode only hurts training memory when the shared summary width exceeds the per-head width (512 > 128); if a model sets summary width smaller than or equal to head width, the fourfold per-head expansion disappears.

To disprove this explanation, measure (1) main-memory bytes read per generated word-piece in explicit mode versus merged mode, and (2) peak saved backward memory during training in merged mode versus explicit mode at 128 heads, head width 128, and summary width 512. If merged mode fails to slash memory reads during writing, or if merged mode uses less peak training memory than explicit mode, this explanation is false.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
|---|---|
| Multi-Head Latent Attention (MLA) | Compressing per-head keys and values into one shared compact vector (`kv_lora_rank = 512`) plus a shared position slice (`64`) |
| Weight Absorption (`absorb_mla_weights` / `forward_absorbed`) | Merging up-projection matrices `W_UK` into `W_Q` and `W_UV` into `W_O` via matrix associativity so decode reads only the 576-wide cache |
| Decoupled RoPE (`qk_rope_head_dim = 64`) | Keeping position rotations outside the compressed vector so weight absorption remains algebraically valid |
| KV Cache | The growing table of saved past-token keys and values read on every decode step |
| Laga (Latent All-Gather Attention) | Communicating the compact 512-wide latent across GPUs (1.98x less traffic) and expanding `K, V` locally to avoid the 20–34% (9.2–19.2 GB) training memory spike |

- **Verified Upstream Survey:** `umar-jamil-distributed-training-concepts-research/research/deep-surveys/03-multi-head-latent-attention-and-weight-absorption.md`
- **Pinned Source:** `raw-material/frontier-sources/mla-weight-absorption-and-laga-sp.md` (SHA-256: `2e267a912e6717c7b87088fd31468c8b0677b80b8244e7115e428b5e5640c360`)
- **Upstream MML Packet:** `umar-jamil-distributed-training-concepts-research/mml/03-multi-head-latent-attention-and-weight-absorption.json`
- **Evidence Boundary:** Local `torchfeather` code implements explicit and absorbed paths on a single rank; the 20–34% (9.2–19.2 GB) training memory spike and 1.98x communication drop come from Laga (`arXiv:2607.17644v1`) and analytical shape counts.
