# Temporary Expiring Lookups and Rate-Limited Broadcasts Bridge Global Addresses to Local Network Cards

> **Core Limit:** Missing or Mixed Information · **Course:** `stanford-cs144-computer-networking-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does a computer have to broadcast once to find a neighbor's local hardware card—and why must it forget that answer after thirty seconds?

Every computer and router sits between two completely separate addressing worlds. Global network packets carry a 32-bit worldwide destination address that stays fixed across many hops. Local link frames carry a 48-bit hardware card address that travels only **one single hop** across a local wire.

A global address is assigned hierarchically for worldwide path-finding and carries zero bits telling you which physical network card currently owns that address on your local wire. Even worse, when sending a packet to a far-away web server, the local link interface does not care about the final web server's address—it cares *only* about the **next-hop neighbor** (such as the local default router) that will carry the packet one hop further. That is why, on a cold machine visiting a website, the very first packets on the wire are a local broadcast asking for the first-hop router's hardware address and its reply—before name lookups or web requests can even leave the local cable.

## Why Broadcasting Every Packet or Caching Mappings Forever Breaks

Two naive designs break on real local networks:

- **Broadcasting a lookup for every outbound packet:** If a burst of 10 packets arrives for an unknown neighbor within 1 second and the interface broadcasts 10 separate queries, traffic bursts instantly turn into local broadcast storms and waste round trips on every packet.
- **Saving learned address pairs permanently:** Local addresses are not permanent. Network cards get replaced, and local address leases get reassigned to different machines. A permanent table keeps sending frames to a dead or wrong hardware card, silently blackholing traffic until someone restarts the machine.

## Why Thirty-Second Expiring Tables, Five-Second Broadcast Limits, and Passive Learning Fix the Root Limit

This bridge bottoms out in **missing or mixed information**: the interface lacks the local 48-bit hardware address for a known 32-bit next-hop address, and any learned mapping can grow stale over time.

Four concrete rules in the network interface state machine resolve that missing information cleanly:

- **Cache hits ship immediately; misses queue and rate-limit broadcasts:** If the neighbor's hardware address is in the local table and unexpired, wrap the packet in a local link frame and send it at once. On a miss, hold the packet in a waiting queue and broadcast a local query *only if* no query for that same next-hop address was sent in the last **5 seconds**—preventing bursty traffic from flooding the wire.
- **Learn from both requests and replies, then flush the queue:** Whenever a valid lookup frame arrives—whether a reply *or* an incoming request from another host—record the sender's address pair for **30 seconds** and immediately send all queued packets waiting for that neighbor. Passive learning lets the first-hop router learn a client's hardware address directly from the client's request, cutting out a second round trip.
- **Expire stale entries as soft state:** Every tick evicts cached entries older than **30 seconds** and drops unresolvable queued packets past the **5-second** retry window, so hardware swaps or restarts heal automatically without breaking correctness.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Local broadcast lookups only work inside a single local wire segment and carry no cryptographic authentication—meaning a malicious machine on the same local network can send forged replies and poison the table with its own hardware address.

**How to disprove it:** Send a burst of 10 packets to an unknown next-hop address within 1 second. If the interface sends 10 broadcasts instead of 1, fails to flush all 10 queued packets the instant the reply arrives, or keeps delivering frames to a stale hardware address after 30 seconds without asking again, this mechanism fails.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **`NetworkInterface`** | Bridge sitting under both host stacks and router ports that wraps IP datagrams into single-hop Ethernet frames |
| **Address Resolution Protocol (`ARP`)** | Local broadcast-and-reply protocol mapping a 32-bit next-hop IP address to a 48-bit Ethernet MAC address |
| **Soft State (30-second TTL)** | Expiring cache entries that rebuild themselves automatically after hardware swaps or restarts |
| **5-Second ARP Rate Limit** | Per-IP cooldown preventing a burst of outbound packets from flooding the local wire with duplicate broadcasts |
| **Next-Hop IP vs. Ultimate Destination IP** | Local one-hop router address resolved by `ARP` versus final remote recipient inside the IP header |

- **Primary Source:** `stanford-cs144-computer-networking-concepts-research/research/deep-surveys/06-arp-link-layer-and-network-interface.md`
- **Source SHA-256:** `2c721cbf93337eb64f1628be5bce7bddfc327571b1f28cdca9d47ca705876967`
- **Inspection Scope:** `complete_source_read`
