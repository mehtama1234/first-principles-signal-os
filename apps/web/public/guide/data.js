window.P={
  "slug": "fps",
  "name": "First-Principles Signal OS",
  "brand": "FIRST-PRINCIPLES SIGNAL OS",
  "repo": "first-principles-signal-os",
  "dwg": "FPS",
  "eyebrow": "Physical-World AI · Plain-Language Field Guide",
  "h1": ["A tiny inside score,", "can still hide a 58% real error."],
  "lead": "Software that predicts words can retry for free. Software that steers heat, flight, or factory machines breaks real hardware on a 1% slip. Here are the six physical laws that decide whether real-world AI holds or fails.",
  "heroFacts": ["C04", "C05", "C11"],
  "figCap": "Six physical safeguards on one plate: follow the wave, smooth over static, ignore spikes, lock the walls, brake before the limit, and audit tracker doubt.",
  "fig2Cap": "Exploded view: the physical wall lock lifted off its bed to show why local inside scores alone cannot prevent silent drift.",
  "rustNote": "locking the physical walls — cutting hidden heat error 877× from 58.2% down to 0.07%.",
  "inside": ["Six physical laws,", "zero hidden guesswork."],
  "howH": ["Follow the wave, lock the walls,", "and brake before the limit."],
  "howLead": "Each station below shows a concrete physical failure mode where unchecked AI breaks — and the exact mechanism that fixes it.",
  "evLead": "Every physical ratio below comes from a repeatable two-second break test you can re-run or drag live in your browser.",
  "stages": [
    {"name": "Follow the moving wave", "short": "20% → 100% capture", "role": "A fixed camera splits one moving pulse into dozens of blurry shapes; shifting to ride with the pulse captures 100% in one clean shape.", "path": "content/whitepapers/svd-low-rank-coordinates.md", "h": 40},
    {"name": "Smooth over static", "short": "2,455× cleaner rules", "role": "Subtracting noisy neighbors blows up 5% sensor static into 1,006% rule error; averaging against smooth bump curves cuts it to 0.41%.", "path": "content/whitepapers/sindy-governing-equations.md", "h": 54},
    {"name": "Ignore broken spikes", "short": "150× tighter fit", "role": "Squaring gaps lets just 10% broken readings drag a line 75% off course; scoring by plain distance holds error at 0.50%.", "path": "content/whitepapers/sparsity-compressed-sensing.md", "h": 46},
    {"name": "Lock the physical walls", "short": "58.2% → 0.07% error", "role": "A tiny inside score (0.00059) still hides a 58.2% real heat error when walls are weak. Enforcing physical walls cuts true error 877×.", "path": "content/whitepapers/weighted-residuals-pinns-neural-operators.md", "h": 74, "focus": true, "why": "Local inside rules only check bends between neighbors, so a whole-part shift or tilt stays invisible until edge walls are locked."},
    {"name": "Brake before the limit", "short": "0 wall breaches", "role": "Quieting slow wobble on a tipping machine forces a mandatory 3.081 bulge elsewhere; a millisecond safety brake trims unsafe commands before the wall.", "path": "content/whitepapers/feedback-control-waterbed-limits.md", "h": 60, "sz": 3},
    {"name": "Audit tracker doubt", "short": "14× tighter lock", "role": "An overconfident tracker ignores fresh GPS fixes and drifts to 4.39; a live self-check keeps it listening and cuts drift to 0.314.", "path": "content/whitepapers/observability-kalman-validation.md", "h": 48},
    {"name": "Unmeasured blind spots", "short": "", "role": "When no remaining sensor can physically see a motion direction, no software math can invent what was never measured.", "path": "content/whitepapers/observability-kalman-validation.md", "h": 42, "ghost": true, "ghostTag": "unmeasured direction"}
  ],
  "formulas": [
    {"expr": "Weak walls: 58.18% heat error  →  Locked walls: 0.0663% (877× cleaner)", "src": "content/whitepapers/weighted-residuals-pinns-neural-operators.md", "note": "why a tiny inside score (0.00059) cannot replace hard physical walls"},
    {"expr": "Neighbor subtraction: 1,006.7% err  →  Smooth bump averages: 0.41% (2,455×)", "src": "content/whitepapers/sindy-governing-equations.md", "note": "why differentiating raw noisy sensors destroys live rule finding"},
    {"expr": "Squared error (10% spikes): 75.02% err  →  Plain distance: 0.50% (150×)", "src": "content/whitepapers/sparsity-compressed-sensing.md", "note": "why squaring gaps hands control to a handful of broken sensors"}
  ],
  "claims": [
    {"id": "C04", "value": "877×", "label": "Cleaner heat fit when walls lock", "quote": "58.18% → 0.0663% true heat error", "src": "Heat-wall break test", "kind": "sourced", "check": "Tiny inside score (0.00059) hides 58.18% real error under weak walls; locking wall weight drops true error to 0.0663%.", "checkSrc": "labs/lab09_weighted_residuals_pinn_residual_gap.py"},
    {"id": "C05", "value": "2,455×", "label": "Lower rule error under 5% static", "quote": "1,006.67% → 0.41% rule error", "src": "Noisy-rule break test", "kind": "sourced", "check": "Shifting rate-of-change checks onto smooth bump curves cancels 5% random static.", "checkSrc": "labs/lab04_sindy_governing_equations.py"},
    {"id": "C11", "value": "150×", "label": "Tighter fit under 10% broken spikes", "quote": "75.02% → 0.50% slope error", "src": "Broken-spike break test", "kind": "sourced", "check": "Plain absolute distance refuses to let 10% broken readings drag the trend line off course.", "checkSrc": "labs/lab03_sparsity_compressed_sensing.py"},
    {"id": "C01", "value": "25×", "label": "Less grid work via 8 smart spots", "quote": "200 grid cells → 8 smart anchor spots (0.63% err)", "src": "content/whitepapers/reduced-order-models-fluids.md", "kind": "sourced"},
    {"id": "C02", "value": "14×", "label": "Tighter lock with live self-check", "quote": "4.39 blind drift → 0.314 self-checked lock", "src": "content/whitepapers/observability-kalman-validation.md", "kind": "sourced"},
    {"id": "C03", "value": "0", "label": "Wall crossings with millisecond brake", "quote": "0 breaches across 400 steps (vs. 1.999 breach)", "src": "content/whitepapers/feedback-control-waterbed-limits.md", "kind": "sourced"},
    {"id": "C06", "value": "13.7×", "label": "Sharper tone focus with smooth fade", "quote": "6.882 sharp cliff blur → 0.500 smooth bell floor", "src": "content/whitepapers/fourier-wavelets-multiscale.md", "kind": "sourced"},
    {"id": "C07", "value": "4.97×", "label": "Cleaner wave capture when moving", "quote": "20.11% fixed camera → 100.0% riding with pulse", "src": "content/whitepapers/svd-low-rank-coordinates.md", "kind": "sourced"}
  ],
  "app": {
    "short": "atlas",
    "noun": "field guide",
    "eyebrow": "Explore by Physical Limit",
    "h": ["Where smart software fails,", "and what fixes it."],
    "lead": "Every topic across physics, control, robotics, networking, and AI chips bottoms out in one of six hard limits. Pick a domain to read the plain-language explanation.",
    "caption": "Six hard physical and data limits across engineering, physics, control, and AI systems",
    "cols": ["Field", "Core Physical Question", "Where Naive Tools Break", "First-Principles Fix"],
    "numCol": 0,
    "rows": [
      ["Control & Cooling", "Why does quieting slow wobble create fast shaking?", "Tipping systems force a 3.081 extra bulge", "Millisecond safety brakes + early power lookahead"],
      ["Physics Simulation", "Why does a 0.00059 inside score hide 58% real error?", "Weak walls let the whole curve float off", "Hard-wall enforcement + 8 smart anchor spots"],
      ["Sensing & Navigation", "Why do trackers ignore fresh GPS during jamming?", "Overconfidence shrinks internal doubt to zero", "Live self-check alarm + plain-distance spike filter"],
      ["AI Chips & Scaling", "Why do fast chips sit idle waiting on memory?", "Moving bytes takes longer than doing sums", "Fuse math on fast local memory + split reading/writing"],
      ["Networking", "Why can independent senders share one wire?", "Fixed rates overflow queues or starve links", "Equal step-up, half-cut-down + per-flow router queues"],
      ["Robotics & Decisions", "Why do video-trained robot brains fail on new weights?", "Averages hide single-step force spikes", "Separate natural drift from motor push + safety brake"]
    ],
    "rowsNote": "Every row links to plain-language guides and live interactive break tests in the main app.",
    "emptyH": "No topic selected",
    "emptyText": "Pick any physical limit or domain to inspect its plain-language guide.",
    "emptySrc": "apps/web/src/views/LibraryView.tsx",
    "loadingText": "Loading guide…",
    "errorText": "Guide data unavailable",
    "errorSrc": "apps/web/src/api.ts",
    "formH": "Test a physical claim yourself",
    "formLead": "Nothing is marked trusted until a person inspects the break test and signs off.",
    "fields": [
      {"id": "sig", "label": "Topic", "hint": "Which physical claim are you checking?", "err": "Enter at least 3 characters.", "min": 3},
      {"id": "verdict", "label": "Verdict", "hint": "Accept, Revise, or Reject.", "err": "Pick Accept, Revise, or Reject.", "options": ["Accept", "Revise", "Reject"]},
      {"id": "note", "label": "Why", "hint": "Short plain note on what held or broke.", "err": "Write a short note, 3 characters or more.", "min": 3}
    ],
    "submit": "Record verdict",
    "cta": "Open the interactive guide"
  },
  "deck": [
    {"eyebrow": "The Core Surprise", "h": ["A tiny inside score,", "hides a 58% real error."], "kind": "model", "big": "Local inside rules only check bends between neighbors — so an entire temperature curve can float 58% off the truth whenever physical walls are weighted weakly.", "dark": false},
    {"eyebrow": "Six Physical Laws", "h": ["Why unchecked AI breaks", "on real hardware."], "kind": "list", "items": ["Subtracting noisy sensors blows up rules by 1,006% — smooth bump averages cut error 2,455×", "Just 10% broken readings pull squared fits 75% off — plain distance holds at 0.50%", "Weak walls hide 58% real heat error — locking physical walls cuts it 877×", "Overconfident trackers ignore fresh GPS — live self-checks cut drift 14×", "Quieting slow wobble bulges fast shaking — millisecond brakes stop wall crossings"]},
    {"eyebrow": "Measured Break Tests", "h": ["What happens when you", "fix the root limit."], "kind": "facts", "big": "Every improvement below comes from fixing the exact physical failure mode, not adding more training data.", "facts": ["C04", "C05", "C11"], "dark": true},
    {"eyebrow": "Honest Boundaries", "h": ["Where even the fix", "stops working."], "kind": "ghosts", "items": [["Broken wall sensors", "locking walls locks to bad edge data"], ["Unmeasured directions", "no math invents what sensors cannot see"], ["Saturated brakes", "software cannot beat momentum too late"]]},
    {"eyebrow": "Try Breaking It", "h": ["Drag the sliders,", "watch it fail live."], "kind": "text", "big": "Open the interactive guide to drag wall weights, inject broken sensor spikes, and toggle the safety brake right in your browser.", "dark": true}
  ],
  "tasks": [
    {"text": "See why weak wall weights let a tiny inside score hide a 58% real heat error.", "href": "index.html"},
    {"text": "Compare the measured break-test ratios on the Evidence page.", "href": "evidence.html", "claim": "C04"},
    {"text": "Explore the six physical domains and where naive shortcuts break.", "href": "app.html"},
    {"text": "Step through the 5-slide visual overview deck.", "href": "deck.html", "slide": 1},
    {"text": "Open the live browser sandboxes in the main interactive guide.", "href": "../index.html#/lab"}
  ]
};
