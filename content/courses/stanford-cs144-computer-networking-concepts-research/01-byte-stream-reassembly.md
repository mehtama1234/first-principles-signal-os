# Deep Survey: Byte-Stream Abstraction and Bounded Out-of-Order Reassembly

> **Core Limit:** Missing or Mixed Information  
> **Course:** `stanford-cs144-computer-networking-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a reader rebuild a long message in exact order when pieces arrive shuffled, repeated, or missing, while using only a small desk?

Give every piece a numbered slot so you can place it in exact order. Keep only one copy of each early piece on your small desk while waiting for a missing gap. Hand off pieces the moment the gap closes, and drop pieces that do not fit on the desk. This fails if two arriving pieces claim different words for the same slot, because numbering alone cannot tell which version is true.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Separated incoming data into a fixed-capacity ByteStream plus a Reassembler that indexes every byte by its 64-bit stream position, deduplicates overlapping substrings, pushes contiguous prefixes immediately, and discards bytes past the shared capacity window.

**Why that mechanism works:** Tagging every byte with a unique position lets out-of-order arrivals wait in exact slots without blocking later arrivals, while coalescing overlaps prevents duplicate bytes from consuming finite buffer memory.

**Why this hits a hard limit (Missing or Mixed Information):** Eliminates ordering loss and unbounded memory growth under packet reordering and duplication by ensuring every stored byte represents unique, unpushed information inside the receiver's memory cap.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If incoming pieces can disagree on the content of the same slot (corrupted or tampered data), positional numbering alone cannot rebuild the true message and an integrity check is required.
- **Exact break test:** Feed overlapping, duplicated, and out-of-order substrings totaling 10x the configured capacity into the Reassembler; if bytes_buffered + count_bytes_pending ever exceeds capacity or the drained ByteStream differs by a single byte from the ground-truth stream, the mechanism fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **ByteStream** | flow-controlled in-memory pipe bounded by capacity that delivers bytes in exact FIFO order |
| **Reassembler** | out-of-order sorting stage that stitches indexed substrings into the ByteStream writer |
| **stream index** | 64-bit zero-based slot number identifying each byte in the message |
| **first_unacceptable_index** | the far edge of the desk (bytes_pushed + available_capacity) beyond which bytes are dropped |
| **idempotent insertion** | receiving the same indexed byte once or many times leaves the exact same stream and at most one stored copy |

- **Original Course Title:** Deep Survey: Byte-Stream Abstraction and Bounded Out-of-Order Reassembly
- **Pinned Primary Source:** `research/deep-surveys/01-byte-stream-reassembly.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_byte_stream_reassembly.py`
