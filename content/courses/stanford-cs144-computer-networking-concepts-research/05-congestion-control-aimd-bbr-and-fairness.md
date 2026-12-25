# Polite Senders Share a Crowded Link Through Equal Steps and Half-Cuts Until One Sender Refuses to Back Off

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `stanford-cs144-computer-networking-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can independent senders share a narrow network wire without a central traffic controller, and what breaks when one sender cheats?

Protecting the receiver's memory is not enough to protect the network in between. If a receiver advertises a huge free holding space, a fast sender can pour packets onto the wire faster than a narrow intermediate router can drain them. Router queues overflow, packets drop, senders resend the exact same bytes over and over, and useful delivery collapses while aggressive flows starve polite ones.

No sending computer knows the narrowest wire's speed, the queue-free round-trip time, or how many other senders are sharing that exact link. Instead, each sender keeps a self-imposed flight cap—how many unconfirmed bytes it allows in the network at once—and obeys whichever is smaller: the receiver's open room or its own flight cap.

Because a new byte only leaves when an earlier byte is confirmed, the flight cap naturally paces transmissions to the narrowest link's returning confirmations. Starting at 3 segments, the sender doubles its cap each round trip until the first drop, then enters a steady sharing rule: add 1 segment per round trip while packets arrive cleanly, and cut the cap in half whenever a drop signals crowding.

## Why Fixed Sending Rates, Multiplicative Growth, and Unenforced Shared Queues Break

Three shortcuts fail on shared network links:

- **Fixed open-loop sending rates:** Even a 1% rate overestimate causes router queues to grow without bound, while a slight underestimate leaves the wire underused.
- **Doubling on success and halving on loss:** Multiplying both up and down preserves the exact ratio between a big flow and a small flow, so an uneven 80/20 split never moves toward equal shares.
- **Relying on voluntary politeness on a single shared queue:** Because ordinary first-in-first-out routers do not separate flows, packet loss is both a noisy signal (wireless noise drops packets even when no queue is full, and queue-overflow drops only appear *after* the holding space is already packed) and purely voluntary. An uncooperative sender that ignores drops grabs the capacity released every time polite senders cut their caps in half. Even with full knowledge on a two-link path (link speeds 20 and 10, or 6 and 6), maximizing total delivery volume gives `(20, 10, 0)` and starves the two-hop flow completely, whereas fair allocations trade total volume for balance—`(15, 5, 5)` for helping the worst-off flow or `(16, 6, 4)` for proportional balance.

## Why Additive Increase Paired with Multiplicative Decrease—and Per-Flow Router Isolation—Fixes the Root Limit

This problem bottoms out in a **wrong score versus real goal** limit: senders cannot read router queues directly, so they rely on packet drops as an indirect stand-in and on voluntary mutual restraint unless routers isolate flows.

Two mechanisms restore balance:

- **Equal additions plus half-cuts shrink the gap every cycle:** When two polite senders share a narrow link, adding 1 segment per round trip moves both upward by the exact same amount, while halving on loss cuts more bytes from the larger flow than from the smaller flow. Every congestion cycle shrinks the gap between them toward an even 50/50 split without needing to know the link rate or flow count. On a 5-megabit-per-second link with a 100-millisecond round trip (62.5 kilobytes in flight for one flow, or `62.5 / N` kilobytes for `N` flows), newer rate-and-delay designs try to hover right near that zero-queue point rather than filling the holding space to overflow.
- **Per-flow router queues enforce fairness even against uncooperative senders:** When a router maintains separate fair queues per flow, steady-state shares lock cleanly onto fair limits (such as 15, 5, and 5 megabits per second) even if senders ignore loss completely.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Equal-step-up, half-cut-down sharing relies on synchronized drops at a shared narrow link, voluntary compliance on unisolated queues, and drops caused by crowding rather than random wireless bit errors. Rate-and-delay schemes also struggle when sharing queues with aggressive loss-driven flows.

**How to disprove it:** Run two flows across a shared first-in-first-out narrow link. If replacing equal-step increase with multiplicative increase still drove an uneven 80/20 split toward equal shares (fairness score near 1.0), or if an uncooperative sender that refuses to halve on loss failed to starve a polite peer on a shared queue, this explanation would be proved wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **Congestion Window (`cwnd`)** | Sender's self-imposed cap on unacknowledged bytes in flight, self-clocked by returning acknowledgments |
| **AIMD (Additive Increase, Multiplicative Decrease)** | Adding 1 segment per RTT and halving `cwnd` on loss so competing flows settle to equal shares |
| **Bandwidth-Delay Product (`BDP`)** | Exact bytes in flight (`5 Mbit/s × 100 ms = 62.5 KB`) keeping the link full with zero standing queue |
| **Jain's Fairness Index & Max-Min / Proportional Fairness** | Metrics and rules dividing multi-link capacity between single-hop and multi-hop flows without starvation |
| **BBR & Per-Flow Fair Queueing** | Rate/delay probing toward BDP and router-level queue isolation that blocks uncooperative flows from cheating |

- **Primary Source:** `stanford-cs144-computer-networking-concepts-research/research/deep-surveys/05-congestion-control-aimd-bbr-and-fairness.md`
- **Source SHA-256:** `ef77852fcfaaaa5a1279bf5f1706eae1a7560a4b887cf92215fd6501c18217d5`
- **Inspection Scope:** `complete_source_read`
