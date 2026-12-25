# Deep Survey: Mining, Mineral Processing & Metals Under Variable Ore and Sparse Assays

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does this matter? How do you keep a blast furnace steady when coal acts in an hour, coke takes five hours, and ore changes every shift?

A quick fuel line catches sudden ore swings right away, but it soon hits its stop and runs out of room. A slow helper loop adjusts the five-hour fuel so the quick line stays near the middle of its range. When ore grade starts to shift, rare lab checks must update a balance model so the plan stays grounded.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Plants pair a fast, limited actuator with a slow, wide-range actuator in a mid-ranging control structure, and fuse sparse assays with physics balances and belt-speed-adapted delays.

**Why that mechanism works:** The slow actuator steadily returns the fast actuator to mid-range, preserving bidirectional headroom for the next sudden ore shift without waiting five hours for slow burden travel.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Overcomes the sample_support shortage from rare cast dips and shifting ore grades while preventing fast-actuator saturation.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a blast furnace using only fast coal injection without slow coke mid-ranging avoids saturating its coal limit under a sustained ore-grade shift, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Mid-Ranging (Habituating) Control** | using a slow wide actuator to keep a fast narrow actuator centered with plenty of room |
| **Speed-Dependent Transport Delay** | pipe or conveyor travel time that shrinks as belt speed rises |
| **Multi-Rate Assay Fusion** | anchoring continuous indirect sensors to rare lab or cast measurements |
| **SAG Mill Impact-Zone Inference** | estimating hidden ore charge inside a tumbling mill from power, pressure, and sound |

- **Original Course Title:** Deep Survey: Mining, Mineral Processing & Metals Under Variable Ore and Sparse Assays
- **Pinned Primary Source:** `research/deep-surveys/mining-metals-sparse-assay-control.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab11_mining_metals_sparse_assay_control.py`
