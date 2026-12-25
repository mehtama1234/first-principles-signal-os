window.P={
  "slug": "fps",
  "name": "First-Principles Signal OS",
  "brand": "FIRST-PRINCIPLES SIGNAL OS",
  "repo": "first-principles-signal-os",
  "dwg": "FPS",
  "eyebrow": "Plain-Language Knowledge Atlas · Dec 2026",
  "h1": ["Every claim checked,", "nothing published without a person."],
  "lead": "Turns 42 course and research collections into 177 handcrafted plain-language guides, tests every rule with live Python break-checks, and refuses to mark any claim approved until a person reviews it.",
  "heroFacts": ["C04", "C05", "C11"],
  "figCap": "Six clear stages on one sheet, from primary notes to the static web guide. Hatched: external raw course folders not shipped inside this single repo.",
  "fig2Cap": "Exploded view: the human sign-off gate lifted off its bed to show it sits between break-testing and publishing.",
  "rustNote": "the human sign-off gate, the only place a claim can be marked approved.",
  "inside": ["Six clear steps,", "one strict safety rule."],
  "howH": ["Collect, match, break-test,", "then a person decides."],
  "howLead": "Every step below maps straight to the live code and handcrafted Markdown files in content/. The database itself blocks any claim from going live unless a human accepts it.",
  "evLead": "Every number below comes straight from a live file and line in this repository. Nothing is guessed or rounded up.",
  "stages": [
    {"name": "Primary notes", "short": "content/ · 177 .md", "role": "Handcrafted first-principles guides, 9 white papers, 5 landscape & IP briefs, and 161 course writeups written in plain everyday words.", "path": "content/", "h": 40},
    {"name": "Locked record store", "short": "app/db.py · hard rule", "role": "Stores every idea with a hard rule that blocks any unreviewed draft from ever being marked approved.", "path": "services/api/app/db.py", "h": 66, "sz": 3},
    {"name": "Problem matcher", "short": "app/advisor.py", "role": "Finds the root physical or data limit behind your question, pulls the top 4 tested ideas, and names the hard tradeoff.", "path": "services/api/app/advisor.py", "h": 52},
    {"name": "Live break-test lab", "short": "app/sandbox.py", "role": "Runs hash-checked Python break tests with a 10-second cap and sweeps parameters right up to the failure point.", "path": "services/api/app/sandbox.py", "h": 46},
    {"name": "Human sign-off gate", "short": "draft → approved", "role": "A person clicking Accept is the only path that allows a claim. The database refuses any other route.", "path": "services/api/app/main.py:541-609 · services/api/app/db.py:66", "h": 74, "focus": true, "why": "Enforced directly inside db.py:66 and verified by test_api.py:34-46 so software can never self-approve a claim."},
    {"name": "External raw repos", "short": "", "role": "Raw course transcripts and lecture PDFs stay in their separate course repos rather than duplicating inside this web repo.", "path": "services/api/app/seed.py:11-16", "h": 44, "ghost": true, "ghostTag": "raw repos kept separate"},
    {"name": "Static web & decks", "short": "static-bundle.json", "role": "Exports all 42 courses, 9 white papers, 16-slide industry deck, and 10-slide technical deck into fast static pages.", "path": "scripts/export_static_bundle.py · apps/web/", "h": 34}
  ],
  "formulas": [
    {"expr": "CHECK (claims_allowed = 0 OR review_status = 'verified')", "src": "services/api/app/db.py:66", "note": "the human sign-off gate, enforced as a hard database rule"},
    {"expr": "score = overlap + title_boost + limit_boost + lab_boost + arena_boost", "src": "services/api/app/advisor.py:161", "note": "how the problem matcher ranks the top 4 tested ideas"},
    {"expr": "interval_days = {\"strong\": 7, \"partial\": 2, \"misconception\": 1}[req.grade]", "src": "services/api/app/main.py:517", "note": "fixed 7 / 2 / 1-day review spacing in Practice"}
  ],
  "claims": [
    {"id": "C01", "value": "480", "label": "Plain guides (MML)", "quote": "480 plain-language guides", "src": "apps/web/public/static-bundle.json", "kind": "sourced", "check": "Matched by courses.total_mml in the shipped static bundle and verify_e2e.py.", "checkSrc": "scripts/verify_e2e.py"},
    {"id": "C02", "value": "161", "label": "Handcrafted course writeups", "quote": "161 handcrafted course writeups", "src": "content/courses/", "kind": "sourced", "check": "Every course writeup lives as a handcrafted .md file in content/courses/ and passes audit_markdown_corpus.py.", "checkSrc": "scripts/audit_markdown_corpus.py"},
    {"id": "C03", "value": "176", "label": "Repeatable Python labs", "quote": "176 repeatable Python labs", "src": "apps/web/public/static-bundle.json", "kind": "sourced", "check": "Matched by courses.total_labs in the shipped static bundle.", "checkSrc": "scripts/verify_e2e.py"},
    {"id": "C04", "value": "183", "label": "Tested ideas", "quote": "183 tested ideas", "src": "apps/web/public/static-bundle.json", "kind": "sourced", "check": "Asserted by the API test suite and matched by the bundle health block.", "checkSrc": "services/api/tests/test_api.py:29"},
    {"id": "C05", "value": "14", "label": "Live break-test labs", "quote": "14 deterministic break-test labs", "src": "services/api/tests/test_api.py:92", "kind": "sourced", "check": "Asserted by the API test; all 14 pass deterministically.", "checkSrc": "services/api/tests/test_api.py:92"},
    {"id": "C06", "value": "42", "label": "Course & research collections", "quote": "42 course and research collections", "src": "apps/web/public/courses/", "kind": "sourced", "check": "42 lazy course JSON files exported and verified by verify_e2e.py.", "checkSrc": "scripts/verify_e2e.py"},
    {"id": "C07", "value": "177", "label": "Handcrafted Markdown files", "quote": "177 canonical handcrafted .md files", "src": "content/", "kind": "sourced", "check": "9 white papers + 5 landscape/IP briefs + 1 keynote source + 1 landing source + 161 course writeups; 0 jargon, 0 clichés, 100% Why? questions.", "checkSrc": "scripts/audit_markdown_corpus.py"},
    {"id": "C09", "value": "10 s", "label": "Lab run time cap", "quote": "strict 10s cap … timeout=10", "src": "services/api/app/sandbox.py:61", "kind": "sourced"},
    {"id": "C10", "value": "7 / 2 / 1", "label": "Practice spacing days", "quote": "{\"strong\": 7, \"partial\": 2, \"misconception\": 1}", "src": "services/api/app/main.py:517", "kind": "sourced"},
    {"id": "C11", "value": "0", "label": "Human-approved claims", "quote": "verified_claims: 0", "src": "apps/web/public/static-bundle.json", "kind": "sourced", "check": "All 183 ideas stay in draft until a person completes review.", "checkSrc": "services/api/tests/test_api.py:31"}
  ],
  "app": {
    "short": "atlas",
    "noun": "course atlas",
    "eyebrow": "Main screen · Reading & 42 Courses",
    "h": ["Course atlas,", "by domain."],
    "lead": "Every course collection grouped by domain, showing its plain guides, handcrafted Markdown writeups, and repeatable Python labs.",
    "caption": "Live verified atlas: 42 courses · 480 plain guides · 161 handcrafted writeups · 176 labs",
    "cols": ["Domain", "Courses", "Guides", "Writeups", "Labs"],
    "numCol": 1,
    "rows": [
      ["AI Systems & Scaling", "12", "110", "56", "56"],
      ["Research & First Principles", "6", "48", "44", "44"],
      ["Reinforcement Learning & Agents", "5", "42", "8", "8"],
      ["Deep Learning & Generative Models", "4", "39", "8", "8"],
      ["Robotics & Physical AI", "4", "32", "0", "8"],
      ["Control & Dynamical Systems", "3", "159", "25", "31"],
      ["Safety & Statistical Reasoning", "3", "24", "12", "12"],
      ["Physics, Geometry & Information", "3", "14", "0", "0"],
      ["Markets & Capital Allocation", "1", "8", "8", "9"],
      ["Game Theory & Incentives", "1", "4", "0", "0"]
    ],
    "rowsNote": "Summed directly from apps/web/public/static-bundle.json (42 courses).",
    "emptyH": "No courses yet",
    "emptyText": "No writeups or guides found in this course collection.",
    "emptySrc": "apps/web/src/views/LibraryView.tsx",
    "loadingText": "Loading Reading & Courses…",
    "errorText": "Neither live API nor static-bundle.json available",
    "errorSrc": "apps/web/src/api.ts",
    "formH": "Record a human review decision",
    "formLead": "Pick Accept, Revise, or Reject. Only Accept marks a claim approved in the database.",
    "fields": [
      {"id": "sig", "label": "Idea ID", "hint": "The idea ID from the review queue.", "err": "Give an ID of 3 characters or more.", "min": 3},
      {"id": "verdict", "label": "Decision", "hint": "Accept, Revise, or Reject.", "err": "Pick Accept, Revise, or Reject.", "options": ["Accept", "Revise", "Reject"]},
      {"id": "note", "label": "Reason", "hint": "Short plain note explaining why.", "err": "Write a short note, 3 characters or more.", "min": 3}
    ],
    "submit": "Record decision",
    "cta": "Open the full guide"
  },
  "deck": [
    {"eyebrow": "Why it exists", "h": ["Every claim checked,", "plain words first."], "kind": "model", "big": "42 course collections, 177 handcrafted first-principles Markdown guides, live break tests, and a human sign-off gate before any claim is allowed.", "dark": false},
    {"eyebrow": "How it works", "h": ["Collect, match, break-test,", "then review."], "kind": "list", "items": ["All 177 guides live as handcrafted Markdown under content/", "Problem matcher maps questions to 6 hard physical and data limits", "Break-test lab runs hash-checked Python checks with a 10-second cap", "A person clicks Accept; only then does a claim become approved", "Both slide decks and all 42 courses build directly from content/"]},
    {"eyebrow": "Verified counts", "h": ["What the live checks", "pin down."], "kind": "facts", "big": "Every count below is checked automatically on every build.", "facts": ["C04", "C05", "C11"], "dark": true},
    {"eyebrow": "Honest limits", "h": ["What still requires", "a human."], "kind": "ghosts", "items": [["Raw course repos stay separate", "not duplicated in web bundle"], ["No claim is approved yet", "0 of 183 waiting on human sign-off"], ["Software cannot judge meaning", "only a person can accept a claim"]]},
    {"eyebrow": "Try it", "h": ["Five checks,", "ten minutes."], "kind": "text", "big": "Open the Test page and walk through the five usability checks on desktop or phone. Nothing you type leaves the page.", "dark": true}
  ],
  "tasks": [
    {"text": "On the home page, turn the separate raw-repo ghost block off and on in the scale model.", "href": "index.html"},
    {"text": "Open the Evidence page and verify where the 177 handcrafted Markdown files and 0 approved claims come from.", "href": "evidence.html", "claim": "C07"},
    {"text": "Inspect the 42-course atlas grouped by domain.", "href": "app.html"},
    {"text": "Open the 5-slide overview deck and step to the slide on what still requires a human.", "href": "deck.html", "slide": 4},
    {"text": "Record a sample human review decision on the atlas page.", "href": "app.html?state=populated"}
  ]
};
