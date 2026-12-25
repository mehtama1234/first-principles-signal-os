# Numbered Slots and Duplicate Trimming Rebuild an Ordered Data Stream Inside a Fixed Memory Cap

> **Core Limit:** Missing or Mixed Information · **Course:** `stanford-cs144-computer-networking-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a receiver rebuild an exact, unbroken message from shuffled, repeated, and missing network chunks inside a small memory limit?

The underlying internet wire does not deliver a clean, unbroken stream of bytes. It only makes a best-effort attempt to carry short chunks of roughly 1,500 bytes (up to about 1,460 bytes of payload). Any chunk can be lost, delivered late behind newer chunks, duplicated, or corrupted along the way.

Yet web browsers, email programs, and file transfers expect an exact, ordered stream of bytes with a clear ending. Reliability does not have to come from the wires themselves. The receiving computer builds it by tagging every single byte with a unique position number, holding early arrivals in a small staging area while waiting for missing gaps, and handing contiguous bytes straight to the reading program the instant each gap closes.

## Why Keeping Raw Arriving Chunks or Treating Capacity as Stream Length Breaks

Two naive designs break quickly under real network faults:

- **Storing overlapping chunks as a raw list:** If the receiver simply appends every arriving chunk to a list until missing gaps show up, a lossy network or malicious sender can repeat the same 1,000-byte slice a thousand times and exhaust memory even though only 1,000 unique bytes exist.
- **Confusing memory capacity with total message length—or closing too early:** A memory holding area with even a 1-byte capacity can carry a message up to $2^{64}$ bytes long as long as the reading program drains bytes while new ones arrive. Likewise, if a chunk carrying the end-of-message flag arrives while earlier bytes are still missing—or if its tail had to be clipped to fit the memory cap—closing the stream immediately cuts off the true message.

## Why Shared-Window Clipping and Slot-Level Deduplication Fix the Root Limit

This problem bottoms out in **missing or mixed information**: without per-byte position numbers, shuffled chunks cannot be placed, and without holding unique missing-gap bytes, the receiver cannot tell when the next contiguous stretch is complete.

Splitting the receiver into a fixed-capacity readable holding pipe and an indexed staging reassembler solves every case within one strict memory invariant:

- **One shared memory cap:** At every instant, unread bytes waiting for the application plus unassembled out-of-order bytes waiting in staging never exceed the fixed memory capacity.
- **Four-way byte sorting:** Every arriving byte falls into one of four buckets: already delivered (discard), next needed byte (push straight to the readable holding pipe along with any newly connected waiting bytes), future byte inside remaining space (store at most one copy per slot, trimming overlaps), or past the capacity ceiling (drop immediately so staging never holds bytes that could not fit once gaps close).
- **Exact end-of-stream deferral:** Only when an unclipped final chunk fits inside the memory window does the receiver record the exact final byte index, closing the stream only after every earlier gap is filled and zero bytes remain pending. Well-designed holding pipes handle over 10 gigabits per second (well above the 0.1 gigabit per second baseline).

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Position numbering alone assumes every arriving slice is an accurate piece of one unique underlying message. If a corrupted link or attacker delivers two chunks that claim different byte values for the exact same slot number, numbering cannot tell which version is true—separate checksums or cryptographic authentication are required.

**How to disprove it:** Feed overlapping, duplicated, and out-of-order slices totaling 10 times the configured memory capacity into the staging reassembler. If unread waiting bytes plus pending unassembled bytes ever exceeds the memory cap, or if the drained output differs by a single byte from the original message, this mechanism fails.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **`ByteStream`** | Flow-controlled in-memory pipe bounded by fixed capacity that delivers bytes in exact first-in, first-out order |
| **`Reassembler`** | Out-of-order staging layer that stitches indexed substrings into the readable stream |
| **64-bit `stream index`** | Zero-based slot number uniquely identifying each byte in the message |
| **`first_unacceptable_index`** | Far memory boundary (`bytes_pushed + available_capacity`) beyond which arriving bytes are dropped |
| **Idempotent Insertion** | Receiving the same indexed byte once or many times yields the exact same stream and at most one stored copy |

- **Primary Source:** `stanford-cs144-computer-networking-concepts-research/research/deep-surveys/01-byte-stream-reassembly.md`
- **Source SHA-256:** `58fd04e34173d7885dd968e45029a59d090ecab38b90a28033b679b3946c6e3e`
- **Inspection Scope:** `complete_source_read`
