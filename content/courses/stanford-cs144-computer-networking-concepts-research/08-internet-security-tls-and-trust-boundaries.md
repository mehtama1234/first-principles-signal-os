# Unbroken Encryption Still Fails When Trusted Identity Vouchers or Open Route Signs Can Be Forged

> **Core Limit:** Wrong Score vs. Real Goal · **Course:** `stanford-cs144-computer-networking-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why can a locked web session or global internet route still be hijacked even when the math of encryption is unbroken?

Ordinary packet checksums catch accidental wire glitches, yet provide zero defense against an active attacker sitting on the network path: anyone can alter a packet and recompute a matching checksum. Stopping intentional tampering requires a shared secret session key that lets only the real sender and receiver compute an unforgeable authentication tag.

Yet sharing a secret key only protects you if you actually establish it with the real destination, not an imposter. Because you cannot meet every website in person, internet security delegates identity and path checks to outside middlemen: roughly 173 root certificate issuers trusted by browsers, browser warning rules, unauthenticated global route announcements, and vendor auto-updaters. Whenever any trusted middleman is compromised—or has commercial incentives that diverge from strict user protection—attackers intercept traffic without ever breaking the encryption math.

## Why Bloated Protocols, Weak Certificate Trust, and Unchecked Route Announcements Break

Real-world internet breaches expose four structural middleman failures:

- **Anyone of 173 trusted issuers can forge any site:** Stealing a server's public certificate does nothing because it is public; stealing a server's private key lets an attacker impersonate the site and decrypt traffic (and deleting only the session key without replacing the server's key pair fails to stop them). Worse, stealing the private key of *any single one* of roughly 173 trusted root certificate authorities lets an attacker mint a valid fake certificate for *any* website on earth. And even when sites try to pin their keys, browsers silently allow locally installed corporate root certificates to inspect traffic without a persistent warning—because breaking corporate firewalls costs browser market share.
- **Protocol bloat causes logic bugs far more often than memory bugs:** Out of 17 major transport-security and remote-login vulnerabilities audited over several years, only 3 would have been stopped by memory-safe programming languages; the rest were verification logic flaws driven by committee feature bloat.
- **Unauthenticated global route announcements divert traffic before encryption even starts:** Any network can announce a more-specific address block without proving ownership. In April 2018, an external network announced a more-specific 24-bit block overriding a cloud provider's 23-bit block hosting name servers for a cryptocurrency wallet site; routers dutifully followed longest-prefix matching, diverted users to a fake endpoint, and attackers stole \$17 million.
- **Unverified key deletion and unpatched cheap devices:** Clients have no cryptographic proof that a server truly deleted old session keys for forward secrecy, silent vendor auto-updates make the vendor itself an attack surface, and unpatched \$10 connected devices that encrypt straight to their makers block owners from auditing or firewalling their own networks.

## Why Keyed Authentication, Cryptographic Route Origin Checks, and Minimal Attack Surfaces Fix the Root Limit

These breaches bottom out in a **wrong score versus real goal** limit: padlock icons, unauthenticated route announcements, and broad root-authority lists act as weak stand-ins whose commercial or operational incentives do not match strict user security.

Closing the gap requires authenticating both the route and the channel while shrinking delegated trust:

- **Use keyed authenticated encryption and rotate compromised keys:** Replace unkeyed checksums with shared-secret authenticated encryption so on-path tampering fails verification immediately, and rotate compromised server key pairs to protect future sessions.
- **Validate route origin cryptographically:** Check border route announcements against cryptographic origin authorizations so routers reject an unauthorized 24-bit hijack overriding a legitimate 23-bit allocation.
- **Strip unnecessary protocol complexity and trust middlemen:** Minimal designs (such as a compact remote shell using only a single authenticated cipher without negotiation bloat, public-key ceremony, replay caches, or root privileges) and delegated logins that avoid storing user passwords cut out entire classes of verification bugs.

## Where This Stops Working — and How to Disprove It

**Where it stops working:** Even strong transport encryption cannot protect users when a trusted root issuer or local corporate middlebox is compromised, when unvalidated global path signs hijack unencrypted name lookups, or when bloated handshake logic contains a verification bug.

**How to disprove it:** Simulate an active on-path attacker against (a) unkeyed checksums versus shared-secret authenticated encryption, and (b) unvalidated border path sharing versus cryptographic origin filtering during a more-specific 24-bit hijack. If unkeyed checksums blocked tampering, if a compromised root issuer failed to impersonate a site, or if unvalidated path sharing blocked the 24-bit hijack, this explanation would be proved wrong.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| **`MAC` / `AEAD` Cipher (e.g., `AES-OCB`)** | Keyed authenticated encryption tying integrity to a shared secret so on-path attackers cannot forge tags |
| **Certification Authority (`CA`) & `TLS`** | One of ~173 outside voucher issuers browsers trust to bind website names to public keys during `TLS` handshakes |
| **Perfect Forward Secrecy (`PFS`)** | Deleting old session keys so stealing a server's later private key cannot decrypt past recorded traffic |
| **`BGP` Prefix Hijack & `RPKI` `ROA`** | Diverting traffic via a rogue more-specific `/24` announcement versus checking cryptographic origin ownership |
| **Trust Boundary & Attack Surface (Mosh vs. `TLS`/`SSH`)** | Every delegated middleman, bloated feature, or silent auto-updater whose failure bypasses the user's lock |

- **Primary Source:** `stanford-cs144-computer-networking-concepts-research/research/deep-surveys/08-internet-security-tls-and-trust-boundaries.md`
- **Source SHA-256:** `ee7d5e1eef3cb8839b3e91ea2ffcf1cf878e4a01dac119e9c915bc21b8926c8d`
- **Inspection Scope:** `complete_source_read`
