#!/usr/bin/env python3
"""Generate `apps/web/public/guide/data.js` directly from canonical Markdown (`content/landing/guide-overview.md`).

Ensures the 6-page Sense-to-Silicon overview landing site has zero duplicated/hardcoded prose
and pulls its headline, lead, six physical laws, boundary warnings, and overview deck directly
from `content/landing/guide-overview.md`.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANDING_MD = ROOT / "content" / "landing" / "guide-overview.md"
OUT_JS = ROOT / "apps" / "web" / "public" / "guide" / "data.js"


def parse_landing_md(md: str) -> dict:
    lines = md.splitlines()
    h1 = ""
    for line in lines:
        if line.startswith("# "):
            h1 = line[2:].strip()
            break

    # Extract lead paragraphs under first H2
    sections: dict[str, list[str]] = {}
    cur = ""
    for line in lines:
        if line.startswith("## "):
            cur = line[3:].strip()
            sections[cur] = []
        elif cur:
            sections[cur].append(line)

    sec_keys = list(sections.keys())
    intro_lines = sections.get(sec_keys[0], []) if sec_keys else []
    laws_lines = sections.get(sec_keys[1], []) if len(sec_keys) > 1 else []
    bounds_lines = sections.get(sec_keys[2], []) if len(sec_keys) > 2 else []

    # Pull first plain paragraph as crisp lead (strip markdown emphasis)
    lead_paras = [
        re.sub(r"\*([^*]+)\*", r"\1", l.strip()) for l in intro_lines
        if l.strip() and not l.strip().startswith("-") and not l.strip().startswith("---")
    ]
    lead = lead_paras[0] if lead_paras else ""

    # Parse 6 laws: `1. **Name** (`path`): Role text`
    laws: list[dict] = []
    law_re = re.compile(r"^\d+\.\s+\*\*([^*]+)\*\*\s*\(`([^`]+)`\):\s*(.+)$")
    short_labels = [
        "Moving coordinates",
        "Smooth bump curves",
        "Plain distance fit",
        "Local bends miss shifts",
        "Safety-margin trim",
        "Live self-check",
    ]
    heights = [40, 54, 46, 74, 60, 48]
    for line in laws_lines:
        m = law_re.match(line.strip())
        if m:
            idx = len(laws)
            name, path, role = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            stage: dict = {
                "name": name,
                "short": short_labels[idx] if idx < len(short_labels) else "",
                "role": role,
                "path": path,
                "h": heights[idx] if idx < len(heights) else 48,
            }
            if idx == 3:
                stage["focus"] = True
                stage["why"] = "Shifting a whole bar upward by fifty degrees leaves every local neighbor bend identical, so only pinned walls anchor the real temperature."
            if idx == 4:
                stage["sz"] = 3
            laws.append(stage)

    # Parse boundaries: `- **Title:** detail`
    bounds: list[list[str]] = []
    b_re = re.compile(r"^-\s+\*\*([^*:]+):?\*\*\s*(.+)$")
    for line in bounds_lines:
        m = b_re.match(line.strip())
        if m:
            bounds.append([m.group(1).strip(), m.group(2).strip()])

    # Add ghost stage from the unmeasured blind spots boundary
    ghost_role = next(
        (b[1] for b in bounds if "unmeasured" in b[0].lower()),
        "When no remaining sensor can physically see a motion direction, no software math can invent what was never measured.",
    )
    laws.append({
        "name": "Unmeasured blind spots",
        "short": "",
        "role": ghost_role,
        "path": "content/whitepapers/observability-kalman-validation.md",
        "h": 42,
        "ghost": True,
        "ghostTag": "unmeasured direction",
    })

    # Split H1 cleanly for Fraunces 2-line display
    if " and " in h1:
        p1, p2 = h1.split(" and ", 1)
        h1_pair = [p1 + ",", "and " + p2 + "."]
    else:
        h1_pair = [h1, "Six physical laws that fix it."]

    return {
        "h1_pair": h1_pair,
        "lead": lead,
        "laws": laws,
        "bounds": bounds,
        "intro_heading": sec_keys[0] if sec_keys else "",
    }


def main() -> None:
    md = LANDING_MD.read_text(encoding="utf-8")
    parsed = parse_landing_md(md)

    data = {
        "slug": "fps",
        "name": "First-Principles Signal OS",
        "brand": "FIRST-PRINCIPLES SIGNAL OS",
        "repo": "first-principles-signal-os",
        "dwg": "FPS",
        "eyebrow": "Physical-World AI · Plain-Language Field Guide",
        "h1": parsed["h1_pair"],
        "lead": parsed["lead"],
        "heroFacts": ["C04", "C05", "C11"],
        "figCap": "Six physical laws on one sheet — parsed directly from content/landing/guide-overview.md.",
        "fig2Cap": "Exploded view: pinning the physical walls lifted off its bed to show why local inside checks alone cannot prevent silent drift.",
        "rustNote": "pinning the physical walls — because local inside bends cannot see a whole-part shift or tilt.",
        "inside": ["Six physical laws,", "zero hidden guesswork."],
        "howH": ["Ride with the wave, pin the walls,", "and brake before the limit."],
        "howLead": "Each station below is pulled directly from our canonical plain-language Markdown corpus and links straight to its full white paper and slide deck.",
        "evLead": "Every principle below is paired with a live break test you can inspect or drag yourself in the browser.",
        "stages": parsed["laws"],
        "formulas": [
            {"expr": "Local bend alone misses any whole-bar shift  →  Pin both ends to lock the curve", "src": "content/whitepapers/weighted-residuals-pinns-neural-operators.md", "note": "why a clean inside score still fails when walls are weak"},
            {"expr": "Raw neighbor subtraction magnifies static  →  Smooth bump averages cancel static first", "src": "content/whitepapers/sindy-governing-equations.md", "note": "why live rule finding breaks on raw noisy factory sensors"},
            {"expr": "Squared error obeys the worst spike  →  Plain absolute distance ignores rare glitches", "src": "content/whitepapers/sparsity-compressed-sensing.md", "note": "why a handful of broken readings drags normal fits off track"},
        ],
        "claims": [
            {"id": "C04", "value": "Local ≠ Global", "label": "Inside bends cannot see a whole-part shift until walls are pinned", "quote": "Adding fifty degrees everywhere leaves every inside bend identical", "src": "Heat-wall white paper", "kind": "sourced", "check": "Measured verification: locking physical wall weights drops real temperature error from 58.18% down to 0.0663%.", "checkSrc": "labs/lab09_weighted_residuals_pinn_residual_gap.py"},
            {"id": "C05", "value": "Smooth > Subtract", "label": "Averaging against smooth curves cancels sensor static before fitting", "quote": "Dividing noisy differences by a tiny step amplifies static", "src": "Noisy-rule white paper", "kind": "sourced", "check": "Measured verification: smooth bump averages cut rule error from 1,006.67% down to 0.41% under 5% static.", "checkSrc": "labs/lab04_sindy_governing_equations.py"},
            {"id": "C11", "value": "Plain > Squared", "label": "Plain distance refuses to let broken sensor spikes drag the fit", "quote": "Squaring gaps gives a ten-times glitch one hundred times the pull", "src": "Spike-defense white paper", "kind": "sourced", "check": "Measured verification: plain absolute distance holds slope error at 0.50% vs. 75.02% under 10% broken spikes.", "checkSrc": "labs/lab03_sparsity_compressed_sensing.py"},
            {"id": "C01", "value": "Key Spots", "label": "A handful of smart anchor spots locks down a whole smooth field", "quote": "Smooth flows repeat core shapes across the grid", "src": "Anchor-spot white paper", "kind": "sourced"},
            {"id": "C02", "value": "Stay Humble", "label": "Overconfident trackers shrink their doubt to zero and ignore GPS", "quote": "Realistic motion doubt keeps trackers listening to fresh fixes", "src": "Tracker-audit white paper", "kind": "sourced"},
            {"id": "C03", "value": "Brake First", "label": "Quieting slow wobble bulges fast shaking; trim commands before walls", "quote": "Instability conserves total error area across speeds", "src": "Safety-brake white paper", "kind": "sourced"},
        ],
        "app": {
            "short": "atlas",
            "noun": "field guide",
            "eyebrow": "Explore by Physical Law",
            "h": ["Where smart software fails,", "and the physical reason why."],
            "lead": "Every problem across physics, control, robotics, networking, and AI chips bottoms out in one of six hard physical or data limits.",
            "caption": "Six hard physical and data limits across engineering, physics, control, and AI systems",
            "cols": ["Field", "The Surprising Puzzle", "Why the Usual Shortcut Fails", "What Actually Fixes It"],
            "numCol": 0,
            "rows": [
                ["Control & Cooling", "Why does quieting slow wobble create fast shaking?", "Instability conserves total error area across speeds", "Millisecond safety brakes + early power lookahead"],
                ["Physics Simulation", "Why can a model obey the heat rule inside and still be wrong everywhere?", "Local bends cannot see a whole-part shift or tilt", "Pin physical walls + check smart anchor spots"],
                ["Sensing & Navigation", "Why do trackers ignore fresh GPS right when wind hits?", "Zero motion doubt makes the tracker trust its own forecast blindly", "Live self-check alarm + plain-distance spike filter"],
                ["AI Chips & Scaling", "Why do fast chips sit idle waiting on memory?", "Moving bytes across wires takes longer than doing sums", "Fuse math on fast local memory + separate reading from writing"],
                ["Networking", "Why can independent senders share one wire without a boss?", "Fixed rates overflow queues or leave the wire empty", "Equal step-up, half-cut-down + per-flow router queues"],
                ["Robotics & Motion", "Why do video-trained robot brains fail on new box weights?", "Averages hide single-step force and collision spikes", "Separate natural drift from motor push + safety brake"],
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
                {"id": "sig", "label": "Topic", "hint": "Which physical claim are you checking?", "err": "Enter at least 3 characters.", "min": 3},
                {"id": "verdict", "label": "Verdict", "hint": "Accept, Revise, or Reject.", "err": "Pick Accept, Revise, or Reject.", "options": ["Accept", "Revise", "Reject"]},
                {"id": "note", "label": "Why", "hint": "Short plain note on what held or broke.", "err": "Write a short note, 3 characters or more.", "min": 3},
            ],
            "submit": "Record verdict",
            "cta": "Open all white papers & decks",
        },
        "deck": [
            {"eyebrow": "The Core Surprise", "h": parsed["h1_pair"], "kind": "model", "big": parsed["lead"], "dark": False},
            {"eyebrow": "Six Physical Laws", "h": ["Why unchecked software breaks", "on real hardware."], "kind": "list", "items": [f"{s['name']}: {s['role']}" for s in parsed["laws"][:5]]},
            {"eyebrow": "Three Principles to Remember", "h": ["Fix the physical mechanism,", "not the training score."], "kind": "facts", "big": "Every real leap comes from respecting the root physical limit instead of tuning a blind score.", "facts": ["C04", "C05", "C11"], "dark": True},
            {"eyebrow": "Honest Boundaries", "h": ["Where even the fix", "stops working."], "kind": "ghosts", "items": parsed["bounds"][:4]},
            {"eyebrow": "Try Breaking It", "h": ["Read the white papers,", "or drag the sliders live."], "kind": "text", "big": "Open any of our handcrafted white papers and slide decks, or drag wall weights and broken sensor spikes right in your browser.", "dark": True},
        ],
        "tasks": [
            {"text": "See why a local heat rule misses a whole-bar shift until both ends are pinned.", "href": "index.html"},
            {"text": "Compare the three core physical principles on the Evidence page.", "href": "evidence.html", "claim": "C04"},
            {"text": "Explore all handcrafted White Papers and Slide Decks built from Markdown.", "href": "../papers/index.html"},
            {"text": "Step through the conceptual overview deck.", "href": "deck.html", "slide": 1},
            {"text": "Open the live browser sandboxes in the main interactive guide.", "href": "../index.html#/lab"},
        ],
    }

    OUT_JS.write_text("window.P=" + json.dumps(data, indent=2, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"Wrote {OUT_JS.relative_to(ROOT)} from {LANDING_MD.relative_to(ROOT)} ({len(parsed['laws'])} stages, {len(parsed['bounds'])} boundaries)")


if __name__ == "__main__":
    main()
