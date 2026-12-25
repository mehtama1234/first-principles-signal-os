# Deep Survey: TCP Receiver, 32-Bit Sequence Wraparound, and Flow Control

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `stanford-cs144-computer-networking-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can a receiver track an endless stream of packages and stop a fast sender from overflowing its shelf when ticket numbers wrap back to zero?

Match each short ticket number to the full count closest to your current anchor position. Tell the sender both your next needed ticket and how much open room remains on your shelf, setting the far edge they may send. This breaks if packages in transit ever spread across half a full ticket loop, because two different laps look equally close to your anchor.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Mapped 64-bit absolute byte positions to 32-bit wrapping sequence numbers anchored at a random Initial Sequence Number (with SYN and FIN each occupying one sequence number) and paired each receiver acknowledgment with a 16-bit window_size advertisement.

**Why that mechanism works:** Using the receiver's first unassembled byte as a local checkpoint resolves 32-bit wraparound in constant space, while advertising ackno and window_size restricts the sender to the exact byte range the receiver's buffer can currently hold.

**Why this hits a hard limit (Hard Physical Boundary Law):** Satisfies fixed 32-bit sequence and 16-bit window header width limits while still carrying arbitrarily long streams without overflowing receiver memory.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If the distance between the receiver's anchor and an arriving packet exceeds half of the 32-bit wrap cycle (2^31 bytes), the closest-match rule maps the packet to the wrong lap.
- **Exact break test:** Unwrap a 32-bit sequence number whose true absolute offset from the checkpoint is 2^31 + 100 bytes; the unwrapper returns the wrong wrap epoch (off by 2^32), proving the half-cycle boundary limit.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Wrap32** | 32-bit modular sequence-number wrapper type that converts to and from 64-bit absolute sequence numbers |
| **Initial Sequence Number (ISN)** | random 32-bit starting ticket number assigned to the SYN flag of a stream |
| **ackno** | left edge of the receiver window marking the next sequence number needed for reassembly |
| **window_size** | 16-bit count of open buffer room beyond ackno (capped at UINT16_MAX = 65,535) |
| **SYN / FIN sequence consumption** | allocating one ticket number each to stream start and stream end so both are reliably acknowledged |

- **Original Course Title:** Deep Survey: TCP Receiver, 32-Bit Sequence Wraparound, and Flow Control
- **Pinned Primary Source:** `research/deep-surveys/02-tcp-receiver-wraparound-and-flow-control.md` (`sha256: pinned-in-course...`)
