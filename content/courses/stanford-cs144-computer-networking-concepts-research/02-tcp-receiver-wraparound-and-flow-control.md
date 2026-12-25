# Local Anchor Unwrapping and Advertised Room Track Endless Streams Inside Fixed Header Limits

> **Core Limit:** Hard Physical Boundary Law · **Course:** `stanford-cs144-computer-networking-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a receiver track an endless stream and stop a fast sender from overflowing its memory when packet numbers wrap back to zero?

Inside a single computer, numbering every byte with a 64-bit counter takes nearly 50 years to run out even at 100 gigabits per second. On the wire, however, the standard transport header gives sequence numbers only 32 bits—4 gibibytes—which wraps back to zero in roughly one-third of a second at 100 gigabits per second.

Three wire rules complicate matters further: numbers wrap modulo $2^{32}$, every new connection starts from a random 32-bit starting number (so old delayed packets from earlier connections are not confused with new ones), and the invisible start-of-stream and end-of-stream markers each consume one sequence number so they can be confirmed reliably.

To translate each compact 32-bit wire number back into the true 64-bit stream slot, the receiver picks the 64-bit count closest to its current known position (its first unassembled byte). At the same time, every reply tells the sender two numbers: the next needed wire number (left edge) and how many free bytes remain in the receiver's holding space (window width), capping how far ahead the sender may transmit.

## Why Treating Raw Wire Numbers as Absolute Positions or Ignoring Holding Room Breaks

Two shortcuts fail immediately on real connections:

- **Comparing 32-bit numbers directly:** When a 3-byte message `"cat"` starts at $2^{32} - 2$, the start marker takes $2^{32} - 2$, `'c'` takes $2^{32} - 1$, `'a'` wraps to `0`, `'t'` takes `1`, and the end marker takes `2`. Treating `0` as older than $2^{32} - 1$ throws away live data right across the wrap point.
- **Letting a fast sender transmit without an explicit room ceiling:** Without a receiver advertising its remaining free holding space—capped at 65,535 bytes in the base 16-bit header field—a fast sender floods a slow reader's memory. When one side advertises only 4 bytes of room and the other advertises 3 bytes, the start marker itself uses 1 of those 4 slots, leaving room for only 3 data bytes (`"Hel"`) and forcing 6 back-and-forth segments instead of 1 or 2 under a 1,000-byte window.

## Why Closest-Anchor Unwrapping and Left-Plus-Width Window Advertising Fix the Root Limit

This design bottoms out in a **hard physical boundary law**: fixed 32-bit sequence fields and 16-bit window fields impose strict mathematical ceilings on every packet header.

Separating three coordinate spaces—32-bit wrapping wire numbers, 64-bit absolute numbers (including start and end markers), and 64-bit data-only stream indices—solves both header limits cleanly:

- **Constant-space unwrapping:** Computing the signed 32-bit modular offset between the arriving wire number and the wrapped local anchor, then adding it to the 64-bit anchor (clamping below zero), always finds the unique closest true position—provided in-flight data stays strictly within $2^{31}$ bytes (half the 32-bit cycle) of the anchor.
- **Exact flow control without duplicate storage:** The receiver stores no separate copy of payload bytes. On every reply, it wraps `1 + bytes_pushed + (1 if closed else 0)` as the next needed position and advertises `min(available_capacity, 65535)` as open room. The sum of those two edges marks the exact byte beyond which the receiver refuses data.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** If the true gap between the receiver's anchor and an arriving packet ever reaches or exceeds half the 32-bit cycle ($2^{31}$ bytes), two different wrap laps sit equally close and unwrapping maps the packet to the wrong lap (off by $2^{32}$). Similarly, base closest-anchor unwrapping cannot reject a stale packet delayed from a previous $2^{32}$-byte lap if it lands inside the active window without extra timestamp checks, and the base 16-bit field caps single-window flight at 65,535 bytes unless window-scaling extensions are negotiated.

**How to disprove it:** Pass a 32-bit wire number whose true 64-bit offset from the receiver's anchor is $2^{31} + 100$ bytes into the unwrapper. It returns the wrong wrap lap (off by $2^{32}$), directly demonstrating the half-cycle mathematical boundary.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **`Wrap32` (`wrap` / `unwrap`)** | 32-bit modular sequence-number converter anchored to a 64-bit local checkpoint |
| **Initial Sequence Number (`ISN`)** | Random 32-bit starting number assigned to the `SYN` flag of a new stream |
| **`ackno` & `window_size`** | Left edge (next needed sequence number) and 16-bit open buffer width (`<= 65,535`) advertised to the sender |
| **`SYN` / `FIN` Sequence Consumption** | Spending one sequence number each on stream start and stream end so both are reliably acknowledged |
| **PAWS & RFC 7323 Window Scaling** | Optional extensions adding timestamps to reject stale-lap packets and scaling windows past 65,535 bytes |

- **Primary Source:** `stanford-cs144-computer-networking-concepts-research/research/deep-surveys/02-tcp-receiver-wraparound-and-flow-control.md`
- **Source SHA-256:** `b7bc3adf1b0f92fed9c1603c99a6a1b0da8e3ddef72a232bf843961050fc56a1`
- **Inspection Scope:** `complete_source_read`
