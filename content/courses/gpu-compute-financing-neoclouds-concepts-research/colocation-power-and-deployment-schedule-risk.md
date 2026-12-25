# Colocation Contracts, Power Delivery, and Deployment Schedule Risk

> **Core Limit:** Waiting and Moving Data  
> **Course:** `gpu-compute-financing-neoclouds-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can waiting on building power or cooling break a fully funded server project before customers ever log in?

A server owner sits in a third-party building as a guest without normal tenant rights, waiting in a strict line for power and cooling. Every week of delay burns loan interest while earning nothing. The answer changes only if the schedule buffer beats the buyer cancellation cutoff.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Underwriters stopped treating colocation space as a fungible utility lease and began auditing license-vs-lease terms, power commissioning schedules, and tri-party lender access agreements.

**Why that mechanism works:** Mapping serial deployment steps (substation power, liquid cooling, server delivery, cabling, burn-in) alongside colocation license terms exposes exact failure dates before capital is drawn.

**Why this hits a hard limit (Waiting and Moving Data):** Serial physical waiting times cannot be compressed after equipment ships: a 60-day power or cooling delay pushes revenue past debt-service dates and can trigger penalty-free customer cancellation.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare funded AI cluster projects with utility substation delays exceeding offtake cure windows against on-time deployments; if delayed projects never lose customer contracts or accrue negative carry, the serial-schedule claim is falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Colocation Services License (vs Real-Property Lease)** | the guest pass that lets the building enter or move racks without tenant eviction protections |
| **Ready-for-Service (RFS) Critical Path** | the strict serial line of power, cooling, and testing steps before billing starts |
| **Tri-Party Lender Access / Step-In Agreement** | the contract letting lenders keep power on and enter the cage if the reusable mapping rules defaults |

- **Original Course Title:** Colocation Contracts, Power Delivery, and Deployment Schedule Risk
- **Pinned Primary Source:** `research/deep-surveys/colocation-power-and-deployment-schedule-risk.md` (`sha256: pinned-in-course...`)
