# Deep Survey: Sharded Matrix Multiplications, Collective Communication & Overlapping

> **Core Limit:** Waiting and Moving Data  
> **Course:** `google-deepmind-scaling-book-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can splitting one large multiplication across several chips waste half of every step waiting on messages?

When two chips split the same matching edge of a table, neither chip holds the full answer alone. Each chip finishes its slices and then must wait while partial totals travel across the wire. When work is broken into small chunks so math and shipping overlap, however, that wait largely vanishes.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Pair column-sharded and row-sharded layers (eliminating inner reductions), use ReduceScatter instead of AllReduce when outputs stay sharded, and chunk collectives to overlap with matrix compute.

**Why that mechanism works:** Replacing an AllReduce with ReduceScatter halves wire bytes, pairing complementary splits across chips removes one barrier per MLP block, and chunking runs wire transfers concurrently with math instead of sequentially.

**Why this hits a hard limit (Waiting and Moving Data):** It converts additive compute-plus-communication time into the maximum of the two, preventing wire movement from halving hardware utilization.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If replacing serialized AllReduce with K-chunked collective matmul when T_math equals T_comms fails to reduce total step time below 0.75 * (T_math + T_comms), then communication overlap is not hiding wire transfer time.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Contracting Dimension** | the matching inner edge of two tables that gets summed away |
| **ReduceScatter vs. AllReduce** | sending each chip only its needed piece of the final totals instead of broadcasting everything |
| **Collective Matmul / DualPipe** | streaming chunks so math and wire shipping overlap continuously |

- **Original Course Title:** Deep Survey: Sharded Matrix Multiplications, Collective Communication & Overlapping
- **Pinned Primary Source:** `research/deep-surveys/sharded-matmul-and-collectives.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab03_sharded_matmul_and_collectives.py`
