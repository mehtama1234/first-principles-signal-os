#!/usr/bin/env python3
"""Build the 12-slide Conference Keynote Deck (`apps/web/public/decks/platform-sota-keynote.html`)
directly from the two canonical plain-language Markdown briefs:
  - `content/platform/field-sota-trends-and-subtrends-2026.md`
  - `content/platform/platform-system-design-and-modular-blocks.md`

Strict Sense-to-Silicon visual tokens, fonts, cream/coffee/espresso + single rust accent,
and 4 handcrafted conference-grade SVG diagrams/charts.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build_md_publications import (  # noqa: E402
    DECK_CSS,
    DECK_JS,
    emphasize_title,
    esc,
    extract_slide_bullets,
    extract_table_html,
    inline_md,
    parse_md_doc,
)
from svg_diagrams import (  # noqa: E402
    svg_field_sota_trajectory_chart,
    svg_modular_building_blocks_bus,
    svg_platform_five_layer_architecture,
    svg_trends_subtrends_map,
)

SOTA_MD = ROOT / "content" / "platform" / "field-sota-trends-and-subtrends-2026.md"
ARCH_MD = ROOT / "content" / "platform" / "platform-system-design-and-modular-blocks.md"
OUT_HTML = ROOT / "apps" / "web" / "public" / "decks" / "platform-field-keynote.html"


def _sec_by_idx(doc: dict, idx: int) -> dict:
    return doc["sections"][idx] if idx < len(doc["sections"]) else {"heading": "", "lines": []}


def _cards_html(items: list[str]) -> str:
    return '<div class="slide-cards">' + "".join(f'<div class="scard">{inline_md(it)}</div>' for it in items) + "</div>"


def main() -> None:
    sota = parse_md_doc(SOTA_MD.read_text(encoding="utf-8"))
    arch = parse_md_doc(ARCH_MD.read_text(encoding="utf-8"))

    # Pull structured sections directly from both canonical .md files
    sota_why = _sec_by_idx(sota, 0)
    sota_trends = _sec_by_idx(sota, 1)
    sota_deep = _sec_by_idx(sota, 2)
    sota_hype = _sec_by_idx(sota, 3)
    sota_ref = _sec_by_idx(sota, 4)

    arch_why = _sec_by_idx(arch, 0)
    arch_layers = _sec_by_idx(arch, 1)
    arch_blocks = _sec_by_idx(arch, 2)
    arch_sep = _sec_by_idx(arch, 3)
    arch_break = _sec_by_idx(arch, 4)

    # Extract H3 subsections from sota_deep
    deep_subs: list[tuple[str, str]] = []
    cur_h, cur_p = "", []
    for raw in sota_deep["lines"]:
        s = raw.strip()
        if s.startswith("### "):
            if cur_h:
                deep_subs.append((cur_h, " ".join(cur_p)))
            cur_h, cur_p = s[4:].strip(), []
        elif s and cur_h:
            cur_p.append(s)
    if cur_h:
        deep_subs.append((cur_h, " ".join(cur_p)))

    slides = [
        # Slide 1: Espresso Cover
        f"""
    <section class="slide dark active">
      <div>
        <p class="eyebrow">Conference Keynote · Platform Architecture &amp; Field State of the Art</p>
        <h1>Where Physical-World AI Is Headed <em>and the Six Modular Blocks That Hold</em></h1>
      </div>
      <div class="slide-body">
        <p class="lead-lg">{inline_md(sota['lead'])}</p>
      </div>
      <div class="slide-foot">
        <span>Built from content/platform/field-sota-trends-and-subtrends-2026.md &amp; platform-system-design-and-modular-blocks.md</span>
        <span>Use ← → or Space · Press F for Fullscreen</span>
      </div>
    </section>""",

        # Slide 2: SOTA Trajectory Chart
        f"""
    <section class="slide cream">
      <div>
        <p class="eyebrow">Field Trajectory · 2020 to 2028</p>
        <h2>{emphasize_title(sota_why['heading'])}</h2>
      </div>
      <div class="slide-body">
        <div class="slide-diagram">{svg_field_sota_trajectory_chart()}</div>
      </div>
      <div class="slide-foot">
        <span>Physical stakes separate screen software from hardware software</span>
        <span>Slide 2 · Trajectory</span>
      </div>
    </section>""",

        # Slide 3: 5 Trends & 15 Subtrends Landscape Map
        f"""
    <section class="slide">
      <div>
        <p class="eyebrow">Macro Trends &amp; Subtrends</p>
        <h2>{emphasize_title(sota_trends['heading'])}</h2>
      </div>
      <div class="slide-body">
        <div class="slide-diagram">{svg_trends_subtrends_map()}</div>
      </div>
      <div class="slide-foot">
        <span>Five macro shifts · Fifteen concrete production subtrends</span>
        <span>Slide 3 · Trends Map</span>
      </div>
    </section>""",

        # Slide 4: Trends 1 & 2 Deep Dive (Dark)
        f"""
    <section class="slide dark">
      <div>
        <p class="eyebrow">From Fragile Shortcuts to Production Standards · Part I</p>
        <h2>Hard Physical Walls and Memory-Aware Silicon <em>Replace Blind Scores</em></h2>
      </div>
      <div class="slide-body">
        {_cards_html([f"**{h}** — {p[:230]}" for h, p in deep_subs[:2]])}
      </div>
      <div class="slide-foot">
        <span>Hard boundary guarantees + on-chip memory reuse</span>
        <span>Slide 4 · Deep Shift I</span>
      </div>
    </section>""",

        # Slide 5: Trends 3 & 4 Deep Dive (Cream)
        f"""
    <section class="slide cream">
      <div>
        <p class="eyebrow">From Fragile Shortcuts to Production Standards · Part II</p>
        <h2>Self-Checking Live Sensing and Reproducible Break Tests <em>Replace Offline Tuning</em></h2>
      </div>
      <div class="slide-body">
        {_cards_html([f"**{h}** — {p[:230]}" for h, p in deep_subs[2:4]])}
      </div>
      <div class="slide-foot">
        <span>Live wear discovery + causal pathway proof</span>
        <span>Slide 5 · Deep Shift II</span>
      </div>
    </section>""",

        # Slide 6: 5-Layer Platform Architecture Diagram
        f"""
    <section class="slide">
      <div>
        <p class="eyebrow">Overall Platform System Design</p>
        <h2>{emphasize_title(arch_layers['heading'])}</h2>
      </div>
      <div class="slide-body">
        <div class="slide-diagram">{svg_platform_five_layer_architecture()}</div>
      </div>
      <div class="slide-foot">
        <span>Evidence Vault → Plain Markdown → Modular Blocks → Live Sandbox → Human Sign-Off</span>
        <span>Slide 6 · Architecture</span>
      </div>
    </section>""",

        # Slide 7: 6 Reusable Modular Building Blocks Bus
        f"""
    <section class="slide cream">
      <div>
        <p class="eyebrow">Reusable Modular Building Blocks</p>
        <h2>{emphasize_title(arch_why['heading'])}</h2>
      </div>
      <div class="slide-body">
        <div class="slide-diagram">{svg_modular_building_blocks_bus()}</div>
      </div>
      <div class="slide-foot">
        <span>Six plug-together modules protect cooling, drones, grids, and AI chips</span>
        <span>Slide 7 · Modular Bus</span>
      </div>
    </section>""",

        # Slide 8: 6 Modular Building Blocks Spec Table (Dark)
        f"""
    <section class="slide dark">
      <div>
        <p class="eyebrow">Composable Module Interface</p>
        <h2>{emphasize_title(arch_blocks['heading'])}</h2>
      </div>
      <div class="slide-body">
        {extract_table_html(arch_blocks['lines'], max_rows=6)}
      </div>
      <div class="slide-foot">
        <span>Clean input-output boundaries per physical limit</span>
        <span>Slide 8 · Block Specs</span>
      </div>
    </section>""",

        # Slide 9: Why Separating Core Blocks From Surfaces Prevents Lock-In
        f"""
    <section class="slide">
      <div>
        <p class="eyebrow">Platform Engineering Discipline</p>
        <h2>{emphasize_title(arch_sep['heading'])}</h2>
      </div>
      <div class="slide-body">
        {_cards_html(extract_slide_bullets(arch_sep['lines'], max_items=4))}
      </div>
      <div class="slide-foot">
        <span>One canonical Markdown source → white papers, decks, landing pages &amp; interactive app</span>
        <span>Slide 9 · Decoupling</span>
      </div>
    </section>""",

        # Slide 10: Where Field Hype Outruns Reality
        f"""
    <section class="slide cream">
      <div>
        <p class="eyebrow">Honest Field Boundaries</p>
        <h2>{emphasize_title(sota_hype['heading'])}</h2>
      </div>
      <div class="slide-body">
        <div class="boundary-card">
          {''.join(f"<p style='margin:0 0 12px;font-size:16.5px;line-height:1.5'>{inline_md(b)}</p>" for b in extract_slide_bullets(sota_hype['lines'], max_items=4))}
        </div>
      </div>
      <div class="slide-foot">
        <span>Separating real physical guarantees from conference hype</span>
        <span>Slide 10 · Field Limits</span>
      </div>
    </section>""",

        # Slide 11: Where Modular Building Blocks Stop Working + Disproof Test
        f"""
    <section class="slide">
      <div>
        <p class="eyebrow">Architecture Disproof Test</p>
        <h2>{emphasize_title(arch_break['heading'])}</h2>
      </div>
      <div class="slide-body">
        <div class="boundary-card">
          {''.join(f"<p style='margin:0 0 12px;font-size:16.5px;line-height:1.5'>{inline_md(b)}</p>" for b in extract_slide_bullets(arch_break['lines'], max_items=4))}
        </div>
      </div>
      <div class="slide-foot">
        <span>Timing budgets · shared hardware coupling · unmeasured blind spots</span>
        <span>Slide 11 · Disproof Test</span>
      </div>
    </section>""",

        # Slide 12: Dark Formal Names & Next Steps
        f"""
    <section class="slide dark">
      <div>
        <p class="eyebrow">Formal Engineering Names &amp; Full White Papers</p>
        <h2>Read the Full White Papers <em>or Drag the Live Break Tests</em></h2>
      </div>
      <div class="slide-body">
        {extract_table_html(sota_ref['lines'], max_rows=6)}
      </div>
      <div class="slide-foot">
        <span><a href="../papers/platform-platform-system-design-and-modular-blocks.html" style="color:#e3b98f">Platform Architecture Paper ↗</a> · <a href="../papers/platform-field-sota-trends-and-subtrends-2026.html" style="color:#e3b98f">Field SOTA &amp; Trends Paper ↗</a></span>
        <span>Slide 12 · References</span>
      </div>
    </section>""",
    ]

    # Fix relative font paths since this file lives in `decks/` (1 level down) rather than `decks/md/` (2 levels down)
    css_one_level = DECK_CSS.replace("../../guide/fonts/", "../guide/fonts/")

    html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Platform Architecture &amp; Field SOTA Keynote — First-Principles Signal OS</title>
<style>{css_one_level}</style>
</head>
<body>
<div class="deck-chrome">
  <header class="deck-bar">
    <a href="../papers/index.html">← All White Papers &amp; Decks</a>
    <div style="display:flex;gap:14px;align-items:center">
      <a href="../papers/platform-platform-system-design-and-modular-blocks.html">Architecture White Paper</a>
      <a href="../papers/platform-field-sota-trends-and-subtrends-2026.html">Field SOTA White Paper</a>
      <a class="btn-sm" href="../index.html">Interactive App ↗</a>
    </div>
  </header>
  <main class="stage-wrap">
    <div class="stage">{''.join(slides)}</div>
  </main>
  <footer class="deck-ctrl">
    <div class="ctrl-btns">
      <button id="prevBtn" type="button">← Prev</button>
      <button id="nextBtn" type="button">Next →</button>
      <button id="fsBtn" type="button">Fullscreen</button>
    </div>
    <div class="prog"><div class="prog-fill" id="progFill"></div></div>
    <span id="slideCounter" style="font:500 13px/1 var(--mono)">1 / {len(slides)}</span>
  </footer>
</div>
<script>{DECK_JS}</script>
</body>
</html>
"""
    OUT_HTML.write_text(html_doc, encoding="utf-8")
    print(f"Built {OUT_HTML.relative_to(ROOT)} ({len(slides)} conference slides, 4 handcrafted SVG diagrams).")


if __name__ == "__main__":
    main()
