# Deep Survey 07: IP Routing, Longest-Prefix Match, and the BGP Internet

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `stanford-cs144-computer-networking-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How can thousands of separate networks steer packets across the globe without storing every address or obeying one central boss?

Each router groups addresses into short prefix rules and always picks the most specific rule that matches, dropping any packet that stays in a loop too long. Between independent networks, border routers share full paths and filter them by who will pay whom. That works until competing business rules hide a shorter path or a broken link sends bad distance rumors.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Routers combine hierarchical Longest-Prefix Match (LPM) forwarding and TTL hop limits in the data plane with policy-filtered path-vector advertisements (BGP) across Autonomous Systems in the control plane.

**Why that mechanism works:** Aggregating addresses into prefixes lets routers summarize millions of hosts in one rule while still overriding exceptions with longer prefixes, and advertising full AS paths lets each network detect loops and enforce customer-provider-peer export filters locally.

**Why this hits a hard limit (Hard Physical Boundary Law):** It addresses the boundary_constraint limit because no router can hold flat routes for all four billion IPv4 addresses and no single authority controls all Autonomous Systems, so every packet and route must respect finite table boundaries, TTL limits, and commercial AS borders.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Feed a router overlapping /0, /16, and /24 prefixes plus a packet with TTL=1: if the router picks the shorter /16 rule over /24, forwards the TTL=1 packet instead of dropping it, or if naive distance-vector avoids count-to-infinity on a link cut without split-horizon or full path vectors, this explanation is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Longest-Prefix Match (LPM)** | picking the most specific matching address rule out of overlapping prefix entries |
| **Time-to-Live (TTL)** | the hop counter decremented at each router that kills packets trapped in a loop |
| **Autonomous System (AS)** | an independently managed network behind its own administrative border |
| **Border Gateway Protocol (BGP) Path-Vector** | sharing the full list of traversed networks across borders to enforce pay policies and stop loops |
| **Transit vs. Settlement-Free Peering** | paying a provider for full reachability versus swapping customer routes for free between peers |

- **Original Course Title:** Deep Survey 07: IP Routing, Longest-Prefix Match, and the BGP Internet
- **Pinned Primary Source:** `research/deep-surveys/07-ip-routing-lpm-and-bgp-internet.md` (`sha256: pinned-in-course...`)
