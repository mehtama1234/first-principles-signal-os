# Deep Survey 08: Internet Security, TLS, and Trust Boundaries

> **Core Limit:** Wrong Score vs. Real Goal  
> **Course:** `stanford-cs144-computer-networking-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can an encrypted web session or global route still be hijacked even when the math of encryption is unbroken?

A lock protects your message only when you share a secret key with the real receiver, not an imposter. Because you cannot meet every website in person, you trust outside voucher issuers and open route signs. If any trusted issuer signs a fake voucher or a rogue network announces a shorter detour, an attacker can intercept traffic without breaking the lock.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Internet security layers authenticated encryption (MAC/AEAD with shared session keys) and CA-signed certificates (TLS) over unauthenticated IP/BGP routing, while operational defenses add RPKI route origin validation and minimal-surface protocols like Mosh.

**Why that mechanism works:** A shared secret key prevents an on-path attacker from forging valid MAC tags (unlike plain checksums that anyone can recompute), and cryptographic origin validation rejects unauthorized more-specific BGP prefix announcements before routers divert traffic.

**Why this hits a hard limit (Wrong Score vs. Real Goal):** It exposes the incentive_or_proxy_gap limit because users delegate identity and routing trust to proxies—173 root CAs, browser warning UIs, unauthenticated BGP neighbors, and vendor auto-updaters—whose commercial incentives often diverge from strict user security.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Simulate an on-path attacker against plaintext checksums vs. AEAD-authenticated TLS and against unauthenticated BGP vs. RPKI ROA filtering: if checksums blocked tampering, or if a compromised CA failed to impersonate a site, or if unvalidated BGP blocked a more-specific /24 hijack, this explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **MAC / AEAD Cipher** | a keyed lock that binds integrity to a shared secret so attackers cannot forge tags |
| **Certification Authority (CA)** | one of roughly 173 outside voucher issuers that browsers trust to vouch for site keys |
| **Forward Secrecy (PFS)** | deleting old session keys after time u so stealing a later key cannot enable past messages |
| **BGP Prefix Hijack & RPKI ROA** | diverting traffic with a fake more-specific detour versus checking cryptographic route ownership |
| **Trust Boundary / Attack Surface** | every middleman, feature, or silent updater whose failure can bypass the user's lock |

- **Original Course Title:** Deep Survey 08: Internet Security, TLS, and Trust Boundaries
- **Pinned Primary Source:** `research/deep-surveys/08-internet-security-tls-and-trust-boundaries.md` (`sha256: pinned-in-course...`)
