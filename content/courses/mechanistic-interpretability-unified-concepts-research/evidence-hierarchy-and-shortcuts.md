# Evidence Hierarchy and Shortcut Learning in Mechanistic Interpretability

> **Core Limit:** Missing or Mixed Information  
> **Course:** `mechanistic-interpretability-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why can two models give the exact same right answers on a practice test while one falls apart in a new place?

A test score only shows what a system guessed, not which clue it used. One system may read the real cause while another uses a hidden shortcut that happens to match in the same room. Making a deliberate change to an inner step is the only proof that the system truly relies on that clue. This answer changes when the shortcut cue stays locked to the true label in every future setting, which rarely holds in real life.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Moving from output-only accuracy checks and passive decoding probes up a five-rung evidence ladder to controlled internal interventions measured with linear score gaps on minimal single-word prompt pairs.

**Why that mechanism works:** Comparing two normal prompts that differ by one word isolates the exact internal signal carrying the decision, and swapping that internal value directly separates cues the model actually reads from cues that merely sit alongside the answer.

**Why this hits a hard limit (Missing or Mixed Information):** Output scores and passive probes cannot reveal whether a model depends on genuine evidence or a brittle background cue, leaving an information blind spot that breaks when the environment shifts.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** If a spurious cue remained permanently tied to the true label across every future deployment environment, behavioral test scores alone would stay high, though the system would still fail the moment that background correlation breaks.
- **Exact break test:** If swapping an internal activation claimed to carry the genuine signal leaves the model's output unchanged across minimal prompt pairs while swapping an unrelated background marker flips the answer, the genuine-mechanism claim is disproven.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Shortcut Learning** | relying on an easy background shortcut cue that breaks in a new setting |
| **Hierarchy of Evidence** | five-step ladder from watching test answers up to proof by internal change |
| **Linear Probe** | a small reader checking whether a clue can be read out, without proving the model uses it |
| **Indirect Object Identification (IOI)** | a sentence test where changing one repeated name flips which person receives the object |
| **Logit Difference (LD)** | the raw gap between two answer scores before probability squashing hides large shifts |

- **Original Course Title:** Evidence Hierarchy and Shortcut Learning in Mechanistic Interpretability
- **Pinned Primary Source:** `research/deep-surveys/evidence-hierarchy-and-shortcuts.md` (`sha256: pinned-in-course...`)
- **Verification Lab:** `labs/lab01_evidence_hierarchy_and_shortcuts.py`
