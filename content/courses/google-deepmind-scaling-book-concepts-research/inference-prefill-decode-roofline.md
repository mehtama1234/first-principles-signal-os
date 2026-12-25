# Reading Prompts Is Math-Bound While Writing Replies Hits a Dual Memory Wall

> **Core Limit:** Waiting and Moving Data · **Course:** `google-deepmind-scaling-book-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a model read a thousand-word prompt in a blink yet spend much longer per word while writing its reply?

Answering a prompt runs in two physically opposite stages. During prompt reading, the chip processes all prompt words together in one wide grid multiply. Because thousands of words share a single load of the model weights, math circuits stay completely busy.

During word-by-word reply writing, the chip produces only one new word per active conversation at a time. On every single generated word, the chip must haul every model weight AND every active conversation's entire saved history across the memory wires. For interactive batch sizes, math circuits sit mostly idle while memory wires set the pace.

## Larger Batches Help Feed-Forward Layers but Cannot Fix History Reads

A common mistake is assuming that batching more conversations together will eventually make reply writing math-bound. That works for feed-forward weight tables, because every active conversation shares the exact same weights—so batching 100 conversations reuses each weight byte 100 times.

It fails completely when each word looks back over past words. Every active conversation carries its own private saved history of past words. Doubling the number of active conversations doubles lookback math AND doubles the saved-history bytes read from memory at the exact same rate.

In 16-bit numbers, the math operations performed per byte of saved history stay frozen at the ratio of query heads to saved-history heads—regardless of batch size or prompt length:
- With one saved-history head per query head, the lookback step performs roughly 1 math operation per byte moved.
- With 8 query heads sharing each saved-history head, the lookback step performs roughly 8 math operations per byte—still 20x to 40x below modern chip ceilings of 166 to 313 math operations per byte.

Meanwhile, saved-history bytes grow linearly with prompt length. Sizing a server only by model weights (for instance, 140 billion bytes for a 70-billion-weight model in 16-bit) ignores saved history; once prompts pass 16,000 to 32,000 words, saved history fills chip memory, caps the maximum batch size, and forces even feed-forward layers back into memory-wire starvation.

## Compressing Saved History Cuts Memory Traffic and Allows Larger Batches

Because batching cannot raise the lookback step's math-to-byte ratio, shrinking the saved history per word is the only design lever that cuts history memory traffic directly:

1. **Share or compress saved history across lookup heads.** Grouping 8 query heads onto 1 saved-history head cuts saved-history bytes by 8x. Compressing keys and values into a single shared 512-number compressed list per word (plus a small position key) shrinks saved history far further, directly speeding up every word-by-word step and freeing memory for much larger active batches.
2. **Pair compression with high-capacity, fast-wire memory.** Chips built specifically for live serving—such as flagship designs with 192 billion bytes of fast memory and 7.37 trillion bytes per second of memory wire speed (4.5x the prior generation's wire speed)—expand both the maximum batch capacity and the raw word generation rate.

This directly tackles **Waiting and Moving Data**: fewer saved-history bytes moved per generated word lowers per-step memory time and lets larger batches keep feed-forward math circuits fed.

## Where This Stops Working — and How to Disprove It

At very short prompts (under roughly 512 words) and tiny batch sizes, reading the model weights themselves dominates memory traffic over saved history. In that short-prompt regime, compressing saved history yields only modest speedups until prompts grow long or batches grow large. Memory-wire bounds also do not measure quality loss from aggressive low-bit rounding or dropping old history entries.

**Disproof test:** At a 32,000-word prompt length where model weight wire speed is not saturated, double the active batch size from 16 to 32 conversations. If lookback word-generation speed per chip fails to rise proportionally—or if per-step lookback time stays locked to total saved-history bytes divided by memory wire speed—then private per-conversation history reads are indeed capping lookback speed.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Prefill vs. Decode | Compute-bound parallel prompt reading versus memory-bandwidth-bound word-by-word generation |
| KV Cache | Saved per-token key and value vectors ($2 \cdot L \cdot n_{kv} \cdot d_h \cdot b_{kv}$ bytes/token) reloaded every decode step |
| Grouped-Query Attention (GQA) | Sharing one KV head across $g = n_q / n_{kv}$ query heads (e.g., $g = 8$ in LLaMA 3-70B) |
| Multi-head Latent Attention (MLA) | DeepSeek-V3's low-rank compression of keys and values into a shared $d_c = 512$ latent vector plus decoupled RoPE key |
| TPU v7 Ironwood HBM3e | 192 GB HBM3e capacity and 7.37 TB/s bandwidth (4.5x TPU v6e Trillium) targeting inference memory walls |

- **Primary Source:** `research/deep-surveys/inference-prefill-decode-roofline.md`
- **Source SHA-256:** `46b84d35a71530740826aeaab1e15e81bc554a7c2d9237aa03c8fa6cfcc772ca`
- **Inspection Scope:** `complete_source_read`
- **Verification Lab:** `labs/lab06_inference_prefill_decode_roofline.py`
