# Deep Survey 05: Congestion Control, AIMD, Rate/Delay Probing, and Fairness

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `stanford-cs144-computer-networking-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can independent senders share a narrow data pipe without a central traffic cop, and what breaks when one sender refuses to slow down?

Each sender tests the shared pipe by raising its pace slowly and cutting it in half at the first drop. Because every polite sender adds one small step and cuts by half, their shares move toward an even split. This balance breaks if one sender decides to cheat and ignores drops, or if the pipe drops messages from noise instead of crowding.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Senders enforce a second self-clocked congestion window (cwnd) alongside the receiver window, growing linearly by one segment per round trip (additive increase) and halving on inferred packet loss (multiplicative decrease) after an initial slow-start phase.

**Why that mechanism works:** Adding a fixed step moves both flows up equally while halving shrinks the larger flow's window by more bytes than the smaller flow's, narrowing their absolute gap on every congestion cycle without requiring senders to know the link rate or flow count.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It addresses the incentive_or_proxy_gap limit because end hosts cannot directly observe router queues or other flows; they must rely on packet loss as a noisy proxy and on voluntary mutual compliance unless routers enforce per-flow queueing.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Run two flows through a shared FIFO bottleneck: if replacing AIMD with multiplicative increase and multiplicative decrease (MIMD) still drove an unequal 80/20 split to Jain fairness near 1.0, or if an uncooperative non-backing-off flow failed to starve an AIMD peer, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Congestion Window (cwnd)** | the sender's self-imposed cap on how many unacknowledged bytes stay in flight |
| **Bandwidth-Delay Product (BDP)** | the exact amount of data needed to keep the pipe full with an empty waiting queue |
| **AIMD (Additive Increase, Multiplicative Decrease)** | raising the pace by one fixed step per round trip and cutting it in half on a drop |
| **Jain's Fairness Index** | a score from 0 to 1 showing how evenly competing flows divide the shared pipe |
| **Max-Min vs. Proportional Fairness** | different rules for dividing a multi-link pie between single-hop and multi-hop flows |

- **Original Course Title:** Deep Survey 05: Congestion Control, AIMD, Rate/Delay Probing, and Fairness
- **Pinned Primary Source:** `research/deep-surveys/05-congestion-control-aimd-bbr-and-fairness.md` (`sha256: pinned-in-course...`)
