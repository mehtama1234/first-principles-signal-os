#!/usr/bin/env python3
"""Build Sense-to-Silicon White Papers + 16:9 Slide Decks for EVERY canonical `.md` file in `content/`.

Reads all 177 handcrafted `.md` files under `content/` (whitepapers, landscape, landing, decks, courses)
and outputs:
  1. `apps/web/public/papers/<slug>.html` — Editorial Sense-to-Silicon White Paper with handcrafted SVG visual.
  2. `apps/web/public/decks/md/<slug>.html` — 16:9 Sense-to-Silicon Slide Deck built directly from the `.md`.
  3. `apps/web/public/papers/index.html` — Filterable Sense-to-Silicon Catalog of all White Papers & Slide Decks.
  4. `apps/web/public/papers/manifest.json` — Mapping from `content/...` relative path to paper & deck URLs.

Strict Sense-to-Silicon visual tokens (guide-tokens.css):
  Cream #f4ede1 · Paper #fbf8f2 · Sand #ece4d5 · Line #dccfba
  Ink #211a16 · Muted #54493f · Seam #8f7d69 · Espresso #3a2e26 · Peach #e3b98f · Rust #9b4019
  Fonts: Fraunces 400 + italic, Inter Tight 400/500, JetBrains Mono 400/500 (self-hosted from guide/fonts/).
  Zero #ffffff, zero gradients, zero emojis, 6px radii, 1.5px borders.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT_DIR = ROOT / "content"
PAPERS_DIR = ROOT / "apps" / "web" / "public" / "papers"
DECKS_MD_DIR = ROOT / "apps" / "web" / "public" / "decks" / "md"

sys.path.insert(0, str(ROOT / "scripts"))
from svg_diagrams import render_diagram_for_md  # noqa: E402


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def inline_md(text: str) -> str:
    """Convert inline markdown (**bold**, *italic*, `code`, links) to safe HTML."""
    s = esc(text)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    return s


def emphasize_title(title: str) -> str:
    """Apply Sense-to-Silicon Fraunces italic rust emphasis to the final focal clause of a headline."""
    t = esc(title)
    for sep in (" — ", " and ", " Without ", " Until ", " Before ", " vs. "):
        if sep in t:
            left, right = t.split(sep, 1)
            return f"{left}{sep}<em>{right}</em>"
    words = t.split()
    if len(words) >= 5:
        split_at = max(3, len(words) - 3)
        return " ".join(words[:split_at]) + " <em>" + " ".join(words[split_at:]) + "</em>"
    return t


def slug_for_rel(rel: Path) -> str:
    parts = list(rel.with_suffix("").parts)
    if parts[0] == "platform":
        return f"platform-{parts[-1]}"
    if parts[0] == "whitepapers":
        return f"wp-{parts[-1]}"
    if parts[0] == "landscape":
        return f"landscape-{parts[-1].lower()}"
    if parts[0] == "landing":
        return f"landing-{parts[-1]}"
    if parts[0] == "decks":
        return f"deck-{parts[-1]}"
    if parts[0] == "courses" and len(parts) >= 3:
        course = parts[1].replace("-concepts-research", "")
        return f"{course}--{parts[-1]}"
    return "-".join(parts)


def category_for_rel(rel: Path) -> tuple[str, str]:
    parts = rel.parts
    if parts[0] == "platform":
        return ("platform", "Platform Architecture & Field SOTA")
    if parts[0] == "whitepapers":
        return ("flagship", "Flagship White Papers")
    if parts[0] == "landscape":
        return ("landscape", "Industry & Patent Briefs")
    if parts[0] == "landing":
        return ("landing", "Field Guide Overview")
    if parts[0] == "decks":
        return ("decks", "Keynote Source Brief")
    if parts[0] == "courses" and len(parts) >= 2:
        course = parts[1].replace("-concepts-research", "").replace("-", " ").title()
        return (parts[1], course)
    return ("other", "Research Briefs")


def parse_md_doc(md_text: str) -> dict:
    """Parse a canonical `.md` file into title, eyebrow/meta, lead, and structured sections."""
    lines = md_text.splitlines()
    title = ""
    meta_lines: list[str] = []
    sections: list[dict] = []
    cur_sec: dict | None = None

    for raw in lines:
        line = raw.rstrip()
        if not title and line.startswith("# "):
            title = line[2:].strip()
            continue
        if line.startswith("## "):
            if cur_sec:
                sections.append(cur_sec)
            cur_sec = {"heading": line[3:].strip(), "lines": []}
            continue
        if cur_sec is None:
            if line.strip() and not line.strip().startswith("---"):
                meta_lines.append(line.strip())
        else:
            cur_sec["lines"].append(line)

    if cur_sec:
        sections.append(cur_sec)

    # Extract Core Limit / Fundamental Limit from meta
    limit_label = "First-Principles Physical & Data Law"
    for ml in meta_lines:
        m = re.search(r"\*\*(?:Core Limit|Fundamental Limit):\*\*\s*([^·\n]+)", ml)
        if m:
            raw_lim = re.sub(r"\(`[^`]+`\)", "", m.group(1)).strip(" ·")
            if raw_lim:
                limit_label = raw_lim
            break

    # Extract lead paragraph from first section
    lead = ""
    if sections:
        for l in sections[0]["lines"]:
            s = l.strip()
            if s and not s.startswith(("#", "-", "*", "|", ">", "---")) and not re.match(r"^\d+\.", s):
                lead = s
                break
    if not lead and meta_lines:
        lead = re.sub(r"^>\s*", "", meta_lines[0])

    return {
        "title": title or "First-Principles Guide",
        "limit": limit_label,
        "meta_lines": meta_lines,
        "lead": lead,
        "sections": sections,
    }


def render_blocks_html(lines: list[str]) -> str:
    """Render markdown section lines (paragraphs, H3, lists, tables, blockquotes) into clean HTML."""
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        s = lines[i].strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("### "):
            out.append(f"<h3>{inline_md(s[4:].strip())}</h3>")
            i += 1
            continue
        if s.startswith("> "):
            q_lines = []
            while i < n and lines[i].strip().startswith("> "):
                q_lines.append(lines[i].strip()[2:].strip())
                i += 1
            out.append(f'<blockquote class="s2s-quote">{inline_md(" ".join(q_lines))}</blockquote>')
            continue
        # Table
        if s.startswith("|") and i + 1 < n and lines[i + 1].strip().startswith("|") and "---" in lines[i + 1]:
            headers = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th_html = "".join(f"<th>{inline_md(h)}</th>" for h in headers)
            tr_html = "".join(
                "<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in r) + "</tr>"
                for r in rows
            )
            out.append(f'<div class="tbl-wrap"><table class="s2s-table"><thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table></div>')
            continue
        # Unordered list
        if s.startswith("- ") or s.startswith("* "):
            items = []
            while i < n and (lines[i].strip().startswith("- ") or lines[i].strip().startswith("* ")):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            out.append("<ul class=\"s2s-list\">" + "".join(f"<li>{inline_md(it)}</li>" for it in items) + "</ul>")
            continue
        # Ordered list
        if re.match(r"^\d+\.\s+", s):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            out.append("<ol class=\"s2s-olist\">" + "".join(f"<li>{inline_md(it)}</li>" for it in items) + "</ol>")
            continue
        # Paragraph
        p_lines = []
        while i < n:
            cur = lines[i].strip()
            if not cur or cur == "---" or cur.startswith(("#", "- ", "* ", "|", "> ")) or re.match(r"^\d+\.\s+", cur):
                break
            p_lines.append(cur)
            i += 1
        out.append(f"<p>{inline_md(' '.join(p_lines))}</p>")
    return "\n".join(out)


def extract_slide_bullets(lines: list[str], max_items: int = 4) -> list[str]:
    """Pull crisp concise takeaways from a section for a breathable 16:9 slide."""
    bullets: list[str] = []
    for raw in lines:
        s = raw.strip()
        if not s or s == "---" or s.startswith("|"):
            continue
        if s.startswith("### "):
            bullets.append(f"**{s[4:].strip()}**")
        elif s.startswith("- ") or s.startswith("* "):
            bullets.append(s[2:].strip())
        elif re.match(r"^\d+\.\s+", s):
            bullets.append(re.sub(r"^\d+\.\s+", "", s))
    if not bullets:
        # Use first 2-3 sentences from paragraphs
        paras = [
            l.strip() for l in lines
            if l.strip() and not l.strip().startswith(("#", "|", ">", "---"))
        ]
        for p in paras[:3]:
            bullets.append(p)
    trimmed = []
    for b in bullets[:max_items]:
        if len(b) > 220:
            b = b[:217].rsplit(" ", 1)[0] + "…"
        trimmed.append(b)
    return trimmed


def extract_table_html(lines: list[str], max_rows: int = 5) -> str:
    for i, raw in enumerate(lines):
        s = raw.strip()
        if s.startswith("|") and i + 1 < len(lines) and "---" in lines[i + 1]:
            headers = [c.strip() for c in s.strip("|").split("|")]
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|") and len(rows) < max_rows:
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            th = "".join(f"<th>{inline_md(h)}</th>" for h in headers)
            tr = "".join("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in r) + "</tr>" for r in rows)
            return f'<table class="slide-tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'
    return ""


PAPER_CSS = """
@font-face{font-family:'Fraunces';font-style:normal;font-weight:400;font-display:swap;src:url(../guide/fonts/fraunces-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'Fraunces';font-style:italic;font-weight:400;font-display:swap;src:url(../guide/fonts/fraunces-latin-400-italic.woff2) format('woff2')}
@font-face{font-family:'Inter Tight';font-style:normal;font-weight:400;font-display:swap;src:url(../guide/fonts/inter-tight-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'Inter Tight';font-style:normal;font-weight:500;font-display:swap;src:url(../guide/fonts/inter-tight-latin-500-normal.woff2) format('woff2')}
@font-face{font-family:'JetBrains Mono';font-style:normal;font-weight:400;font-display:swap;src:url(../guide/fonts/jetbrains-mono-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'JetBrains Mono';font-style:normal;font-weight:500;font-display:swap;src:url(../guide/fonts/jetbrains-mono-latin-500-normal.woff2) format('woff2')}
:root{
  --page:#f4ede1;--paper:#fbf8f2;--sand:#ece4d5;--line:#dccfba;
  --ink:#211a16;--muted:#54493f;--seam:#8f7d69;
  --espresso:#3a2e26;--peach:#e3b98f;--rust:#9b4019;
  --serif:'Fraunces',Georgia,serif;--sans:'Inter Tight',system-ui,sans-serif;--mono:'JetBrains Mono',ui-monospace,monospace;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--page);color:var(--ink);font:400 17px/1.62 var(--sans);-webkit-font-smoothing:antialiased}
a{color:var(--ink);text-decoration-color:var(--seam);text-underline-offset:3px}
a:hover{color:var(--rust)}
.topbar{background:var(--espresso);color:var(--paper);border-bottom:1.5px solid var(--ink);position:sticky;top:0;z-index:40}
.topbar-in{max-width:1040px;margin:0 auto;padding:0 24px;min-height:60px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
.brand{font:500 13px/1 var(--mono);letter-spacing:.08em;color:var(--paper);text-decoration:none;text-transform:uppercase}
.brand:hover{color:var(--peach)}
.nav{display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.nav a{font:400 14px/1 var(--sans);color:var(--paper);text-decoration:none}
.nav a:hover{color:var(--peach)}
.nav .pill{background:var(--peach);color:var(--ink);padding:8px 14px;border-radius:6px;font:500 13px/1 var(--mono);border:1.5px solid var(--peach)}
.nav .pill:hover{background:var(--paper);color:var(--ink)}
.wrap{max-width:980px;margin:32px auto 64px;padding:0 20px}
.sheet{background:var(--paper);border:1.5px solid var(--ink);border-radius:6px;box-shadow:6px 6px 0 rgba(58,46,38,.12);padding:44px 48px}
@media (max-width:720px){.sheet{padding:26px 20px}}
.eyebrow{font:500 12px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--rust);margin:0 0 12px}
.cat-tag{display:inline-block;font:500 11.5px/1 var(--mono);color:var(--muted);background:var(--sand);border:1px solid var(--line);border-radius:6px;padding:5px 10px;margin-bottom:14px}
h1{font:400 clamp(30px,4vw,46px)/1.12 var(--serif);margin:0 0 18px;letter-spacing:-.015em;color:var(--ink)}
h1 em{font-style:italic;color:var(--rust)}
.lead{font:400 19px/1.55 var(--sans);color:var(--muted);margin:0 0 28px;max-width:74ch}
.diagram-box{margin:0 0 34px}
.s2s-diagram{display:block;width:100%;height:auto}
.sec{padding-top:26px;margin-top:26px;border-top:1.5px solid var(--line)}
.sec.boundary{background:var(--page);border:1.5px dashed var(--seam);border-radius:6px;padding:24px 28px;margin-top:30px}
.sec.ref{background:var(--sand);border:1.5px solid var(--line);border-radius:6px;padding:24px 28px;margin-top:30px}
h2{font:400 clamp(22px,2.4vw,29px)/1.22 var(--serif);margin:0 0 14px;color:var(--ink)}
h3{font:500 18px/1.35 var(--sans);margin:20px 0 8px;color:var(--rust)}
p{margin:0 0 14px;max-width:74ch}
code{font:400 14px/1.4 var(--mono);background:var(--sand);padding:1px 5px;border-radius:4px;color:var(--ink)}
.s2s-list,.s2s-olist{margin:0 0 16px;padding-left:22px}
.s2s-list li,.s2s-olist li{margin-bottom:9px;max-width:72ch}
.s2s-quote{margin:16px 0;padding:14px 18px;background:var(--sand);border-left:3px solid var(--rust);border-radius:0 6px 6px 0;color:var(--ink);font-size:15.5px}
.tbl-wrap{overflow-x:auto;margin:16px 0}
.s2s-table{width:100%;border-collapse:collapse;font-size:14.5px;background:var(--paper);border:1.5px solid var(--line)}
.s2s-table th{text-align:left;font:500 12px/1.3 var(--mono);text-transform:uppercase;letter-spacing:.05em;background:var(--sand);color:var(--ink);padding:10px 12px;border-bottom:1.5px solid var(--ink)}
.s2s-table td{padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top;font-variant-numeric:tabular-nums}
.foot-actions{margin-top:36px;padding-top:24px;border-top:1.5px solid var(--ink);display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
.btn{display:inline-flex;align-items:center;gap:8px;font:500 13.5px/1 var(--mono);padding:12px 18px;border-radius:6px;border:1.5px solid var(--ink);text-decoration:none;cursor:pointer}
.btn-primary{background:var(--ink);color:var(--paper)}
.btn-primary:hover{background:var(--rust);border-color:var(--rust);color:var(--paper)}
.btn-ghost{background:transparent;color:var(--ink)}
.btn-ghost:hover{background:var(--sand);color:var(--ink)}
.src-note{font:400 12.5px/1.5 var(--mono);color:var(--muted);margin-top:16px}
"""


DECK_CSS = """
@font-face{font-family:'Fraunces';font-style:normal;font-weight:400;font-display:swap;src:url(../../guide/fonts/fraunces-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'Fraunces';font-style:italic;font-weight:400;font-display:swap;src:url(../../guide/fonts/fraunces-latin-400-italic.woff2) format('woff2')}
@font-face{font-family:'Inter Tight';font-style:normal;font-weight:400;font-display:swap;src:url(../../guide/fonts/inter-tight-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'Inter Tight';font-style:normal;font-weight:500;font-display:swap;src:url(../../guide/fonts/inter-tight-latin-500-normal.woff2) format('woff2')}
@font-face{font-family:'JetBrains Mono';font-style:normal;font-weight:400;font-display:swap;src:url(../../guide/fonts/jetbrains-mono-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'JetBrains Mono';font-style:normal;font-weight:500;font-display:swap;src:url(../../guide/fonts/jetbrains-mono-latin-500-normal.woff2) format('woff2')}
:root{
  --page:#f4ede1;--paper:#fbf8f2;--sand:#ece4d5;--line:#dccfba;
  --ink:#211a16;--muted:#54493f;--seam:#8f7d69;
  --espresso:#3a2e26;--dark:#1a1410;--peach:#e3b98f;--rust:#9b4019;
  --serif:'Fraunces',Georgia,serif;--sans:'Inter Tight',system-ui,sans-serif;--mono:'JetBrains Mono',ui-monospace,monospace;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;height:100%;background:var(--dark);color:var(--ink);font-family:var(--sans);overflow:hidden}
.deck-chrome{height:100vh;display:flex;flex-direction:column}
.deck-bar{height:56px;background:var(--espresso);color:var(--paper);border-bottom:1.5px solid #0f0b09;padding:0 24px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-shrink:0}
.deck-bar a{color:var(--paper);text-decoration:none;font:500 13px/1 var(--mono)}
.deck-bar a:hover{color:var(--peach)}
.deck-bar .btn-sm{background:var(--peach);color:var(--ink);padding:8px 12px;border-radius:6px;border:1.5px solid var(--peach)}
.deck-bar .btn-sm:hover{background:var(--paper)}
.stage-wrap{flex:1;display:flex;align-items:center;justify-content:center;padding:18px 24px;min-height:0}
.stage{width:min(100%,calc((100vh - 140px) * 16 / 9));aspect-ratio:16/9;position:relative;border-radius:6px;overflow:hidden;border:1.5px solid var(--ink);box-shadow:8px 8px 0 rgba(15,11,9,.45);background:var(--paper)}
.slide{position:absolute;inset:0;padding:48px 60px;display:none;flex-direction:column;justify-content:space-between;background:var(--paper);color:var(--ink);overflow:hidden}
.slide.active{display:flex}
.slide.cream{background:var(--page)}
.slide.dark{background:var(--espresso);color:var(--paper)}
.slide.dark .eyebrow{color:var(--peach)}
.slide.dark h1,.slide.dark h2{color:var(--paper)}
.slide.dark h1 em,.slide.dark h2 em{color:var(--peach)}
.slide.dark .lead-lg,.slide.dark li,.slide.dark p{color:#e8dfd2}
.eyebrow{font:500 12px/1.3 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--rust);margin:0 0 12px}
.slide h1{font:400 clamp(30px,3.6vw,50px)/1.1 var(--serif);margin:0 0 18px;letter-spacing:-.015em}
.slide h1 em,.slide h2 em{font-style:italic;color:var(--rust)}
.slide h2{font:400 clamp(24px,2.7vw,36px)/1.16 var(--serif);margin:0 0 16px}
.lead-lg{font:400 clamp(16px,1.5vw,21px)/1.52 var(--sans);color:var(--muted);max-width:66ch;margin:0}
.slide-body{flex:1;display:flex;flex-direction:column;justify-content:center;gap:14px;min-height:0}
.slide-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.scard{background:var(--paper);border:1.5px solid var(--ink);border-radius:6px;padding:18px 20px;font-size:15.5px;line-height:1.48;color:var(--ink)}
.slide.dark .scard{background:#2a211b;border-color:var(--peach);color:var(--paper)}
.scard strong{color:var(--rust)}
.slide.dark .scard strong{color:var(--peach)}
.slide-diagram{width:100%;max-height:100%;display:flex;align-items:center;justify-content:center}
.slide-diagram .s2s-diagram{max-height:330px;width:auto;max-width:100%}
.boundary-card{border:1.5px dashed var(--seam);background:var(--page);border-radius:6px;padding:22px 26px}
.slide-tbl{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--paper);border:1.5px solid var(--line)}
.slide.dark .slide-tbl{background:#2a211b;border-color:#54493f;color:var(--paper)}
.slide-tbl th{text-align:left;font:500 11.5px/1.3 var(--mono);text-transform:uppercase;background:var(--sand);color:var(--ink);padding:9px 12px;border-bottom:1.5px solid var(--ink)}
.slide.dark .slide-tbl th{background:#211a16;color:var(--peach);border-bottom-color:var(--peach)}
.slide-tbl td{padding:8px 12px;border-bottom:1px solid var(--line);vertical-align:top}
.slide.dark .slide-tbl td{border-bottom-color:#44372d}
.slide-foot{display:flex;align-items:center;justify-content:space-between;font:400 12px/1 var(--mono);color:var(--muted);padding-top:12px;border-top:1px solid var(--line)}
.slide.dark .slide-foot{color:var(--peach);border-top-color:#54493f}
.deck-ctrl{height:58px;background:#140f0c;border-top:1.5px solid var(--espresso);padding:0 24px;display:flex;align-items:center;justify-content:space-between;gap:16px;color:var(--paper);flex-shrink:0}
.ctrl-btns{display:flex;gap:10px;align-items:center}
.ctrl-btns button{font:500 13px/1 var(--mono);background:transparent;color:var(--paper);border:1.5px solid var(--peach);border-radius:6px;padding:8px 14px;cursor:pointer}
.ctrl-btns button:hover{background:var(--peach);color:var(--ink)}
.prog{flex:1;max-width:320px;height:6px;background:#2a211b;border-radius:3px;overflow:hidden}
.prog-fill{height:100%;background:var(--peach);width:0;transition:width 200ms ease}
@media (max-width:860px){
  .slide{padding:24px 28px}
  .slide-cards{grid-template-columns:1fr}
}
"""

DECK_JS = """
(function(){
  var slides = Array.from(document.querySelectorAll('.slide'));
  var cur = 0;
  var counter = document.getElementById('slideCounter');
  var fill = document.getElementById('progFill');
  function show(idx){
    cur = Math.max(0, Math.min(slides.length - 1, idx));
    slides.forEach(function(s, i){ s.classList.toggle('active', i === cur); });
    if(counter) counter.textContent = (cur + 1) + ' / ' + slides.length;
    if(fill) fill.style.width = (((cur + 1) / slides.length) * 100) + '%';
  }
  document.getElementById('prevBtn').addEventListener('click', function(){ show(cur - 1); });
  document.getElementById('nextBtn').addEventListener('click', function(){ show(cur + 1); });
  document.getElementById('fsBtn').addEventListener('click', function(){
    if(!document.fullscreenElement){ document.documentElement.requestFullscreen().catch(function(){}); }
    else { document.exitFullscreen().catch(function(){}); }
  });
  document.addEventListener('keydown', function(e){
    if(e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown'){ e.preventDefault(); show(cur + 1); }
    else if(e.key === 'ArrowLeft' || e.key === 'PageUp'){ e.preventDefault(); show(cur - 1); }
    else if(e.key === 'Home'){ show(0); }
    else if(e.key === 'End'){ show(slides.length - 1); }
    else if(e.key === 'f' || e.key === 'F'){
      if(!document.fullscreenElement){ document.documentElement.requestFullscreen().catch(function(){}); }
      else { document.exitFullscreen().catch(function(){}); }
    }
  });
  show(0);
})();
"""


def build_paper_html(doc: dict, rel: Path, slug: str, cat_label: str, diagram_svg: str, next_item: tuple[str, str] | None) -> str:
    sec_html_parts = []
    for sec in doc["sections"]:
        h_low = sec["heading"].lower()
        cls = "sec"
        if any(k in h_low for k in ("stop", "fail", "break", "disproof", "disprove")):
            cls = "sec boundary"
        elif any(k in h_low for k in ("formal name", "pinned source", "verified source", "source file")):
            cls = "sec ref"
        body = render_blocks_html(sec["lines"])
        sec_html_parts.append(f'<section class="{cls}"><h2>{inline_md(sec["heading"])}</h2>{body}</section>')

    next_btn = ""
    if next_item:
        next_slug, next_title = next_item
        short_next = next_title if len(next_title) <= 44 else next_title[:41].rsplit(" ", 1)[0] + "…"
        next_btn = f'<a class="btn btn-ghost" href="{next_slug}.html">Next: {esc(short_next)} →</a>'

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(doc['title'])} — White Paper</title>
<style>{PAPER_CSS}</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-in">
    <a class="brand" href="index.html">First-Principles Signal OS</a>
    <nav class="nav">
      <a href="../guide/index.html">Field Guide</a>
      <a href="index.html">All Papers &amp; Decks</a>
      <a href="../index.html">Interactive App</a>
      <a class="pill" href="../decks/md/{slug}.html">Open Slide Deck ↗</a>
    </nav>
  </div>
</header>
<main class="wrap">
  <article class="sheet">
    <span class="cat-tag">{esc(cat_label)}</span>
    <p class="eyebrow">{esc(doc['limit'])}</p>
    <h1>{emphasize_title(doc['title'])}</h1>
    <p class="lead">{inline_md(doc['lead'])}</p>
    <figure class="diagram-box">{diagram_svg}</figure>
    {''.join(sec_html_parts)}
    <div class="foot-actions">
      <div style="display:flex;gap:10px;flex-wrap:wrap">
        <a class="btn btn-primary" href="../decks/md/{slug}.html">Open 16:9 Slide Deck →</a>
        <a class="btn btn-ghost" href="index.html">← All Papers &amp; Decks</a>
      </div>
      {next_btn}
    </div>
    <p class="src-note">Canonical Markdown source: <code>content/{esc(rel.as_posix())}</code></p>
  </article>
</main>
</body>
</html>
"""


def build_deck_html(doc: dict, rel: Path, slug: str, cat_label: str, diagram_svg: str) -> str:
    slides: list[str] = []
    # Slide 1: Espresso cover
    slides.append(f"""
    <section class="slide dark active">
      <div>
        <p class="eyebrow">{esc(cat_label)} · {esc(doc['limit'])}</p>
        <h1>{emphasize_title(doc['title'])}</h1>
      </div>
      <div class="slide-body">
        <p class="lead-lg">{inline_md(doc['lead'])}</p>
      </div>
      <div class="slide-foot">
        <span>Built directly from content/{esc(rel.as_posix())}</span>
        <span>Use ← → keys or Space to advance</span>
      </div>
    </section>""")

    # Slide 2: Handcrafted Visual Mechanism Slide
    first_h = doc["sections"][0]["heading"] if doc["sections"] else doc["title"]
    slides.append(f"""
    <section class="slide cream">
      <div>
        <p class="eyebrow">Visual Mechanism</p>
        <h2>{emphasize_title(first_h)}</h2>
      </div>
      <div class="slide-body">
        <div class="slide-diagram">{diagram_svg}</div>
      </div>
      <div class="slide-foot">
        <span>{esc(doc['limit'])}</span>
        <span>Handcrafted mechanism diagram</span>
      </div>
    </section>""")

    # Slides 3..N from every canonical H2 section
    content_sections = doc["sections"]
    # Skip duplicating raw Slide 01..16 if this is frontier-keynote.md (cap at 10 crisp slides)
    if len(content_sections) > 8:
        content_sections = content_sections[:7] + [content_sections[-1]]

    for idx, sec in enumerate(content_sections):
        h = sec["heading"]
        h_low = h.lower()
        is_bound = any(k in h_low for k in ("stop", "fail", "break", "disproof", "disprove"))
        is_ref = any(k in h_low for k in ("formal name", "pinned source", "verified source", "source file"))
        tbl = extract_table_html(sec["lines"], max_rows=5)
        bullets = extract_slide_bullets(sec["lines"], max_items=4)

        if is_ref:
            theme = "dark"
            eyebrow = "Formal Names & Pinned Sources"
            inner = tbl if tbl else (
                '<div class="slide-cards">' + "".join(f'<div class="scard">{inline_md(b)}</div>' for b in bullets) + "</div>"
            )
        elif is_bound:
            theme = "cream"
            eyebrow = "Honest Boundary & Disproof Test"
            inner = (
                '<div class="boundary-card">'
                + "".join(f"<p style='margin:0 0 12px;font-size:17px;line-height:1.5'>{inline_md(b)}</p>" for b in bullets)
                + "</div>"
            )
        else:
            theme = "dark" if idx % 2 == 1 else ""
            eyebrow = "First-Principles Mechanism"
            if tbl:
                inner = tbl
            else:
                inner = (
                    '<div class="slide-cards">'
                    + "".join(f'<div class="scard">{inline_md(b)}</div>' for b in bullets)
                    + "</div>"
                )

        slides.append(f"""
    <section class="slide {theme}">
      <div>
        <p class="eyebrow">{eyebrow}</p>
        <h2>{emphasize_title(h)}</h2>
      </div>
      <div class="slide-body">{inner}</div>
      <div class="slide-foot">
        <span>{esc(doc['title'][:72])}</span>
        <span>{esc(cat_label)}</span>
      </div>
    </section>""")

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(doc['title'])} — Slide Deck</title>
<style>{DECK_CSS}</style>
</head>
<body>
<div class="deck-chrome">
  <header class="deck-bar">
    <a href="../../papers/index.html">← All Papers &amp; Decks</a>
    <div style="display:flex;gap:14px;align-items:center">
      <a href="../../guide/index.html">Field Guide</a>
      <a class="btn-sm" href="../../papers/{slug}.html">Read White Paper ↗</a>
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


def build_index_html(items: list[dict]) -> str:
    # Group by category, platform & flagship first
    order = ["platform", "flagship", "landscape", "landing", "decks"]
    cats: dict[str, list[dict]] = {}
    for it in items:
        cats.setdefault(it["cat_id"], []).append(it)
    cat_keys = [k for k in order if k in cats] + sorted(k for k in cats if k not in order)

    filter_btns = ['<button class="fbtn active" data-cat="all">All Topics</button>']
    for k in cat_keys:
        label = cats[k][0]["cat_label"]
        filter_btns.append(f'<button class="fbtn" data-cat="{esc(k)}">{esc(label)}</button>')

    sections_html = []
    for k in cat_keys:
        group = cats[k]
        label = group[0]["cat_label"]
        cards = []
        for it in group:
            cards.append(f"""
      <article class="card" data-cat="{esc(k)}" data-search="{esc((it['title'] + ' ' + it['lead'] + ' ' + it['limit']).lower())}">
        <p class="eyebrow" style="margin:0 0 6px;font-size:11px">{esc(it['limit'])}</p>
        <h3>{esc(it['title'])}</h3>
        <p class="clead">{esc(it['lead'][:165] + ('…' if len(it['lead']) > 165 else ''))}</p>
        <div class="cactions">
          <a class="cbtn cbtn-p" href="{it['slug']}.html">White Paper →</a>
          <a class="cbtn" href="../decks/md/{it['slug']}.html">Slide Deck ↗</a>
        </div>
      </article>""")
        sections_html.append(f"""
    <section class="cat-block" data-cat="{esc(k)}">
      <h2 class="cat-h">{esc(label)}</h2>
      <div class="cgrid">{''.join(cards)}</div>
    </section>""")

    INDEX_CSS = """
.hero-idx{margin:0 0 28px}
.search-row{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0 14px}
.search-in{flex:1;min-width:240px;font:400 15px/1.4 var(--sans);padding:11px 14px;border:1.5px solid var(--ink);border-radius:6px;background:var(--paper);color:var(--ink)}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:24px}
.fbtn{font:500 12px/1 var(--mono);padding:8px 12px;border-radius:6px;border:1.5px solid var(--line);background:var(--paper);color:var(--ink);cursor:pointer}
.fbtn.active,.fbtn:hover{background:var(--espresso);color:var(--paper);border-color:var(--espresso)}
.cat-block{margin-top:32px}
.cat-h{font:400 24px/1.2 var(--serif);margin:0 0 14px;padding-bottom:8px;border-bottom:1.5px solid var(--ink)}
.cgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,295px),1fr));gap:16px}
.card{background:var(--paper);border:1.5px solid var(--ink);border-radius:6px;padding:18px 20px;display:flex;flex-direction:column;justify-content:space-between;gap:10px;box-shadow:4px 4px 0 rgba(58,46,38,.08)}
.card h3{font:400 19px/1.25 var(--serif);color:var(--ink);margin:0}
.clead{font:400 14px/1.5 var(--sans);color:var(--muted);margin:0;flex:1}
.cactions{display:flex;gap:8px;flex-wrap:wrap;padding-top:8px;border-top:1px solid var(--line)}
.cbtn{font:500 12px/1 var(--mono);padding:8px 11px;border-radius:6px;border:1.5px solid var(--ink);text-decoration:none;color:var(--ink)}
.cbtn:hover{background:var(--sand)}
.cbtn-p{background:var(--ink);color:var(--paper)}
.cbtn-p:hover{background:var(--rust);border-color:var(--rust);color:var(--paper)}
"""

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>White Papers &amp; Slide Decks — First-Principles Signal OS</title>
<style>{PAPER_CSS}{INDEX_CSS}</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-in">
    <a class="brand" href="../index.html">First-Principles Signal OS</a>
    <nav class="nav">
      <a href="../guide/index.html">Field Guide</a>
      <a href="../decks/frontier-keynote.html">Industry Keynote</a>
      <a href="../decks/index.html">Core Principles Deck</a>
      <a class="pill" href="../index.html">Interactive App ↗</a>
    </nav>
  </div>
</header>
<main class="wrap" style="max-width:1120px">
  <div class="hero-idx">
    <p class="eyebrow">Canonical Plain-Language Library · White Papers &amp; Slide Decks</p>
    <h1>Every Physical-World Principle, <em>as a White Paper and a Slide Deck</em></h1>
    <p class="lead">Every page and slide deck below is generated directly from our handcrafted plain-language Markdown corpus — with standalone conceptual headlines, handcrafted mechanism diagrams, and zero unanchored jargon.</p>
    <div class="search-row">
      <input id="qInput" class="search-in" type="search" placeholder="Search by topic, question, or physical limit…">
    </div>
    <div class="filters">{''.join(filter_btns)}</div>
  </div>
  {''.join(sections_html)}
</main>
<script>
(function(){{
  var curCat = 'all';
  var q = '';
  var btns = Array.from(document.querySelectorAll('.fbtn'));
  var blocks = Array.from(document.querySelectorAll('.cat-block'));
  var cards = Array.from(document.querySelectorAll('.card'));
  function apply(){{
    cards.forEach(function(c){{
      var okCat = curCat === 'all' || c.dataset.cat === curCat;
      var okQ = !q || c.dataset.search.indexOf(q) !== -1;
      c.style.display = (okCat && okQ) ? '' : 'none';
    }});
    blocks.forEach(function(b){{
      var anyVis = Array.from(b.querySelectorAll('.card')).some(function(c){{ return c.style.display !== 'none'; }});
      b.style.display = anyVis ? '' : 'none';
    }});
  }}
  btns.forEach(function(b){{
    b.addEventListener('click', function(){{
      btns.forEach(function(x){{ x.classList.remove('active'); }});
      b.classList.add('active');
      curCat = b.dataset.cat;
      apply();
    }});
  }});
  document.getElementById('qInput').addEventListener('input', function(e){{
    q = e.target.value.trim().toLowerCase();
    apply();
  }});
}})();
</script>
</body>
</html>
"""


def main() -> None:
    PAPERS_DIR.mkdir(parents=True, exist_ok=True)
    DECKS_MD_DIR.mkdir(parents=True, exist_ok=True)

    md_files = sorted(CONTENT_DIR.rglob("*.md"))
    parsed_items: list[dict] = []
    for p in md_files:
        rel = p.relative_to(CONTENT_DIR)
        text = p.read_text(encoding="utf-8")
        doc = parse_md_doc(text)
        slug = slug_for_rel(rel)
        cat_id, cat_label = category_for_rel(rel)
        parsed_items.append({
            "rel": rel,
            "slug": slug,
            "cat_id": cat_id,
            "cat_label": cat_label,
            "doc": doc,
            "text": text,
            "title": doc["title"],
            "lead": doc["lead"],
            "limit": doc["limit"],
        })

    manifest: dict[str, dict] = {}
    for idx, it in enumerate(parsed_items):
        nxt = parsed_items[idx + 1] if idx + 1 < len(parsed_items) else None
        next_pair = (nxt["slug"], nxt["title"]) if nxt else None
        diagram_svg = render_diagram_for_md(it["rel"].as_posix(), it["title"], it["text"], caption="")

        paper_html = build_paper_html(it["doc"], it["rel"], it["slug"], it["cat_label"], diagram_svg, next_pair)
        (PAPERS_DIR / f"{it['slug']}.html").write_text(paper_html, encoding="utf-8")

        deck_html = build_deck_html(it["doc"], it["rel"], it["slug"], it["cat_label"], diagram_svg)
        (DECKS_MD_DIR / f"{it['slug']}.html").write_text(deck_html, encoding="utf-8")

        manifest[f"content/{it['rel'].as_posix()}"] = {
            "slug": it["slug"],
            "title": it["title"],
            "category": it["cat_label"],
            "paper_url": f"papers/{it['slug']}.html",
            "deck_url": f"decks/md/{it['slug']}.html",
        }

    (PAPERS_DIR / "index.html").write_text(build_index_html(parsed_items), encoding="utf-8")
    (PAPERS_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Built {len(parsed_items)} Sense-to-Silicon White Papers + {len(parsed_items)} 16:9 Slide Decks + catalog index.")


if __name__ == "__main__":
    main()
