window.P={
  "slug": "fps",
  "name": "First-Principles Signal OS",
  "brand": "FIRST-PRINCIPLES SIGNAL OS",
  "repo": "first-principles-signal-os",
  "dwg": "FPS",
  "eyebrow": "Physical-World AI · Plain-Language Field Guide",
  "h1": [
    "A Model Can Obey the Heat Rule Inside,",
    "and Still Be Wrong Everywhere."
  ],
  "lead": "Software that predicts text can make a mistake and fix it on the next try. Software that runs cooling loops, aircraft, power grids, or factory robots cannot. One small slip breaks real hardware.",
  "heroFacts": [
    "C04",
    "C05",
    "C11"
  ],
  "figCap": "Six physical laws on one sheet — parsed directly from content/landing/guide-overview.md.",
  "fig2Cap": "Exploded view: pinning the physical walls lifted off its bed to show why local inside checks alone cannot prevent silent drift.",
  "rustNote": "pinning the physical walls — because local inside bends cannot see a whole-part shift or tilt.",
  "inside": [
    "Six physical laws,",
    "zero hidden guesswork."
  ],
  "howH": [
    "Ride with the wave, pin the walls,",
    "and brake before the limit."
  ],
  "howLead": "Each station below is pulled directly from our canonical plain-language Markdown corpus and links straight to its full white paper and slide deck.",
  "evLead": "Every principle below is paired with a live break test you can inspect or drag yourself in the browser.",
  "stages": [
    {
      "name": "Ride with the moving wave",
      "short": "Moving coordinates",
      "role": "A fixed camera splits one clean moving pulse into dozens of blurry frames; shifting coordinates to travel with the pulse collapses it back into a single clean shape.",
      "path": "content/whitepapers/svd-low-rank-coordinates.md",
      "h": 40
    },
    {
      "name": "Average static away",
      "short": "Smooth bump curves",
      "role": "Dividing noisy neighbor differences by a tiny time step blows up static; moving the rate check onto smooth bump curves cancels static before fitting.",
      "path": "content/whitepapers/sindy-governing-equations.md",
      "h": 54
    },
    {
      "name": "Ignore broken spikes",
      "short": "Plain distance fit",
      "role": "Squaring gaps gives one bad reading ten times off a hundred times more pull; scoring by plain distance lets honest readings win.",
      "path": "content/whitepapers/sparsity-compressed-sensing.md",
      "h": 46
    },
    {
      "name": "Pin the physical walls",
      "short": "Local bends miss shifts",
      "role": "Local inside heat rules cannot see a whole-part shift or tilt; locking physical edge walls pins the entire curve to reality.",
      "path": "content/whitepapers/weighted-residuals-pinns-neural-operators.md",
      "h": 74,
      "focus": true,
      "why": "Shifting a whole bar upward by fifty degrees leaves every local neighbor bend identical, so only pinned walls anchor the real temperature."
    },
    {
      "name": "Brake before the limit",
      "short": "Safety-margin trim",
      "role": "Pushing down slow wobble on a tipping machine forces faster shaking elsewhere; a millisecond safety brake trims unsafe commands before any wall is crossed.",
      "path": "content/whitepapers/feedback-control-waterbed-limits.md",
      "h": 60,
      "sz": 3
    },
    {
      "name": "Keep trackers honest",
      "short": "Live self-check",
      "role": "Telling a tracker its motion math is exact shrinks its doubt to zero, making it ignore fresh GPS; keeping realistic doubt preserves lock.",
      "path": "content/whitepapers/observability-kalman-validation.md",
      "h": 48
    },
    {
      "name": "Unmeasured blind spots",
      "short": "",
      "role": "When no remaining sensor can physically see a motion direction, no software math can invent what was never measured.",
      "path": "content/whitepapers/observability-kalman-validation.md",
      "h": 42,
      "ghost": true,
      "ghostTag": "unmeasured direction"
    }
  ],
  "formulas": [
    {
      "expr": "Local bend alone misses any whole-bar shift  →  Pin both ends to lock the curve",
      "src": "content/whitepapers/weighted-residuals-pinns-neural-operators.md",
      "note": "why a clean inside score still fails when walls are weak"
    },
    {
      "expr": "Raw neighbor subtraction magnifies static  →  Smooth bump averages cancel static first",
      "src": "content/whitepapers/sindy-governing-equations.md",
      "note": "why live rule finding breaks on raw noisy factory sensors"
    },
    {
      "expr": "Squared error obeys the worst spike  →  Plain absolute distance ignores rare glitches",
      "src": "content/whitepapers/sparsity-compressed-sensing.md",
      "note": "why a handful of broken readings drags normal fits off track"
    }
  ],
  "claims": [
    {
      "id": "C04",
      "value": "Local ≠ Global",
      "label": "Inside bends cannot see a whole-part shift until walls are pinned",
      "quote": "Adding fifty degrees everywhere leaves every inside bend identical",
      "src": "Heat-wall white paper",
      "kind": "sourced",
      "check": "Measured verification: locking physical wall weights drops real temperature error from 58.18% down to 0.0663%.",
      "checkSrc": "labs/lab09_weighted_residuals_pinn_residual_gap.py"
    },
    {
      "id": "C05",
      "value": "Smooth > Subtract",
      "label": "Averaging against smooth curves cancels sensor static before fitting",
      "quote": "Dividing noisy differences by a tiny step amplifies static",
      "src": "Noisy-rule white paper",
      "kind": "sourced",
      "check": "Measured verification: smooth bump averages cut rule error from 1,006.67% down to 0.41% under 5% static.",
      "checkSrc": "labs/lab04_sindy_governing_equations.py"
    },
    {
      "id": "C11",
      "value": "Plain > Squared",
      "label": "Plain distance refuses to let broken sensor spikes drag the fit",
      "quote": "Squaring gaps gives a ten-times glitch one hundred times the pull",
      "src": "Spike-defense white paper",
      "kind": "sourced",
      "check": "Measured verification: plain absolute distance holds slope error at 0.50% vs. 75.02% under 10% broken spikes.",
      "checkSrc": "labs/lab03_sparsity_compressed_sensing.py"
    },
    {
      "id": "C01",
      "value": "Key Spots",
      "label": "A handful of smart anchor spots locks down a whole smooth field",
      "quote": "Smooth flows repeat core shapes across the grid",
      "src": "Anchor-spot white paper",
      "kind": "sourced"
    },
    {
      "id": "C02",
      "value": "Stay Humble",
      "label": "Overconfident trackers shrink their doubt to zero and ignore GPS",
      "quote": "Realistic motion doubt keeps trackers listening to fresh fixes",
      "src": "Tracker-audit white paper",
      "kind": "sourced"
    },
    {
      "id": "C03",
      "value": "Brake First",
      "label": "Quieting slow wobble bulges fast shaking; trim commands before walls",
      "quote": "Instability conserves total error area across speeds",
      "src": "Safety-brake white paper",
      "kind": "sourced"
    }
  ],
  "app": {
    "short": "atlas",
    "noun": "field guide",
    "eyebrow": "Explore by Physical Law",
    "h": [
      "Where smart software fails,",
      "and the physical reason why."
    ],
    "lead": "Every problem across physics, control, robotics, networking, and AI chips bottoms out in one of six hard physical or data limits.",
    "caption": "Six hard physical and data limits across engineering, physics, control, and AI systems",
    "cols": [
      "Field",
      "The Surprising Puzzle",
      "Why the Usual Shortcut Fails",
      "What Actually Fixes It"
    ],
    "numCol": 0,
    "rows": [
      [
        "Control & Cooling",
        "Why does quieting slow wobble create fast shaking?",
        "Instability conserves total error area across speeds",
        "Millisecond safety brakes + early power lookahead"
      ],
      [
        "Physics Simulation",
        "Why can a model obey the heat rule inside and still be wrong everywhere?",
        "Local bends cannot see a whole-part shift or tilt",
        "Pin physical walls + check smart anchor spots"
      ],
      [
        "Sensing & Navigation",
        "Why do trackers ignore fresh GPS right when wind hits?",
        "Zero motion doubt makes the tracker trust its own forecast blindly",
        "Live self-check alarm + plain-distance spike filter"
      ],
      [
        "AI Chips & Scaling",
        "Why do fast chips sit idle waiting on memory?",
        "Moving bytes across wires takes longer than doing sums",
        "Fuse math on fast local memory + separate reading from writing"
      ],
      [
        "Networking",
        "Why can independent senders share one wire without a boss?",
        "Fixed rates overflow queues or leave the wire empty",
        "Equal step-up, half-cut-down + per-flow router queues"
      ],
      [
        "Robotics & Motion",
        "Why do video-trained robot brains fail on new box weights?",
        "Averages hide single-step force and collision spikes",
        "Separate natural drift from motor push + safety brake"
      ]
    ],
    "rowsNote": "Every row links to plain-language white papers, slide decks, and live interactive break tests.",
    "emptyH": "No topic selected",
    "emptyText": "Pick any physical limit or domain to inspect its plain-language guide.",
    "emptySrc": "content/landing/guide-overview.md",
    "loadingText": "Loading guide…",
    "errorText": "Guide data unavailable",
    "errorSrc": "apps/web/src/api.ts",
    "formH": "Test a physical claim yourself",
    "formLead": "Nothing is marked trusted until a person inspects the break test and signs off.",
    "fields": [
      {
        "id": "sig",
        "label": "Topic",
        "hint": "Which physical claim are you checking?",
        "err": "Enter at least 3 characters.",
        "min": 3
      },
      {
        "id": "verdict",
        "label": "Verdict",
        "hint": "Accept, Revise, or Reject.",
        "err": "Pick Accept, Revise, or Reject.",
        "options": [
          "Accept",
          "Revise",
          "Reject"
        ]
      },
      {
        "id": "note",
        "label": "Why",
        "hint": "Short plain note on what held or broke.",
        "err": "Write a short note, 3 characters or more.",
        "min": 3
      }
    ],
    "submit": "Record verdict",
    "cta": "Open all white papers & decks"
  },
  "deck": [
    {
      "eyebrow": "The Core Surprise",
      "h": [
        "A Model Can Obey the Heat Rule Inside,",
        "and Still Be Wrong Everywhere."
      ],
      "kind": "model",
      "big": "Software that predicts text can make a mistake and fix it on the next try. Software that runs cooling loops, aircraft, power grids, or factory robots cannot. One small slip breaks real hardware.",
      "dark": false
    },
    {
      "eyebrow": "Six Physical Laws",
      "h": [
        "Why unchecked software breaks",
        "on real hardware."
      ],
      "kind": "list",
      "items": [
        "Ride with the moving wave: A fixed camera splits one clean moving pulse into dozens of blurry frames; shifting coordinates to travel with the pulse collapses it back into a single clean shape.",
        "Average static away: Dividing noisy neighbor differences by a tiny time step blows up static; moving the rate check onto smooth bump curves cancels static before fitting.",
        "Ignore broken spikes: Squaring gaps gives one bad reading ten times off a hundred times more pull; scoring by plain distance lets honest readings win.",
        "Pin the physical walls: Local inside heat rules cannot see a whole-part shift or tilt; locking physical edge walls pins the entire curve to reality.",
        "Brake before the limit: Pushing down slow wobble on a tipping machine forces faster shaking elsewhere; a millisecond safety brake trims unsafe commands before any wall is crossed."
      ]
    },
    {
      "eyebrow": "Three Principles to Remember",
      "h": [
        "Fix the physical mechanism,",
        "not the training score."
      ],
      "kind": "facts",
      "big": "Every real leap comes from respecting the root physical limit instead of tuning a blind score.",
      "facts": [
        "C04",
        "C05",
        "C11"
      ],
      "dark": true
    },
    {
      "eyebrow": "Honest Boundaries",
      "h": [
        "Where even the fix",
        "stops working."
      ],
      "kind": "ghosts",
      "items": [
        [
          "Broken wall sensors",
          "Pinning physical walls locks the curve to bad edge readings if the wall sensor itself is broken."
        ],
        [
          "Sudden step breaks",
          "Smooth bump averaging blurs a sharp cliff that happens faster than the averaging window."
        ],
        [
          "Majority corruption",
          "Plain distance fails if more than half of all sensors lie in the same direction at the same time."
        ],
        [
          "Unmeasured blind spots",
          "When no remaining sensor can physically see a motion direction, no software math can invent what was never measured."
        ]
      ]
    },
    {
      "eyebrow": "Try Breaking It",
      "h": [
        "Read the white papers,",
        "or drag the sliders live."
      ],
      "kind": "text",
      "big": "Open any of our handcrafted white papers and slide decks, or drag wall weights and broken sensor spikes right in your browser.",
      "dark": true
    }
  ],
  "tasks": [
    {
      "text": "See why a local heat rule misses a whole-bar shift until both ends are pinned.",
      "href": "index.html"
    },
    {
      "text": "Compare the three core physical principles on the Evidence page.",
      "href": "evidence.html",
      "claim": "C04"
    },
    {
      "text": "Explore all handcrafted White Papers and Slide Decks built from Markdown.",
      "href": "../papers/index.html"
    },
    {
      "text": "Step through the conceptual overview deck.",
      "href": "deck.html",
      "slide": 1
    },
    {
      "text": "Open the live browser sandboxes in the main interactive guide.",
      "href": "../index.html#/lab"
    }
  ]
};
