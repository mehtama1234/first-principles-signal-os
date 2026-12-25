# First-Principles Signal OS: Every Claim Checked, Nothing Published Without a Person

> **Core Limit:** Wrong Score vs. Real Goal (`incentive_or_proxy_gap`) & Missing or Mixed Information (`information`)  
> **Scope:** Canonical plain-language source for the 6-page overview site (`apps/web/public/guide/`). Every count below matches the live `static-bundle.json` and `content/` corpus.

---

## Why Does Unchecked AI Writing Fail When Real Hardware or Decisions Depend on It?

Most software summaries sound smooth even when they invent numbers, hide boundary errors, or repeat marketing slogans. When an engineer, founder, or plant manager relies on an unchecked claim to cool servers, route aircraft, or tune a factory line, a small silent slip breaks real equipment.

First-Principles Signal OS flips that default:
- **Every guide starts from a real physical or data failure** written in plain everyday words anyone without technical background can follow.
- **Every number is tested by a repeatable two-second check** (`176` reproducible labs across `42` courses and `9` core white papers).
- **No claim is marked verified until a human signs off** (`0` of `183` ideas are marked human-approved by default, enforced by a hard database rule).

---

## Why Six Clear Steps and One Strict Safety Rule Keep Claims Honest

1. **Collect primary notes:** Pulls verified source paths and file fingerprints across `42` course and research collections (`480` plain guides and `161` handcrafted course writeups).
2. **Store with a hard lock:** Keeps every idea in a structured record whose own rule refuses to mark any claim approved unless a person explicitly accepts it.
3. **Match your problem to a root limit:** Finds the core physical or data limit behind a question, pulls the top `4` matching tested ideas, and names the hard tradeoff you cannot avoid.
4. **Run a live break test:** Runs hash-checked Python checks with a `10`-second cap and lets you sweep parameters right up to the breaking point.
5. **Human sign-off gate (the single focus):** Only a human Accept verdict flips a claim from draft to verified. Nothing in the software can bypass it.
6. **Publish one clean bundle:** Exports all `177` handcrafted Markdown files, `42` courses, `9` white papers, and both slide decks (`16`-slide industry keynote and `10`-slide technical deck) into static pages anyone can read offline or online.

---

## Where Does This System Stop Working — and How Could You Disprove It?

- **When the safeguard fails:** A human sign-off gate only protects quality if reviewers actually inspect the break test and primary source instead of rubber-stamping drafts. If an external course collection is not mounted locally, live reseeding cannot re-read raw files and must rely on the exported static bundle.
- **Exact break test:** Run `make check` (`9/9` API tests, `verify_e2e.py`, and `audit_markdown_corpus.py`). If the database allows any claim to be marked approved while still in draft, or if any handcrafted Markdown file contains unanchored jargon or clichés before `## Formal Names`, the test fails immediately.

---

## Formal Names & Verified Sources

| Plain Phrase Used Above | Formal Engineering or Repository Term |
| :--- | :--- |
| **Hard database lock** | SQLite `CHECK (claims_allowed = 0 OR review_status = 'verified')` constraint (`services/api/app/db.py:66`) |
| **Plain guides** | Validated 5-Rung Why-Ladder + 3-Layer Mental-Model-Lab (MML) packets (`480` across `42` courses) |
| **Live break test** | Sandboxed deterministic Python benchmark runner (`services/api/app/sandbox.py`, `10 s` cap) |
| **Static web bundle** | Pre-exported `apps/web/public/static-bundle.json` + `42` lazy `courses/*.json` files |

- **Verified Live Counts (Dec 2026):** `42` courses · `480` plain guides · `161` handcrafted course writeups · `9` flagship white papers · `5` landscape & IP briefs · `1` canonical 16-slide keynote `.md` · `1` landing overview `.md` (`177` total handcrafted `.md` files) · `176` labs · `183` tested ideas · `0` human-approved claims.
