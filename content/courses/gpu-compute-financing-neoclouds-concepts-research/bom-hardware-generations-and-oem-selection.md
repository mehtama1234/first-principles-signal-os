# Reading the BOM, Ampere-to-Blackwell Economics, and OEM/ODM Supply Chains

> **Core Limit:** Hard Physical Boundary Law  
> **Course:** `gpu-compute-financing-neoclouds-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can two server rooms holding the exact same number of chips have very different purchase prices and resale values?

Raw chip count hides the supporting parts, fast data pipes, and heat removal needed to run real work. Overpaying on parts or picking a maker without a transferable warranty shrinks the pool of future buyers. The answer changes only when every part matches standard, widely hosted gear.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Credit teams stopped underwriting loans by headline AI chips count alone and began auditing line-item Bills of Materials (BOMs), interconnect tiers, cooling form factors, and OEM warranty transferability.

**Why that mechanism works:** Verifying exact component pricing, networking fabric, thermal requirements, and OEM support rights prevents day-one loan overpayment and measures how many secondary buyers can physically host the servers.

**Why this hits a hard limit (Hard Physical Boundary Law):** Memory bandwidth, interconnect speed, and liquid-cooling envelopes set hard physical limits on usable speed and facility compatibility, directly bounding what a used cluster can fetch upon liquidation.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare secondary-market liquidation prices and time-to-sell for identical AI chips counts across Tier-1 OEM standard air-cooled nodes versus custom liquid-cooled or non-transferable-warranty builds; if resale prices and liquidation speeds match, the BOM-boundary claim is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Bill of Materials (BOM) Audit** | line-by-line inspection of all supporting parts, networking, and markups beyond raw chip count |
| **Memory & Interconnect Roofline (HBM / NVLink / InfiniBand)** | the data pipes that determine actual computing speed rather than peak advertised numbers |
| **OEM Warranty Transferability & Thermal Envelope** | whether a second-hand buyer can legally service and physically cool the used racks |

- **Original Course Title:** Reading the BOM, Ampere-to-Blackwell Economics, and OEM/ODM Supply Chains
- **Pinned Primary Source:** `research/deep-surveys/bom-hardware-generations-and-oem-selection.md` (`sha256: pinned-in-course...`)
