# Deep Survey: TCP Sender, Retransmission Timers, Exponential Backoff, and RTT Feedback

> **Core Limit:** Feedback and Delay  
> **Course:** `stanford-cs144-computer-networking-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? When a sender gets no reply for a mailed packet, how should it decide when to resend without flooding a slow path or stalling on a lost packet?

Set a timer for the oldest unconfirmed packet and mail another copy only when the timer runs out. Double your wait after each missed reply so you do not flood a clogged road, and send a tiny probe if the receiver reports zero room. This breaks if you measure round-trip time from a resent copy, because you cannot tell which copy triggered the reply.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Tracked all unacknowledged nonzero-length segments in an outstanding queue guarded by a single deterministic retransmission timer that doubles RTO on each consecutive timeout (when window_size > 0), resets on new ackno progress, and probes zero-size windows with a 1-byte push.

**Why that mechanism works:** Resending only the earliest unacknowledged segment on timeout guarantees eventual delivery despite silent packet drops, doubling RTO backs off load during sustained loss bursts, and zero-window probing elicits fresh receiver feedback to prevent permanent deadlock.

**Why this hits a hard limit (Feedback and Delay):** Prevents both indefinite stalling from lost packets and self-inflicted congestion storms when network feedback is delayed or missing.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If a sender updates its round-trip timer estimate using an acknowledgment for a retransmitted packet, it cannot tell whether the reply came from the original or the resend, corrupting future timeouts.
- **Exact break test:** Inject a sudden RTT spike exceeding initial_RTO followed by a burst of drops; if a sender fails to double RTO on consecutive timeouts or samples RTT from ambiguous retransmissions, spurious retransmissions surge and throughput collapses.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Automatic Repeat Request (ARQ)** | keep resending unacknowledged segments until cumulative replies confirm every byte |
| **Retransmission Timeout (RTO)** | the countdown wait before resending the oldest unconfirmed segment |
| **Exponential backoff** | doubling RTO (2^k * initial_RTO) after each consecutive timeout under a nonzero window |
| **Zero-window probe** | 1-byte segment sent when window_size is 0 so the receiver replies with updated room |
| **Karn's algorithm** | rule forbidding RTT updates from replies to retransmitted copies to avoid timing ambiguity |

- **Original Course Title:** Deep Survey: TCP Sender, Retransmission Timers, Exponential Backoff, and RTT Feedback
- **Pinned Primary Source:** `research/deep-surveys/03-tcp-sender-retransmission-and-rtt-feedback.md` (`sha256: pinned-in-course...`)
