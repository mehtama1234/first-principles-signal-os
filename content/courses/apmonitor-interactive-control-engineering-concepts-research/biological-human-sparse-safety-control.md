# Deep Survey: Biological Systems & Human Performance — Variable Subjects, Asymmetric Risk & One-Sided Actuation

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `apmonitor-interactive-control-engineering-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can an insulin pump tuned like a standard thermostat crash blood sugar dangerously low after a meal?

An insulin pump is one-way: it can only push blood sugar down, and each dose keeps working while you wait. Chasing a meal spike too hard makes doses stack up and crash blood sugar dangerously low, where harm is much worse. Because each person reacts differently, safe loops start gently, count pending doses, and guard the low floor.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Medical live feedback controllers combine asymmetric risk penalties (heavy penalty on hypoglycemia), pending-dose (insulin-on-board) accounting, and online feedback adaptation from population priors.

**Why that mechanism works:** Counting already-infused drug still absorbing prevents dose stacking, while asymmetric low-side weighting and patient feedback avoid fatal lows despite 2x-3x person-to-person sensitivity spread.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Protects living patients against the sample_support gap at startup (unknown individual physiology) under one-sided actuation and delayed absorption.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** If a symmetric PID without insulin-on-board accounting avoids post-meal hypoglycemia across a 2x more insulin-sensitive patient as cleanly as an asymmetric IOB-aware controller, this explanation fails.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Insulin-on-Board (IOB)** | tracking how much already-infused dose is still absorbing so fresh doses do not stack |
| **One-Sided Actuation** | a pump that can only push glucose down and stops at zero with no reverse gear |
| **Asymmetric Clinical Risk Cost** | penalizing dangerous low sugar far more heavily than equally sized high sugar |
| **Population PK/PD Model Mismatch** | the 2x-3x gap between an average textbook patient and the real person connected to the pump |

- **Original Course Title:** Deep Survey: Biological Systems & Human Performance — Variable Subjects, Asymmetric Risk & One-Sided Actuation
- **Pinned Primary Source:** `research/deep-surveys/biological-human-sparse-safety-control.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab15_biological_human_sparse_safety_control.py`
