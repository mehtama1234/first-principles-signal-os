# Loan Defaults, Bankruptcy Automatic Stay, and Lender Recovery Mechanics

> **Core Limit:** Feedback and Delay  
> **Course:** `gpu-compute-financing-neoclouds-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does a first legal claim on expensive hardware often recover far less cash than expected when a borrower fails?

When a borrower enters court protection, a legal freeze blocks the lender from taking the machines right away. During that long wait, newer gear causes rapid value decay while hosting and removal bills pile up. The answer changes only if the lender can remove and resell the hardware quickly.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Lenders moved from assuming instant day-one repossession to underwriting realistic Chapter 11 automatic-stay timelines, colocation cure costs, and physical de-installation drag.

**Why that mechanism works:** Modeling the 6-18 month legal freeze and remarketing delay alongside monthly hardware depreciation reveals true net liquidation recovery instead of inflated day-one collateral value.

**Why this hits a hard limit (Feedback and Delay):** Legal enforcement delay acts as a destructive multiplier on rapidly depreciating collateral: every month trapped in bankruptcy erodes secondary-market value while courts compensate only for proven decline, not delay.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Audit historical compute-equipment bankruptcies (such as Core Scientific's ~15-month Chapter 11); if lenders routinely repossess and liquidate AI chips clusters within 30 days of default at >85% of day-one value, the delay-destruction claim is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Automatic Stay (11 U.S.C. § 362)** | the instant legal freeze stopping lenders from touching hardware after bankruptcy filing |
| **Adequate Protection** | court-ordered payments that cover proven collateral value decay, not the cost of waiting |
| **Colocation Cure & Remarketing Friction** | the cash and time required to remove the cage, unrack, test, and resell hardware |

- **Original Course Title:** Loan Defaults, Bankruptcy Automatic Stay, and Lender Recovery Mechanics
- **Pinned Primary Source:** `research/deep-surveys/default-recovery-and-bankruptcy-stay.md` (`sha256: pinned-in-course...`)
