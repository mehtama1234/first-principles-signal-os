#!/usr/bin/env python3
"""Generate the handcrafted 16-slide Conference / Investor / Enterprise Frontier Keynote Deck.

Design System: Exact canonical house style (guide-tokens.json / guide-tokens.css):
  - Warm paper sheets (#fbf8f2) with 6px radius & hard offset shadow on espresso stage (#3a2e26)
  - Exact palette: page #f4ede1, paper #fbf8f2, sand #ece4d5, line #dccfba, ink #211a16,
    muted #54493f, control/seam #8f7d69 (graphics only), espresso #3a2e26, peach #e3b98f (dark only),
    rust #9b4019 (strictly the ONE focus element per slide)
  - Fraunces 400 two-part headlines with italic rust <em> turn, Inter Tight 400/500 body,
    JetBrains Mono 400/500 tabular-nums captions & drafting-sheet title blocks
  - 2.5D isometric 3-face drawings (top #fbf8f2, left #ece4d5, right #dccfba, dark #4a3b31/#3a2e26/#2e241e)
  - Zero gradients, zero #ffffff, zero green/blue/emoji, zero glow
Writing Standard: Plain everyday words anyone can understand, zero clichés,
zero analogies, zero unanchored jargon (all formal terms isolated to Slide 16 Glossary).
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "apps" / "web" / "public" / "decks" / "frontier-keynote.html"
SOURCE_MD = ROOT / "content" / "decks" / "frontier-keynote.md"


def _md_inline(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def _load_slides_from_md() -> dict[int, dict[str, str]]:
    """Parse canonical content/decks/frontier-keynote.md so the deck pulls directly from Markdown."""
    if not SOURCE_MD.is_file():
        return {}
    raw = SOURCE_MD.read_text(encoding="utf-8")
    parsed: dict[int, dict[str, str]] = {}
    for m in re.finditer(r"^## Slide (\d+)\s*\n(.*?)(?=\n^## Slide |\Z)", raw, re.M | re.S):
        idx = int(m.group(1))
        block = m.group(2)
        entry: dict[str, str] = {}
        for field, key in (("Kicker", "kicker"), ("Title", "title"), ("Subhead", "subhead"), ("Notes", "notes")):
            fm = re.search(rf"^- \*\*{field}:\*\*\s*(.+)$", block, re.M)
            if fm:
                val = fm.group(1).strip()
                entry[key] = _md_inline(val) if key in ("title", "subhead") else val
        parsed[idx] = entry
    return parsed

# ── Handcrafted 2.5D Isometric Mini-Station Icons (30° 3-face house style) ──
ICON_ENERGY = """<svg viewBox="0 0 40 40" width="32" height="32" aria-hidden="true">
  <ellipse cx="20" cy="34" rx="14" ry="5" fill="rgba(58,46,38,.10)"/>
  <polygon points="8,16 20,23 20,34 8,27" fill="#ece4d5" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="32,16 20,23 20,34 32,27" fill="#dccfba" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="20,9 32,16 20,23 8,16" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="15,13 22,17 22,19.5 15,15.5" fill="#3a2e26" stroke="#211a16" stroke-width="1"/>
  <line x1="12" y1="21" x2="12" y2="29" stroke="#8f7d69" stroke-width="1"/>
  <line x1="16" y1="23.5" x2="16" y2="31.5" stroke="#8f7d69" stroke-width="1"/>
  <line x1="25" y1="22.5" x2="25" y2="30.5" stroke="#8f7d69" stroke-width="1"/>
</svg>"""

ICON_SENSING = """<svg viewBox="0 0 40 40" width="32" height="32" aria-hidden="true">
  <ellipse cx="20" cy="34" rx="12" ry="4" fill="rgba(58,46,38,.10)"/>
  <polygon points="13,26 20,30 20,34 13,30" fill="#ece4d5" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="27,26 20,30 20,34 27,30" fill="#dccfba" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="20,22 27,26 20,30 13,26" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <line x1="20" y1="25" x2="20" y2="16" stroke="#211a16" stroke-width="1.5"/>
  <ellipse cx="20" cy="14" rx="11" ry="5.5" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/>
  <ellipse cx="20" cy="14.5" rx="6" ry="3" fill="none" stroke="#8f7d69" stroke-width="1"/>
  <line x1="20" y1="14" x2="20" y2="6" stroke="#211a16" stroke-width="1.3"/>
  <circle cx="20" cy="5.5" r="2" fill="#3a2e26"/>
</svg>"""

ICON_SIM = """<svg viewBox="0 0 40 40" width="32" height="32" aria-hidden="true">
  <ellipse cx="20" cy="34" rx="14" ry="4.5" fill="rgba(58,46,38,.10)"/>
  <polygon points="7,23 20,30 33,23 20,16" fill="#ece4d5" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="7,17 20,24 33,17 20,10" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <line x1="13.5" y1="13.5" x2="26.5" y2="20.5" stroke="#8f7d69" stroke-width="1"/>
  <line x1="26.5" y1="13.5" x2="13.5" y2="20.5" stroke="#8f7d69" stroke-width="1"/>
  <circle cx="20" cy="17" r="2.2" fill="#9b4019"/>
</svg>"""

ICON_ROBOT = """<svg viewBox="0 0 40 40" width="32" height="32" aria-hidden="true">
  <ellipse cx="20" cy="34" rx="13" ry="4.5" fill="rgba(58,46,38,.10)"/>
  <polygon points="8,24 20,31 20,34 8,27" fill="#3a2e26" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="32,24 20,31 20,34 32,27" fill="#2e241e" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="20,17 32,24 20,31 8,24" fill="#4a3b31" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="20,11 27,15 20,19 13,15" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="13,15 20,19 20,22 13,18" fill="#ece4d5" stroke="#211a16" stroke-width="1.2" stroke-linejoin="round"/>
  <polygon points="27,15 20,19 20,22 27,18" fill="#dccfba" stroke="#211a16" stroke-width="1.2" stroke-linejoin="round"/>
</svg>"""

ICON_WEATHER = """<svg viewBox="0 0 40 40" width="32" height="32" aria-hidden="true">
  <ellipse cx="20" cy="34" rx="11" ry="4" fill="rgba(58,46,38,.10)"/>
  <polygon points="12,28 20,32.5 28,28 20,23.5" fill="#ece4d5" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <rect x="17" y="13" width="6" height="15" fill="#ece4d5" stroke="#211a16" stroke-width="1.3"/>
  <polygon points="13,9 20,13 27,9 20,5" fill="#4a3b31" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <polygon points="13,9 20,13 20,16 13,12" fill="#3a2e26" stroke="#211a16" stroke-width="1.2" stroke-linejoin="round"/>
  <polygon points="27,9 20,13 20,16 27,12" fill="#2e241e" stroke="#211a16" stroke-width="1.2" stroke-linejoin="round"/>
</svg>"""

ICON_MATERIALS = """<svg viewBox="0 0 40 40" width="32" height="32" aria-hidden="true">
  <ellipse cx="20" cy="34" rx="13" ry="4.5" fill="rgba(58,46,38,.10)"/>
  <polygon points="9,26 20,32 31,26 20,20" fill="#ece4d5" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <path d="M13,26 A7,3.5 0 0 0 27,26 L22,14 L22,8 L18,8 L18,14 Z" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3" stroke-linejoin="round"/>
  <line x1="15.5" y1="22" x2="24.5" y2="22" stroke="#8f7d69" stroke-width="1"/>
</svg>"""

# ── 6 Mini-Illustrations for the 6 Hard Limits (Slide 4) ──
MINI_NOISE = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/><polyline fill="none" stroke="#8f7d69" stroke-width="1.3" points="8,24 18,9 28,39 38,12 48,38 58,10 68,36 78,14 88,37 98,11 108,35 118,13 128,38 138,10 148,36 158,15 172,24"/><path d="M8 26 Q 48 14, 90 24 T 172 24" fill="none" stroke="#211a16" stroke-width="2"/></svg>"""
MINI_WALL = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#f4ede1" stroke="#9b4019" stroke-width="1.5"/><line x1="16" y1="8" x2="16" y2="42" stroke="#9b4019" stroke-width="2" stroke-dasharray="3 2"/><line x1="164" y1="8" x2="164" y2="42" stroke="#9b4019" stroke-width="2" stroke-dasharray="3 2"/><path d="M16 38 Q 90 12, 164 38" fill="none" stroke="#211a16" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M16 20 Q 90 -2, 164 20" fill="none" stroke="#9b4019" stroke-width="2"/></svg>"""
MINI_SPIKE = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/><line x1="12" y1="36" x2="168" y2="14" stroke="#211a16" stroke-width="2"/><line x1="12" y1="32" x2="168" y2="30" stroke="#8f7d69" stroke-width="1.5" stroke-dasharray="6 4"/><g fill="#3a2e26"><circle cx="24" cy="34" r="2.5"/><circle cx="48" cy="31" r="2.5"/><circle cx="74" cy="27" r="2.5"/><circle cx="100" cy="24" r="2.5"/><circle cx="126" cy="20" r="2.5"/></g><circle cx="154" cy="40" r="3.8" fill="#211a16" stroke="#fbf8f2" stroke-width="1"/></svg>"""
MINI_WATERBED = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/><line x1="10" y1="26" x2="170" y2="26" stroke="#8f7d69" stroke-width="1" stroke-dasharray="3 3"/><path d="M10 38 C 45 38, 70 34, 92 26 C 115 16, 132 6, 148 16 C 158 22, 165 25, 170 26" fill="none" stroke="#211a16" stroke-width="2"/><path d="M92 26 C 115 16, 132 6, 148 16 C 158 22, 165 25, 170 26 Z" fill="#ece4d5" stroke="#8f7d69" stroke-width="1"/></svg>"""
MINI_ANCHORS = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/><g stroke="#dccfba" stroke-width="1"><line x1="20" y1="12" x2="160" y2="12"/><line x1="20" y1="24" x2="160" y2="24"/><line x1="20" y1="36" x2="160" y2="36"/><line x1="40" y1="8" x2="40" y2="40"/><line x1="80" y1="8" x2="80" y2="40"/><line x1="120" y1="8" x2="120" y2="40"/></g><g fill="#211a16"><circle cx="40" cy="24" r="3.6"/><circle cx="80" cy="12" r="3.6"/><circle cx="120" cy="36" r="3.6"/><circle cx="145" cy="24" r="3.6"/></g></svg>"""
MINI_TRACKER = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/><path d="M12 34 C 55 32, 110 20, 168 12" fill="none" stroke="#211a16" stroke-width="2"/><path d="M12 34 C 55 35, 110 38, 168 41" fill="none" stroke="#8f7d69" stroke-width="1.6" stroke-dasharray="6 4"/><g fill="#54493f"><circle cx="48" cy="28" r="2.4"/><circle cx="96" cy="21" r="2.4"/><circle cx="142" cy="14" r="2.4"/></g></svg>"""

# ── Handcrafted Bespoke House-Style Drafting Drawings (Zero Gradients, Zero #fff) ──

SVG_COVER_ART = """
<svg viewBox="0 0 470 330" role="img" aria-label="Isometric server-hall cooling block paired with hard safety wall curve" style="width:100%;height:auto;display:block">
  <!-- Drafting plate border (6px radius, 1.5px ink) -->
  <rect x="4" y="4" width="462" height="322" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <!-- Hairline coordinate grid -->
  <g stroke="#dccfba" stroke-width="1">
    <line x1="28" y1="84" x2="442" y2="84"/><line x1="28" y1="138" x2="442" y2="138"/>
    <line x1="28" y1="192" x2="442" y2="192"/><line x1="28" y1="246" x2="442" y2="246"/>
    <line x1="96" y1="36" x2="96" y2="262"/><line x1="184" y1="36" x2="184" y2="262"/>
    <line x1="272" y1="36" x2="272" y2="262"/><line x1="360" y1="36" x2="360" y2="262"/>
  </g>
  <!-- Hard physical wall band (ONE rust focus on cover) -->
  <rect x="28" y="34" width="414" height="40" rx="4" fill="rgba(155,64,25,.12)" stroke="#9b4019" stroke-width="1"/>
  <line x1="28" y1="74" x2="442" y2="74" stroke="#9b4019" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="38" y="51" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">HARD SAFETY WALL (LIMIT)</text>
  <text x="38" y="65" font-size="10" font-family="'Inter Tight', sans-serif" fill="#54493f">Thermal or force ceiling</text>

  <!-- Unchecked AI breaching wall (dashed = worked out / unverified) -->
  <path d="M28 236 C96 212, 146 118, 202 60 C236 32, 290 124, 344 108" fill="none" stroke="#9b4019" stroke-width="2" stroke-dasharray="6 4"/>
  <circle cx="202" cy="60" r="4.5" fill="#9b4019"/>
  <line x1="206" y1="58" x2="254" y2="58" stroke="#9b4019" stroke-width="1.2"/>
  <rect x="254" y="45" width="176" height="22" rx="4" fill="#fbf8f2" stroke="#9b4019" stroke-width="1.2"/>
  <text x="264" y="60" font-size="10.5" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#9b4019">Unchecked AI crosses wall</text>

  <!-- Verified Espresso curve hugging safely below wall (solid = sourced/verified) -->
  <path d="M28 236 C110 208, 166 122, 232 94 C288 80, 324 88, 354 88" fill="none" stroke="#211a16" stroke-width="2.6"/>
  <g fill="#fbf8f2" stroke="#211a16" stroke-width="1.8">
    <circle cx="96" cy="202" r="4"/><circle cx="164" cy="138" r="4"/><circle cx="232" cy="94" r="4.5"/>
    <circle cx="298" cy="86" r="4"/><circle cx="354" cy="88" r="4"/>
  </g>

  <!-- 2.5D Isometric AI Hardware / Cooling Block (right side, exact 3-face shading) -->
  <ellipse cx="394" cy="238" rx="48" ry="15" fill="rgba(58,46,38,.10)"/>
  <!-- Left face (#ece4d5) -->
  <polygon points="348,184 394,210 394,244 348,218" fill="#ece4d5" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <!-- Right face (#dccfba) -->
  <polygon points="440,184 394,210 394,244 440,218" fill="#dccfba" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <!-- Top face (#fbf8f2) -->
  <polygon points="394,158 440,184 394,210 348,184" fill="#fbf8f2" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <!-- Highlight top rim (#fffdf8) -->
  <polyline points="349,183 394,209 439,183" fill="none" stroke="#fffdf8" stroke-width="1"/>
  <!-- Rack louver seams (#8f7d69) -->
  <g stroke="#8f7d69" stroke-width="1">
    <line x1="358" y1="194" x2="358" y2="220"/><line x1="370" y1="201" x2="370" y2="227"/><line x1="382" y1="208" x2="382" y2="234"/>
    <line x1="406" y1="208" x2="406" y2="234"/><line x1="418" y1="201" x2="418" y2="227"/><line x1="430" y1="194" x2="430" y2="220"/>
  </g>
  <!-- Dark espresso rooftop chiller unit -->
  <polygon points="374,173 394,184 394,193 374,182" fill="#3a2e26" stroke="#211a16" stroke-width="1.2" stroke-linejoin="round"/>
  <polygon points="414,173 394,184 394,193 414,182" fill="#2e241e" stroke="#211a16" stroke-width="1.2" stroke-linejoin="round"/>
  <polygon points="394,162 414,173 394,184 374,173" fill="#4a3b31" stroke="#211a16" stroke-width="1.2" stroke-linejoin="round"/>
  <!-- Leader line from verified curve to isometric hardware -->
  <polyline points="354,88 394,88 394,154" fill="none" stroke="#54493f" stroke-width="1.2" stroke-dasharray="3 3"/>
  <circle cx="394" cy="154" r="2.5" fill="#211a16"/>

  <!-- Callout box on paper -->
  <rect x="34" y="160" width="232" height="52" rx="6" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/>
  <text x="46" y="180" font-size="12" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Hard-Wall Verified System</text>
  <text x="46" y="198" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">Milliseconds · 0 wall crossings</text>

  <!-- Drafting-sheet title block (exact guide-kit style) -->
  <rect x="28" y="274" width="414" height="38" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/>
  <line x1="176" y1="274" x2="176" y2="312" stroke="#211a16" stroke-width="1"/>
  <line x1="256" y1="274" x2="256" y2="312" stroke="#211a16" stroke-width="1"/>
  <line x1="342" y1="274" x2="342" y2="312" stroke="#211a16" stroke-width="1"/>
  <g font-family="'JetBrains Mono', monospace">
    <text x="36" y="288" font-size="9.5" fill="#54493f">DWG</text><text x="36" y="303" font-size="11" font-weight="500" fill="#211a16">FP-KEY-2026</text>
    <text x="184" y="288" font-size="9.5" fill="#54493f">REV</text><text x="184" y="303" font-size="11" font-weight="500" fill="#211a16">B</text>
    <text x="264" y="288" font-size="9.5" fill="#54493f">TESTS</text><text x="264" y="303" font-size="11" font-weight="500" fill="#211a16">15 / 15</text>
    <text x="350" y="288" font-size="9.5" fill="#54493f">DATE</text><text x="350" y="303" font-size="11" font-weight="500" fill="#211a16">DEC 2026</text>
  </g>
</svg>
"""

SVG_TEXT_VS_PHYSICAL = """
<svg viewBox="0 0 880 280" role="img" aria-label="Text AI versus Physical-World AI diagram" style="width:100%;height:auto;display:block">
  <!-- Left Card: Text AI (neutral paper + hairline) -->
  <rect x="4" y="6" width="420" height="268" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>
  <rect x="22" y="22" width="136" height="22" rx="4" fill="#ece4d5" stroke="#dccfba" stroke-width="1"/>
  <text x="34" y="37" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">TEXT &amp; WORD AI</text>
  <text x="22" y="74" font-size="21" font-family="'Fraunces', Georgia, serif" font-weight="400" fill="#211a16">Mistakes are cheap to fix</text>
  <rect x="22" y="90" width="384" height="42" rx="6" fill="#fbf8f2" stroke="#dccfba" stroke-width="1"/>
  <text x="36" y="116" font-size="13" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#54493f">Wrong word  →  Tap edit  →  Fixed in 2 seconds</text>
  <g font-family="'Inter Tight', sans-serif" font-size="13.5" fill="#54493f">
    <circle cx="32" cy="160" r="3" fill="#8f7d69"/><text x="46" y="164">Billions of written pages already exist on the web.</text>
    <circle cx="32" cy="190" r="3" fill="#8f7d69"/><text x="46" y="194">No physical heat, pressure, or collision walls.</text>
    <circle cx="32" cy="220" r="3" fill="#8f7d69"/><text x="46" y="224">Waiting two extra seconds for an answer rarely hurts.</text>
  </g>
  <text x="22" y="254" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">Cost of a 1% slip: near zero · Instant retry</text>

  <!-- Center hairline divider -->
  <line x1="432" y1="140" x2="448" y2="140" stroke="#211a16" stroke-width="1.5"/>

  <!-- Right Card: Physical AI (ONE rust focus on slide) -->
  <rect x="456" y="6" width="420" height="268" rx="6" fill="#fbf8f2" stroke="#9b4019" stroke-width="2"/>
  <rect x="474" y="22" width="162" height="22" rx="4" fill="rgba(155,64,25,.12)" stroke="#9b4019" stroke-width="1"/>
  <text x="486" y="37" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">PHYSICAL-WORLD AI</text>
  <text x="474" y="74" font-size="21" font-family="'Fraunces', Georgia, serif" font-weight="400" fill="#211a16">A 1% slip breaks <tspan font-style="italic" fill="#9b4019">real hardware</tspan></text>
  <rect x="474" y="90" width="384" height="42" rx="6" fill="rgba(155,64,25,.12)" stroke="#9b4019" stroke-width="1"/>
  <text x="488" y="116" font-size="13" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#9b4019">Wrong command  →  Overheated rack / tripped grid</text>
  <g font-family="'Inter Tight', sans-serif" font-size="13.5" fill="#211a16">
    <circle cx="484" cy="160" r="3" fill="#9b4019"/><text x="498" y="164">Real sensors shake, drop out, or get jammed.</text>
    <circle cx="484" cy="190" r="3" fill="#9b4019"/><text x="498" y="194">Heat, force, and energy rules cannot be negotiated.</text>
    <circle cx="484" cy="220" r="3" fill="#9b4019"/><text x="498" y="224">Slow simulators arrive late; fast guesses drift off.</text>
  </g>
  <text x="474" y="254" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">Cost of a 1% slip: $1M–$100M+ · Hard walls required</text>
</svg>
"""

SVG_SOTA_TRAJECTORY = """
<svg viewBox="0 0 880 310" role="img" aria-label="Five stages of Physical-World AI from 2018 to 2028" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="302" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>
  <line x1="78" y1="250" x2="838" y2="250" stroke="#211a16" stroke-width="1.5"/>
  <line x1="78" y1="36" x2="78" y2="250" stroke="#211a16" stroke-width="1.5"/>
  <text x="458" y="290" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">FIVE STAGES OF FIELD PROGRESS (2018 → 2028)</text>
  <text x="24" y="144" text-anchor="middle" transform="rotate(-90 24 144)" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">REAL-WORLD READINESS</text>

  <g stroke="#dccfba" stroke-width="1">
    <line x1="78" y1="80" x2="838" y2="80"/><line x1="78" y1="136" x2="838" y2="136"/><line x1="78" y1="192" x2="838" y2="192"/>
  </g>

  <!-- Curve 1: Speed (dashed = worked out) -->
  <path d="M135 230 C235 158, 325 106, 455 84 C585 66, 690 60, 775 56" fill="none" stroke="#8f7d69" stroke-width="2" stroke-dasharray="6 4"/>
  <!-- Curve 2: Physical Safety & Wall Guarantees (solid = sourced) -->
  <path d="M135 76 C220 194, 310 188, 455 154 C585 122, 680 86, 775 58" fill="none" stroke="#211a16" stroke-width="2.6"/>

  <g font-family="'Inter Tight', sans-serif">
    <circle cx="135" cy="230" r="4.5" fill="#8f7d69"/><circle cx="135" cy="76" r="4.5" fill="#211a16"/>
    <text x="135" y="270" text-anchor="middle" font-size="12" font-weight="500" fill="#211a16">Full Grid Math</text>
    <text x="135" y="64" text-anchor="middle" font-size="11" fill="#54493f">Safe, hours per run</text>

    <circle cx="290" cy="126" r="4.5" fill="#8f7d69"/><circle cx="290" cy="192" r="4.5" fill="#54493f"/>
    <text x="290" y="270" text-anchor="middle" font-size="12" font-weight="500" fill="#211a16">Pure Pattern AI</text>
    <text x="290" y="210" text-anchor="middle" font-size="11" fill="#54493f">Fast, breaks rules</text>

    <circle cx="455" cy="84" r="4.5" fill="#8f7d69"/><circle cx="455" cy="154" r="4.5" fill="#54493f"/>
    <text x="455" y="270" text-anchor="middle" font-size="12" font-weight="500" fill="#211a16">Soft-Penalty AI</text>
    <text x="455" y="172" text-anchor="middle" font-size="11" fill="#54493f">58% hidden wall error</text>

    <circle cx="620" cy="66" r="4.5" fill="#8f7d69"/><circle cx="620" cy="110" r="4.5" fill="#211a16"/>
    <text x="620" y="270" text-anchor="middle" font-size="12" font-weight="500" fill="#211a16">Shape Maps</text>
    <text x="620" y="128" text-anchor="middle" font-size="11" fill="#54493f">1,000×–1M× faster</text>

    <!-- ONE rust focus on slide: Hard-Wall Models target box -->
    <rect x="698" y="30" width="150" height="60" rx="6" fill="rgba(155,64,25,.12)" stroke="#9b4019" stroke-width="2"/>
    <circle cx="775" cy="57" r="6" fill="#9b4019"/>
    <text x="773" y="81" text-anchor="middle" font-size="10.5" font-weight="500" font-family="'JetBrains Mono', monospace" fill="#9b4019">NEXT STEP</text>
    <text x="775" y="270" text-anchor="middle" font-size="12" font-weight="500" fill="#9b4019">Hard-Wall Models</text>
  </g>

  <rect x="92" y="16" width="450" height="26" rx="4" fill="#fbf8f2" stroke="#dccfba"/>
  <line x1="104" y1="29" x2="126" y2="29" stroke="#8f7d69" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="134" y="33" font-size="11.5" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#54493f">Decision Speed</text>
  <line x1="238" y1="29" x2="260" y2="29" stroke="#211a16" stroke-width="2.6"/>
  <text x="268" y="33" font-size="11.5" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Physical Safety &amp; Hard Wall Guarantees</text>
</svg>
"""

SVG_QUADRANT = """
<svg viewBox="0 0 880 326" role="img" aria-label="2x2 Unclaimed Quadrant: Real-Time Speed versus Hard Physical Guarantees" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="318" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>
  <!-- Quadrant fills using exact paper / sand / focus-tint tokens -->
  <rect x="90" y="26" width="375" height="128" fill="#fbf8f2"/>
  <rect x="465" y="26" width="375" height="128" fill="rgba(155,64,25,.12)"/>
  <rect x="90" y="154" width="375" height="128" fill="#f4ede1"/>
  <rect x="465" y="154" width="375" height="128" fill="#ece4d5"/>

  <line x1="465" y1="26" x2="465" y2="282" stroke="#8f7d69" stroke-width="1.5" stroke-dasharray="6 4"/>
  <line x1="90" y1="154" x2="840" y2="154" stroke="#8f7d69" stroke-width="1.5" stroke-dasharray="6 4"/>
  <rect x="90" y="26" width="750" height="256" fill="none" stroke="#211a16" stroke-width="1.5"/>

  <text x="465" y="308" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">DECISION SPEED (HOURS → MILLISECONDS) →</text>
  <text x="28" y="154" text-anchor="middle" transform="rotate(-90 28 154)" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">HARD PHYSICAL GUARANTEES →</text>

  <text x="106" y="46" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">SAFE BUT TOO SLOW</text>
  <text x="824" y="46" text-anchor="end" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">OPEN TARGET ZONE</text>
  <text x="106" y="270" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">MANUAL HAND TUNING</text>
  <text x="824" y="270" text-anchor="end" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">FAST BUT SILENTLY BREAKS LIMITS</text>

  <!-- Legacy Solvers -->
  <circle cx="195" cy="88" r="22" fill="#ece4d5" stroke="#8f7d69" stroke-width="1.2"/><circle cx="195" cy="88" r="6" fill="#211a16"/>
  <text x="226" y="84" font-size="13" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Old Grid Simulators</text>
  <text x="226" y="102" font-size="11.5" font-family="'Inter Tight', sans-serif" fill="#54493f">Ansys / Siemens / OpenFOAM (hours–days)</text>

  <!-- Pure Pattern / Soft-Penalty AI -->
  <circle cx="655" cy="212" r="22" fill="#fbf8f2" stroke="#8f7d69" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="655" cy="212" r="6" fill="#54493f"/>
  <text x="655" y="180" text-anchor="middle" font-size="13" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Pure Pattern &amp; Soft-Penalty AI</text>
  <text x="655" y="250" text-anchor="middle" font-size="11.5" font-family="'Inter Tight', sans-serif" fill="#54493f">Fast, but 58% hidden error when walls slip</text>

  <!-- First-Gen Surrogates -->
  <circle cx="566" cy="140" r="18" fill="#fbf8f2" stroke="#8f7d69" stroke-width="1.2"/><circle cx="566" cy="140" r="5.5" fill="#3a2e26"/>
  <text x="592" y="136" font-size="12.5" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Fast AI Models &amp; Robot Brains</text>
  <text x="592" y="152" font-size="11" font-family="'Inter Tight', sans-serif" fill="#54493f">Fast answers; weak edge &amp; drift checks</text>

  <!-- ONE rust focus on slide: Hard-Wall Self-Checking Models -->
  <circle cx="766" cy="86" r="28" fill="#fbf8f2" stroke="#9b4019" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="766" cy="86" r="7.5" fill="#9b4019"/>
  <text x="726" y="76" text-anchor="end" font-size="15" font-family="'Fraunces', Georgia, serif" font-weight="400" fill="#211a16">Hard-Wall,</text>
  <text x="726" y="96" text-anchor="end" font-size="15" font-family="'Fraunces', Georgia, serif" font-style="italic" font-weight="400" fill="#9b4019">Self-Checking Models</text>
  <text x="726" y="114" text-anchor="end" font-size="11" font-family="'JetBrains Mono', monospace" fill="#9b4019">ms speed · 0 breaches · proven bounds</text>
</svg>
"""

SVG_VERTICAL_1_2_CHART = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/>
  <text x="12" y="20" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">COOLING REACTION DELAY IN PRODUCTION</text>
  <text x="12" y="44" font-size="11" font-family="'Inter Tight', sans-serif" fill="#54493f">Old Chiller Loop</text>
  <rect x="116" y="34" width="196" height="12" rx="2" fill="#ece4d5" stroke="#54493f" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="318" y="44" font-size="10.5" font-family="'JetBrains Mono', monospace" fill="#54493f">Minutes</text>
  <text x="12" y="70" font-size="11" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Early-Power Control</text>
  <rect x="116" y="60" width="28" height="12" rx="2" fill="#211a16"/>
  <text x="150" y="70" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">&lt; 10 sec (+10–15% output)</text>
</svg>
"""

SVG_VERTICAL_2_CHART = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/>
  <text x="12" y="20" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">DAILY FLIGHTS HIT BY GPS JAMMING (~5× SURGE)</text>
  <text x="12" y="44" font-size="11" font-family="'Inter Tight', sans-serif" fill="#54493f">Early 2024</text>
  <rect x="112" y="34" width="44" height="12" rx="2" fill="#ece4d5" stroke="#211a16" stroke-width="1.2"/>
  <text x="164" y="44" font-size="10.5" font-family="'JetBrains Mono', monospace" fill="#54493f">~300 / day</text>
  <text x="12" y="70" font-size="11" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">2025–2026</text>
  <rect x="112" y="60" width="206" height="12" rx="2" fill="#9b4019"/>
  <text x="324" y="70" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">1,500+</text>
</svg>
"""

SVG_VERTICAL_3_CHART = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/>
  <text x="12" y="20" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">HEAT ERROR WITH WEAK VS. HARD WALLS</text>
  <text x="12" y="44" font-size="11" font-family="'Inter Tight', sans-serif" fill="#54493f">Weak Wall Weight</text>
  <rect x="124" y="34" width="184" height="12" rx="2" fill="#9b4019"/>
  <text x="314" y="44" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">58.2% err</text>
  <text x="12" y="70" font-size="11" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Hard Wall Enforced</text>
  <rect x="124" y="60" width="8" height="12" rx="2" fill="#211a16"/>
  <text x="138" y="70" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">0.066% err (877× cleaner)</text>
</svg>
"""

SVG_VERTICAL_4_CHART = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/>
  <text x="12" y="20" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">$61B ACROSS 17 BILLION-DOLLAR ROBOT FIRMS</text>
  <rect x="12" y="34" width="86" height="20" rx="2" fill="#3a2e26"/>
  <rect x="102" y="34" width="70" height="20" rx="2" fill="#54493f"/>
  <rect x="176" y="34" width="192" height="20" rx="2" fill="#ece4d5" stroke="#211a16" stroke-width="1"/>
  <text x="55" y="48" text-anchor="middle" font-size="9.5" font-family="'JetBrains Mono', monospace" fill="#fbf8f2" font-weight="500">Skild $14B+</text>
  <text x="137" y="48" text-anchor="middle" font-size="9.5" font-family="'JetBrains Mono', monospace" fill="#fbf8f2" font-weight="500">PI $11.5B</text>
  <text x="272" y="48" text-anchor="middle" font-size="9.5" font-family="'JetBrains Mono', monospace" fill="#211a16" font-weight="500">15 Other Leaders ($35.5B)</text>
  <text x="12" y="72" font-size="10" font-family="'Inter Tight', sans-serif" fill="#54493f">Source: LeadWave Nov 2026 · Skild reports $100M+ yearly sales across 60+ buyers</text>
</svg>
"""

SVG_VERTICAL_5_FLOW = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/>
  <text x="12" y="20" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">WEATHER SENSING &amp; STEERING LOOP</text>
  <rect x="12" y="34" width="96" height="36" rx="6" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/><text x="60" y="56" text-anchor="middle" font-size="11" font-weight="500" fill="#211a16">Satellites</text>
  <line x1="108" y1="52" x2="138" y2="52" stroke="#211a16" stroke-width="1.5"/>
  <rect x="138" y="34" width="104" height="36" rx="6" fill="#3a2e26"/><text x="190" y="56" text-anchor="middle" font-size="11" font-weight="500" fill="#fbf8f2">Fast Storm Map</text>
  <line x1="242" y1="52" x2="272" y2="52" stroke="#211a16" stroke-width="1.5"/>
  <rect x="272" y="34" width="96" height="36" rx="6" fill="rgba(155,64,25,.12)" stroke="#9b4019" stroke-width="1.5"/><text x="320" y="56" text-anchor="middle" font-size="11" font-weight="500" fill="#9b4019">Steer Sensors</text>
</svg>
"""

SVG_VERTICAL_6_FLOW = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/>
  <text x="12" y="20" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">FROM SOFTWARE IDEA TO REAL LAB MATERIAL</text>
  <rect x="12" y="34" width="96" height="36" rx="6" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/><text x="60" y="56" text-anchor="middle" font-size="11" font-weight="500" fill="#211a16">3D Shape Lock</text>
  <line x1="108" y1="52" x2="138" y2="52" stroke="#211a16" stroke-width="1.5"/>
  <rect x="138" y="34" width="104" height="36" rx="6" fill="#3a2e26"/><text x="190" y="56" text-anchor="middle" font-size="11" font-weight="500" fill="#fbf8f2">Wet-Lab Test</text>
  <line x1="242" y1="52" x2="272" y2="52" stroke="#211a16" stroke-width="1.5"/>
  <rect x="272" y="34" width="96" height="36" rx="6" fill="#ece4d5" stroke="#211a16" stroke-width="1.3"/><text x="320" y="56" text-anchor="middle" font-size="11" font-weight="500" fill="#211a16">Repeat Orders</text>
</svg>
"""

SVG_PATENT_CHARTS = """
<svg viewBox="0 0 880 282" role="img" aria-label="Verified PatSnap patent filings, concentration donut, and patent group overlap" style="width:100%;height:auto;display:block">
  <!-- Panel 1: Annual Filings Bar Chart -->
  <rect x="4" y="4" width="315" height="272" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>
  <text x="20" y="28" font-size="13" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Annual Published Filings (+1,400%)</text>
  <text x="20" y="44" font-size="10.5" font-family="'JetBrains Mono', monospace" fill="#54493f">PatSnap Fluid-AI Dataset · 81 records</text>
  <g font-family="'JetBrains Mono', monospace" font-size="11" text-anchor="middle">
    <line x1="24" y1="224" x2="298" y2="224" stroke="#211a16" stroke-width="1.3"/>
    <rect x="34" y="218" width="30" height="6" rx="1" fill="#ece4d5" stroke="#211a16" stroke-width="1.2"/>
    <text x="49" y="211" fill="#54493f">1</text>
    <text x="49" y="242" fill="#54493f">2021</text>

    <rect x="104" y="162" width="34" height="62" rx="1" fill="#54493f"/>
    <text x="121" y="155" fill="#211a16" font-weight="500">15</text>
    <text x="121" y="242" fill="#54493f">2024</text>

    <rect x="176" y="74" width="36" height="150" rx="1" fill="#9b4019"/>
    <text x="194" y="67" fill="#9b4019" font-weight="500">36</text>
    <text x="194" y="242" fill="#9b4019" font-weight="500">2025</text>

    <rect x="248" y="162" width="34" height="62" rx="1" fill="#ece4d5" stroke="#211a16" stroke-width="1.3" stroke-dasharray="6 4"/>
    <text x="265" y="155" fill="#211a16">15*</text>
    <text x="265" y="242" fill="#54493f">2026*</text>
  </g>
  <text x="20" y="264" font-size="10" font-family="'Inter Tight', sans-serif" fill="#54493f">*Partial year (dashed); ~18-month lag hides recent filings.</text>

  <!-- Panel 2: Assignee Concentration Donut -->
  <rect x="331" y="4" width="256" height="272" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>
  <text x="347" y="28" font-size="13" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">No Single Owner Yet</text>
  <text x="347" y="44" font-size="10.5" font-family="'JetBrains Mono', monospace" fill="#54493f">Share of all 81 published filings</text>
  <circle cx="459" cy="140" r="54" fill="none" stroke="#dccfba" stroke-width="20"/>
  <circle cx="459" cy="140" r="54" fill="none" stroke="#211a16" stroke-width="20" stroke-dasharray="226.3 339.3" transform="rotate(-90 459 140)"/>
  <circle cx="459" cy="140" r="54" fill="none" stroke="#8f7d69" stroke-width="20" stroke-dasharray="71.3 339.3" stroke-dashoffset="-226.3" transform="rotate(-90 459 140)"/>
  <text x="459" y="137" text-anchor="middle" font-size="24" font-family="'Fraunces', Georgia, serif" font-weight="400" fill="#211a16">66.7%</text>
  <text x="459" y="154" text-anchor="middle" font-size="9.5" font-family="'JetBrains Mono', monospace" fill="#54493f">SMALL ENTRANTS</text>
  <g font-family="'Inter Tight', sans-serif" font-size="11.5">
    <rect x="350" y="218" width="10" height="10" rx="2" fill="#8f7d69"/><text x="366" y="227" fill="#211a16">Top 5 Owners: 21.0%</text>
    <rect x="350" y="240" width="10" height="10" rx="2" fill="#211a16"/><text x="366" y="249" fill="#211a16">Small Entrants: 66.7%</text>
  </g>

  <!-- Panel 3: Patent Group Overlap & Region -->
  <rect x="599" y="4" width="277" height="272" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>
  <text x="615" y="28" font-size="13" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Where Filings Cluster Today</text>
  <text x="615" y="44" font-size="10.5" font-family="'JetBrains Mono', monospace" fill="#54493f">Patent Group Share &amp; Region</text>
  <g font-family="'Inter Tight', sans-serif" font-size="11.5">
    <text x="615" y="74" fill="#211a16" font-weight="500">Number Solvers (G06F)</text><text x="858" y="74" text-anchor="end" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">86.4%</text>
    <rect x="615" y="81" width="243" height="10" rx="2" fill="#ece4d5"/><rect x="615" y="81" width="210" height="10" rx="2" fill="#211a16"/>

    <text x="615" y="112" fill="#211a16" font-weight="500">Learning Math (G06N)</text><text x="858" y="112" text-anchor="end" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">85.2%</text>
    <rect x="615" y="119" width="243" height="10" rx="2" fill="#ece4d5"/><rect x="615" y="119" width="207" height="10" rx="2" fill="#3a2e26"/>

    <text x="615" y="150" fill="#211a16" font-weight="500">Image Data (G06T)</text><text x="858" y="150" text-anchor="end" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">12.3%</text>
    <rect x="615" y="157" width="243" height="10" rx="2" fill="#ece4d5"/><rect x="615" y="157" width="30" height="10" rx="2" fill="#54493f"/>

    <text x="615" y="188" fill="#211a16" font-weight="500">Chemistry &amp; Materials (G16C)</text><text x="858" y="188" text-anchor="end" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">9.9%</text>
    <rect x="615" y="195" width="243" height="10" rx="2" fill="#ece4d5"/><rect x="615" y="195" width="24" height="10" rx="2" fill="#8f7d69"/>
  </g>
  <rect x="615" y="220" width="243" height="44" rx="6" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/>
  <text x="625" y="238" font-size="11" font-family="'Inter Tight', sans-serif" font-weight="500" fill="#211a16">Region: 59 of 81 filed via China</text>
  <text x="625" y="254" font-size="10.5" font-family="'Inter Tight', sans-serif" fill="#54493f">US &amp; EU giants (e.g. Siemens) just starting</text>
</svg>
"""

SVG_PATENT_HEATMAP = """
<svg viewBox="0 0 880 282" role="img" aria-label="Patent density versus open unclaimed space heatmap" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="274" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>
  <g font-family="'JetBrains Mono', monospace" font-size="11" font-weight="500" fill="#54493f" text-anchor="middle">
    <text x="335" y="34">OFFLINE TRAINING</text>
    <text x="495" y="34">LIVE EDGE SPEED</text>
    <text x="655" y="34">HARD SAFETY WALLS</text>
    <text x="803" y="34">SELF-AUDIT CHECK</text>
  </g>
  <g font-family="'Inter Tight', sans-serif" font-size="13" font-weight="500" fill="#211a16">
    <text x="22" y="78">Fast Physics Models</text>
    <text x="22" y="136">Control &amp; Cooling</text>
    <text x="22" y="194">Sensing &amp; Navigation</text>
    <text x="22" y="252">Live Rule Finding</text>
  </g>
  <!-- Paper/dashed=Crowded, Sand=Early, Espresso=Wide Open, ONE rust outline on Hard Safety Walls column -->
  <rect x="576" y="44" width="158" height="228" rx="6" fill="none" stroke="#9b4019" stroke-width="2" stroke-dasharray="6 4"/>
  <!-- Row 1 -->
  <rect x="262" y="50" width="146" height="44" rx="4" fill="#fbf8f2" stroke="#8f7d69" stroke-dasharray="4 3"/><text x="335" y="76" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">CROWDED</text>
  <rect x="422" y="50" width="146" height="44" rx="4" fill="#ece4d5" stroke="#dccfba"/><text x="495" y="76" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">EARLY</text>
  <rect x="582" y="50" width="146" height="44" rx="4" fill="#3a2e26"/><text x="655" y="76" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#e3b98f">WIDE OPEN</text>
  <rect x="742" y="50" width="122" height="44" rx="4" fill="#3a2e26"/><text x="803" y="76" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#fbf8f2">WIDE OPEN</text>
  <!-- Row 2 -->
  <rect x="262" y="108" width="146" height="44" rx="4" fill="#ece4d5" stroke="#dccfba"/><text x="335" y="134" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">EARLY</text>
  <rect x="422" y="108" width="146" height="44" rx="4" fill="#ece4d5" stroke="#dccfba"/><text x="495" y="134" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">EARLY</text>
  <rect x="582" y="108" width="146" height="44" rx="4" fill="#3a2e26"/><text x="655" y="134" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#e3b98f">WIDE OPEN</text>
  <rect x="742" y="108" width="122" height="44" rx="4" fill="#3a2e26"/><text x="803" y="134" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#fbf8f2">WIDE OPEN</text>
  <!-- Row 3 -->
  <rect x="262" y="166" width="146" height="44" rx="4" fill="#fbf8f2" stroke="#8f7d69" stroke-dasharray="4 3"/><text x="335" y="192" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">CROWDED</text>
  <rect x="422" y="166" width="146" height="44" rx="4" fill="#ece4d5" stroke="#dccfba"/><text x="495" y="192" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">EARLY</text>
  <rect x="582" y="166" width="146" height="44" rx="4" fill="#3a2e26"/><text x="655" y="192" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#e3b98f">WIDE OPEN</text>
  <rect x="742" y="166" width="122" height="44" rx="4" fill="#3a2e26"/><text x="803" y="192" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#fbf8f2">WIDE OPEN</text>
  <!-- Row 4 -->
  <rect x="262" y="224" width="146" height="44" rx="4" fill="#ece4d5" stroke="#dccfba"/><text x="335" y="250" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" fill="#54493f">EARLY</text>
  <rect x="422" y="224" width="146" height="44" rx="4" fill="#3a2e26"/><text x="495" y="250" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#fbf8f2">WIDE OPEN</text>
  <rect x="582" y="224" width="146" height="44" rx="4" fill="#3a2e26"/><text x="655" y="250" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#e3b98f">WIDE OPEN</text>
  <rect x="742" y="224" width="122" height="44" rx="4" fill="#3a2e26"/><text x="803" y="250" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#fbf8f2">WIDE OPEN</text>
</svg>
"""

SVG_VERIFIED_PROOFS = """
<svg viewBox="0 0 880 300" role="img" aria-label="Seven measured improvements in reproducible tests" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="292" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>
  <!-- Drafting ruler ticks along baseline -->
  <line x1="370" y1="24" x2="370" y2="284" stroke="#211a16" stroke-width="1.2"/>
  <g font-family="'Inter Tight', sans-serif">
    <text x="22" y="44" font-size="12.5" font-weight="500" fill="#211a16">Smooth-Average Rule Finding (5% Noise)</text>
    <rect x="370" y="31" width="368" height="16" rx="2" fill="#211a16"/>
    <text x="748" y="44" font-size="12" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">2,455× lower err</text>

    <text x="22" y="84" font-size="12.5" font-weight="500" fill="#9b4019">Hard Wall Enforcement vs. Weak Weight</text>
    <rect x="370" y="71" width="322" height="16" rx="2" fill="#9b4019"/>
    <text x="702" y="84" font-size="12" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">877× lower err</text>

    <text x="22" y="124" font-size="12.5" font-weight="500" fill="#211a16">Plain Distance Fit Under 10% Broken Spikes</text>
    <rect x="370" y="111" width="248" height="16" rx="2" fill="#3a2e26"/>
    <text x="628" y="124" font-size="12" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">150× lower err</text>

    <text x="22" y="164" font-size="12.5" font-weight="500" fill="#211a16">8 Smart Anchor Spots vs. Full 200-Spot Grid</text>
    <rect x="370" y="151" width="182" height="16" rx="2" fill="#54493f"/>
    <text x="562" y="164" font-size="12" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">25× less work</text>

    <text x="22" y="204" font-size="12.5" font-weight="500" fill="#211a16">Self-Checking Tracker vs. Blind Forecast</text>
    <rect x="370" y="191" width="154" height="16" rx="2" fill="#54493f"/>
    <text x="534" y="204" font-size="12" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">14× tighter lock</text>

    <text x="22" y="244" font-size="12.5" font-weight="500" fill="#211a16">Smooth Fade Window vs. Sharp Cliff Cut</text>
    <rect x="370" y="231" width="148" height="16" rx="2" fill="#ece4d5" stroke="#211a16" stroke-width="1.3"/>
    <text x="528" y="244" font-size="12" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">13.7× sharper</text>

    <text x="22" y="280" font-size="12.5" font-weight="500" fill="#211a16">Following a Moving Wave vs. Fixed Camera</text>
    <rect x="370" y="267" width="110" height="16" rx="2" fill="#ece4d5" stroke="#211a16" stroke-width="1.3"/>
    <text x="490" y="280" font-size="12" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">4.97× capture (100%)</text>
  </g>
</svg>
"""

SVG_ARCHITECTURE_STACK = """
<svg viewBox="0 0 880 286" role="img" aria-label="2.5D isometric three-layer system architecture" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="278" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.5"/>

  <!-- Left: 2.5D Isometric 3-Slab Architectural Stack -->
  <ellipse cx="170" cy="250" rx="116" ry="26" fill="rgba(58,46,38,.10)"/>

  <!-- Bottom Slab (Dark Espresso + Rust Focus Rim = Hard Physical Walls) -->
  <polygon points="64,198 170,242 170,262 64,218" fill="#3a2e26" stroke="#9b4019" stroke-width="2" stroke-linejoin="round"/>
  <polygon points="276,198 170,242 170,262 276,218" fill="#2e241e" stroke="#9b4019" stroke-width="2" stroke-linejoin="round"/>
  <polygon points="170,154 276,198 170,242 64,198" fill="#4a3b31" stroke="#9b4019" stroke-width="2" stroke-linejoin="round"/>
  <text x="170" y="216" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#e3b98f">HARD WALLS</text>

  <!-- Middle Slab (Sand = Self-Checking Sensor & Noise Engine) -->
  <polygon points="64,132 170,176 170,196 64,152" fill="#ece4d5" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <polygon points="276,132 170,176 170,196 276,152" fill="#dccfba" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <polygon points="170,88 276,132 170,176 64,132" fill="#fbf8f2" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <text x="170" y="148" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">SENSOR CHECK</text>

  <!-- Top Slab (Warm Paper = Human Sign-Off & Proof Gate) -->
  <polygon points="64,66 170,110 170,128 64,84" fill="#ece4d5" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <polygon points="276,66 170,110 170,128 276,84" fill="#dccfba" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <polygon points="170,22 276,66 170,110 64,66" fill="#fbf8f2" stroke="#211a16" stroke-width="1.5" stroke-linejoin="round"/>
  <text x="170" y="70" text-anchor="middle" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">HUMAN SIGN-OFF</text>

  <!-- Drafting Leader Callouts (dot + elbow + spec card) -->
  <!-- Top leader -->
  <circle cx="276" cy="66" r="3" fill="#211a16"/>
  <polyline points="276,66 324,52 346,52" fill="none" stroke="#54493f" stroke-width="1.2"/>
  <rect x="348" y="22" width="504" height="66" rx="6" fill="#fbf8f2" stroke="#dccfba" stroke-width="1.3"/>
  <text x="364" y="44" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">TOP LAYER · HUMAN SIGN-OFF &amp; PROOF GATE</text>
  <text x="364" y="68" font-size="13.5" font-family="'Inter Tight', sans-serif" fill="#211a16">Plain-word records, exact break tests, and human approval before hardware runs</text>

  <!-- Middle leader -->
  <circle cx="276" cy="132" r="3" fill="#211a16"/>
  <polyline points="276,132 324,142 346,142" fill="none" stroke="#54493f" stroke-width="1.2"/>
  <rect x="348" y="108" width="504" height="66" rx="6" fill="#ece4d5" stroke="#dccfba" stroke-width="1.3"/>
  <text x="364" y="130" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">MIDDLE LAYER · SELF-CHECKING SENSOR &amp; NOISE ENGINE</text>
  <text x="364" y="154" font-size="13.5" font-family="'Inter Tight', sans-serif" fill="#211a16">Live drift alarms, spike-proof blending (150×), and smooth rule finding (2,455×)</text>

  <!-- Bottom leader (ONE rust focus) -->
  <circle cx="276" cy="198" r="3.5" fill="#9b4019"/>
  <polyline points="276,198 324,228 346,228" fill="none" stroke="#9b4019" stroke-width="1.5"/>
  <rect x="348" y="194" width="504" height="68" rx="6" fill="#3a2e26" stroke="#9b4019" stroke-width="1.8"/>
  <text x="364" y="216" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#e3b98f">FOUNDATION · HARD PHYSICAL WALLS &amp; FAST MATH</text>
  <text x="364" y="240" font-size="13.5" font-family="'Inter Tight', sans-serif" fill="#fbf8f2">Millisecond safety brakes (0 wall breaches), hard walls (877×), 8 anchors (25×)</text>
</svg>
"""

SVG_GTM_ROADMAP = """
<svg viewBox="0 0 880 240" role="img" aria-label="Three-step commercial rollout" style="width:100%;height:auto;display:block">
  <!-- First (ONE rust focus) -->
  <rect x="6" y="16" width="272" height="208" rx="6" fill="#fbf8f2" stroke="#9b4019" stroke-width="2"/>
  <rect x="22" y="32" width="96" height="22" rx="4" fill="rgba(155,64,25,.12)" stroke="#9b4019" stroke-width="1"/>
  <text x="70" y="47" text-anchor="middle" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">START NOW</text>
  <text x="22" y="82" font-size="18" font-family="'Fraunces', Georgia, serif" font-weight="400" fill="#211a16">Add a Safety Layer First</text>
  <text x="22" y="112" font-size="13" font-family="'Inter Tight', sans-serif" fill="#54493f">Sit in front of existing cooling,</text>
  <text x="22" y="130" font-size="13" font-family="'Inter Tight', sans-serif" fill="#54493f">robot, or simulation software.</text>
  <text x="22" y="156" font-size="13" font-family="'Inter Tight', sans-serif" fill="#54493f">Catch wall slips &amp; sensor drift</text>
  <text x="22" y="174" font-size="13" font-family="'Inter Tight', sans-serif" fill="#54493f">before real hardware trips.</text>
  <text x="22" y="206" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#9b4019">No hardware swap · 30-day trial</text>

  <line x1="278" y1="120" x2="304" y2="120" stroke="#211a16" stroke-width="1.5"/>

  <!-- Next -->
  <rect x="304" y="16" width="272" height="208" rx="6" fill="#ece4d5" stroke="#211a16" stroke-width="1.5"/>
  <rect x="320" y="32" width="96" height="22" rx="4" fill="#fbf8f2" stroke="#dccfba" stroke-width="1"/>
  <text x="368" y="47" text-anchor="middle" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#54493f">YEAR 1–2</text>
  <text x="320" y="82" font-size="18" font-family="'Fraunces', Georgia, serif" font-weight="400" fill="#211a16">Verified Fast Simulator</text>
  <text x="320" y="112" font-size="13" font-family="'Inter Tight', sans-serif" fill="#54493f">Replace slow grid runs with</text>
  <text x="320" y="130" font-size="13" font-family="'Inter Tight', sans-serif" fill="#54493f">hard-wall fast models.</text>
  <text x="320" y="156" font-size="13" font-family="'Inter Tight', sans-serif" fill="#54493f">Every answer ships with a live</text>
  <text x="320" y="174" font-size="13" font-family="'Inter Tight', sans-serif" fill="#54493f">error bound and break test.</text>
  <text x="320" y="206" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#211a16">Large contracts · Hard to copy</text>

  <line x1="576" y1="120" x2="602" y2="120" stroke="#211a16" stroke-width="1.5"/>

  <!-- Long Term (Espresso dark card + peach accent on dark) -->
  <rect x="602" y="16" width="272" height="208" rx="6" fill="#3a2e26" stroke="#211a16" stroke-width="1.5"/>
  <rect x="618" y="32" width="96" height="22" rx="4" fill="#2e241e" stroke="#54493f" stroke-width="1"/>
  <text x="666" y="47" text-anchor="middle" font-size="10.5" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#e3b98f">YEAR 3+</text>
  <text x="618" y="82" font-size="18" font-family="'Fraunces', Georgia, serif" font-weight="400" fill="#fbf8f2">Physical Operating Layer</text>
  <text x="618" y="112" font-size="13" font-family="'Inter Tight', sans-serif" fill="#ece4d5">Reading sensors, checking math,</text>
  <text x="618" y="130" font-size="13" font-family="'Inter Tight', sans-serif" fill="#ece4d5">and safe control across fleets</text>
  <text x="618" y="156" font-size="13" font-family="'Inter Tight', sans-serif" fill="#ece4d5">of power plants, server halls,</text>
  <text x="618" y="174" font-size="13" font-family="'Inter Tight', sans-serif" fill="#ece4d5">aircraft, and factory lines.</text>
  <text x="618" y="206" font-size="11" font-family="'JetBrains Mono', monospace" font-weight="500" fill="#e3b98f">Everyday plant software</text>
</svg>
"""


def build_html() -> str:
    slides: list[dict[str, str]] = [
        # SLIDE 1: COVER
        {
            "kicker": "PHYSICAL-WORLD AI · DECEMBER 2026",
            "title": "Physical-World AI Needs <em>Hard Walls</em>, Not Just Faster Guesses",
            "subhead": "A 1% mistake in text is a typo; in a server hall, aircraft, or factory, it breaks real hardware.",
            "notes": "Open by framing the shift from word-predicting AI to machine-controlling AI. Every number on this deck is pinned to a verified December 2026 source or a live reproducible test.",
            "body": f"""
            <div class="cover-grid">
              <div class="cover-left">
                <p class="lead">Plain everyday words anyone can follow. No advanced math assumed. Every market figure, startup milestone, patent trend, and lab test is tied to a verified source.</p>
                <div class="kpi-grid">
                  <div class="kpi"><div class="kpi-val guide-num">$803B–$828B</div><div class="kpi-lbl">2026 Top-5 AI Build Budget</div></div>
                  <div class="kpi"><div class="kpi-val guide-num">17 Leaders</div><div class="kpi-lbl">$61B Robot-Brain Value</div></div>
                  <div class="kpi"><div class="kpi-val guide-num">+1,400%</div><div class="kpi-lbl">Physics-AI Patent Surge</div></div>
                  <div class="kpi"><div class="kpi-val guide-num">15 / 15 Pass</div><div class="kpi-lbl">Reproducible Break Tests</div></div>
                </div>
                <div class="cover-links">
                  <a class="btn-solid" href="../index.html">Open Interactive Guide →</a>
                  <a class="btn-ghost" href="./index.html">Technical Deck</a>
                  <a class="btn-ghost" href="../guide/index.html">Overview</a>
                </div>
              </div>
              <div class="cover-right">{SVG_COVER_ART}</div>
            </div>
            """,
        },
        # SLIDE 2: THE REAL PROBLEM
        {
            "kicker": "THE PROBLEM",
            "title": "Word Software Can Retry for Free — <em>Physical Machines Cannot</em>",
            "subhead": "Old simulators take hours while unchecked AI drifts past heat, weight, and power limits.",
            "notes": "Focus on failure cost. Buyers ship a 99%-accurate word tool immediately, but a 99%-accurate cooling or flight controller still breaks expensive hardware.",
            "body": f"""
            {SVG_TEXT_VS_PHYSICAL}
            <div class="callout-bar">
              <strong>The Market Wall:</strong> Old step-by-step physics simulators take hours per run, while pure pattern-matching AI breaks the moment real heat, wind, or weight shifts outside past recordings.
            </div>
            """,
        },
        # SLIDE 3: WHERE RESEARCH IS HEADED
        {
            "kicker": "RESEARCH ARC · 2018 TO 2028",
            "title": "Ten Years of Physics AI Led to One Gap: <em>Speed With Guaranteed Walls</em>",
            "subhead": "Learned maps now run 1,000× to 1,000,000× faster, yet still need hard limits built inside.",
            "notes": "Walk left to right: Full Grid Math was accurate but slow; Pure Pattern AI was fast but broke physical laws; Soft-Penalty AI hid 58% wall errors; Shape Maps gave 1,000x speed; Hard-Wall Models build safety inside.",
            "body": f"""
            {SVG_SOTA_TRAJECTORY}
            <div class="three-col">
              <div class="mini-card"><strong>The Soft-Penalty Trap:</strong> Training charts look clean while large errors hide along physical walls.</div>
              <div class="mini-card"><strong>The Speed Leap:</strong> Shape-to-shape learned maps run 1,000× to 1,000,000× faster than full grids.</div>
              <div class="mini-card dark-card"><strong>What Wins Production:</strong> Hard physical walls + live drift alarms built directly into the solver and controller.</div>
            </div>
            """,
        },
        # SLIDE 4: SIX REASONS REAL-WORLD AI FAILS
        {
            "kicker": "SIX FAILURE MODES",
            "title": "Six Physical and Data Laws <em>Break Unchecked AI</em> in Real Plants",
            "subhead": "Noise, weak walls, broken spikes, shaking tradeoffs, slow grids, and blind trackers each fail in a measured way.",
            "notes": "Each card pairs a simple visual of the failure with the exact error measured in our reproducible tests.",
            "body": f"""
            <div class="six-grid">
              <div class="limit-card">{MINI_NOISE}<div class="tag">NOISY SENSORS</div><h4>Noisy Readings Explode</h4><p>Subtracting noisy neighbors blows up rule error to <strong>1,006.7%</strong>. Smooth averages cut it 2,455×.</p></div>
              <div class="limit-card focus-card">{MINI_WALL}<div class="tag focus-tag">SOFT WALLS</div><h4>Walls Hide Real Drift</h4><p>A tiny inside score (0.00059) still hides a <strong>58.18%</strong> real heat error when walls are weak.</p></div>
              <div class="limit-card">{MINI_SPIKE}<div class="tag">BROKEN SPIKES</div><h4>Bad Readings Pull Fits</h4><p>Just 10% broken readings pull squared-error lines off by <strong>75.02%</strong> vs. 0.50% for plain distance.</p></div>
              <div class="limit-card">{MINI_WATERBED}<div class="tag">CONTROL TRADEOFF</div><h4>Quieting One Speed Bulges Another</h4><p>Quieting slow shake on a tipping machine forces a hard <strong>3.081</strong> extra bulge elsewhere.</p></div>
              <div class="limit-card">{MINI_ANCHORS}<div class="tag">SLOW GRIDS</div><h4>Full Grids Stall Live Decisions</h4><p>Checking every spot slows flow 25×; checking 8 smart anchor spots keeps error at <strong>0.63%</strong>.</p></div>
              <div class="limit-card">{MINI_TRACKER}<div class="tag">BLIND CONFIDENCE</div><h4>Overconfident Trackers Ignore Fresh Data</h4><p>Trusting math 100% makes trackers ignore fresh GPS, drifting <strong>4.39</strong> vs. <strong>0.314</strong> when self-checked.</p></div>
            </div>
            """,
        },
        # SLIDE 5: 2x2 STRATEGIC QUADRANT
        {
            "kicker": "MARKET POSITION",
            "title": "Buyers Pay for Fast Decisions That <em>Cannot Silently Cross a Limit</em>",
            "subhead": "Old tools sit in the safe-but-slow corner; most new AI sits in the fast-but-unproven corner.",
            "notes": "Old vendors sit top-left (safe, slow). Most new AI startups sit bottom-right or middle-right (fast, uncertified). Top-right is the wide-open commercial target.",
            "body": f"""
            {SVG_QUADRANT}
            <div class="callout-bar dark-bar">
              <strong>The Buyer Truth:</strong> Energy, aerospace, defense, and factory buyers will not pay for speed alone — they pay for <em>fast decisions that cannot silently cross physical limits</em>.
            </div>
            """,
        },
        # SLIDE 6: SIX MARKETS
        {
            "kicker": "STARTUP LANDSCAPE",
            "title": "Six Physical Industries Are Racing to Replace <em>Slow Guesswork</em>",
            "subhead": "Cooling, GPS-free flight, part design, robotics, storm alerts, and new materials all face the same math wall.",
            "notes": "Give a crisp 30-second overview of all six markets before walking through each pair with verified data charts.",
            "body": f"""
            <div class="six-grid">
              <div class="vert-card"><div class="vert-ico">{ICON_ENERGY}</div><h4>Energy &amp; Cooling Control</h4><p><strong>Active:</strong> Phaidra, Camus Energy</p><p class="muted">Server-hall liquid cooling &amp; flexible grid power.</p></div>
              <div class="vert-card"><div class="vert-ico">{ICON_SENSING}</div><h4>Sensing &amp; GPS-Free Nav</h4><p><strong>Active:</strong> SandboxAQ, Q-CTRL, Gecko, Augury</p><p class="muted">Magnetic-map navigation &amp; climbing inspection robots.</p></div>
              <div class="vert-card"><div class="vert-ico">{ICON_SIM}</div><h4>Fast Engineering Simulation</h4><p><strong>Active:</strong> PhysicsX, Luminary Cloud, BeyondMath</p><p class="muted">Instant airflow, heat, and part strength checks.</p></div>
              <div class="vert-card"><div class="vert-ico">{ICON_ROBOT}</div><h4>Robotics &amp; Safe Motion</h4><p><strong>Active:</strong> Skild AI, Physical Intelligence, Figure</p><p class="muted">General robot brains for factories &amp; warehouses.</p></div>
              <div class="vert-card"><div class="vert-ico">{ICON_WEATHER}</div><h4>Weather &amp; Earth Systems</h4><p><strong>Active:</strong> Tomorrow.io, WindBorne, OroraTech</p><p class="muted">Satellite + AI extreme storm &amp; wildfire alerts.</p></div>
              <div class="vert-card"><div class="vert-ico">{ICON_MATERIALS}</div><h4>Materials &amp; Molecules</h4><p><strong>Active:</strong> CuspAI, Lila Sciences, Periodic, Orbital</p><p class="muted">Computer-designed battery liquids, chips &amp; filters.</p></div>
            </div>
            """,
        },
        # SLIDE 7: ENERGY & SENSING
        {
            "kicker": "ENERGY & SENSING",
            "title": "Cooling Lag Costs Server Output, While GPS Jamming Hits <em>1,500+ Flights Daily</em>",
            "subhead": "Early-power cooling reacts in under 10 seconds, and magnetic maps keep aircraft flying without satellites.",
            "notes": "Point to the two verified bar charts: Phaidra cut liquid-cooling delay from minutes to under 10 seconds, while GPS jamming hit 1,500+ flights every day.",
            "body": f"""
            <div class="two-col">
              <div class="deep-card">
                <div>
                  <div class="tag">ENERGY &amp; COOLING</div>
                  <h3>Stopping Heat Spikes Before They Build</h3>
                  <ul>
                    <li><strong>Phaidra:</strong> Reads live rack power early to steer liquid cooling (CoreWeave &amp; Applied Digital, Mar 2026) — boosting monthly AI output <strong>10%–15%</strong> without extra power lines.</li>
                    <li><strong>Camus Energy:</strong> Connects flexible server loads to power grids; joined the grid energy alliance with Google &amp; NVIDIA (Dec 2026).</li>
                  </ul>
                </div>
                {SVG_VERTICAL_1_2_CHART}
                <div class="gap-box"><strong>Missing Piece:</strong> Hard safety brakes wrapped around learned cooling agents so sudden power drops never trip heat or breaker walls.</div>
              </div>
              <div class="deep-card">
                <div>
                  <div class="tag">SENSING &amp; NAVIGATION</div>
                  <h3>Flying &amp; Inspecting When GPS Drops Out</h3>
                  <ul>
                    <li><strong>SandboxAQ &amp; Q-CTRL:</strong> Match Earth's magnetic field to maps when GPS is jammed; flight-tested on Northrop Grumman's unmanned aircraft (Sep 2026).</li>
                    <li><strong>Gecko Robotics ($1.25B, $354M raised) &amp; Augury:</strong> Wall-climbing inspection robots ($100M+ power-plant deal) &amp; machine vibration alerts.</li>
                  </ul>
                </div>
                {SVG_VERTICAL_2_CHART}
                <div class="gap-box"><strong>Missing Piece:</strong> Self-checking trackers that spot their own drift live (14× tighter lock) and ignore 10%+ broken sensor spikes (150× cleaner).</div>
              </div>
            </div>
            """,
        },
        # SLIDE 8: SIMULATION & ROBOTICS
        {
            "kicker": "SIMULATION & ROBOTICS",
            "title": "Fast Design Models and $61B Robot Brains Still Lack <em>Hard Safety Brakes</em>",
            "subhead": "Speed alone is not enough when a weak wall hides 58% heat error or a new weight triggers a collision.",
            "notes": "Highlight both the speed and the missing safety layer: fast simulators still need hard wall checks, and $61B of robot-brain startups still need hard contact brakes.",
            "body": f"""
            <div class="two-col">
              <div class="deep-card">
                <div>
                  <div class="tag">FAST SIMULATION</div>
                  <h3>Hardware Teams Cannot Wait Days Per Test</h3>
                  <ul>
                    <li><strong>PhysicsX:</strong> Pre-trained physics models claiming <strong>10,000×–1,000,000×</strong> faster runs than old grid tools, paired with embedded customer engineers.</li>
                    <li><strong>Luminary Cloud &amp; BeyondMath:</strong> Cloud fluid solvers + fast learned models (Feb 2026 Private Cloud) and 1,000× instant physics tools.</li>
                  </ul>
                </div>
                {SVG_VERTICAL_3_CHART}
                <div class="gap-box"><strong>Missing Piece:</strong> Hard-wall fast models checking only 8 smart anchor spots (25× less work) with a proven error bound on every answer.</div>
              </div>
              <div class="deep-card">
                <div>
                  <div class="tag">ROBOTICS &amp; MOTION</div>
                  <h3>Massive Capital — Still Missing Hard Contact Brakes</h3>
                  <ul>
                    <li><strong>Skild AI ($14B+):</strong> Raised $1.4B (Jan 2026), reports <strong>$100M+ yearly sales</strong> across 60+ buyers for its general robot brain.</li>
                    <li><strong>Physical Intelligence ($11.5B), Figure &amp; NVIDIA Cosmos:</strong> General control models trained on human video and simulated worlds.</li>
                  </ul>
                </div>
                {SVG_VERTICAL_4_CHART}
                <div class="gap-box"><strong>Missing Piece:</strong> A fast safety-brake layer sitting between any robot brain and its motors — guaranteeing zero collisions or force spikes on new weights.</div>
              </div>
            </div>
            """,
        },
        # SLIDE 9: WEATHER & MATERIALS
        {
            "kicker": "WEATHER & MATERIALS",
            "title": "Software Predictions Only Matter When Tied to <em>Real Satellites and Wet Labs</em>",
            "subhead": "Weather firms steer their own sensors, and materials firms build foundries to prove software ideas in real labs.",
            "notes": "Software predictions alone are never enough: winners pair fast physics models with real satellites, weather balloons, and automated wet labs.",
            "body": f"""
            <div class="two-col">
              <div class="deep-card">
                <div>
                  <div class="tag">WEATHER &amp; EARTH</div>
                  <h3>Extreme Storms &amp; Fires Move Faster Than Old Grids</h3>
                  <ul>
                    <li><strong>Tomorrow.io:</strong> Own satellites + radar + AI forecasts; picked by the U.S. weather agency (NOAA) for its national forecast center (Sep 2026).</li>
                    <li><strong>NVIDIA Earth-2, WindBorne, Atmo, Brightband &amp; OroraTech:</strong> Open weather models, smart balloons, and space thermal fire tracking (Dec 2026).</li>
                  </ul>
                </div>
                {SVG_VERTICAL_5_FLOW}
                <div class="gap-box"><strong>Missing Piece:</strong> Physics-checked extreme-storm forecasts paired with smart sensor steering (deciding where to aim the next balloon or satellite).</div>
              </div>
              <div class="deep-card">
                <div>
                  <div class="tag">MATERIALS &amp; MOLECULES</div>
                  <h3>Turning Software Ideas Into Real Factory Materials</h3>
                  <ul>
                    <li><strong>CuspAI ($580M raised, $3.0B–$5.6B est.):</strong> Launched its Materials Foundry (Jul 2026) with NVIDIA, Meta, Samsung, Hyundai, Henkel &amp; Applied Materials.</li>
                    <li><strong>Lila Sciences, Periodic Labs, Orbital &amp; SandboxAQ:</strong> Pairing computer molecule design with automated lab synthesis.</li>
                  </ul>
                </div>
                {SVG_VERTICAL_6_FLOW}
                <div class="gap-box"><strong>Missing Piece:</strong> Rotation-locked 3D predictors tied directly to real lab break-tests so early trials convert into repeat factory orders.</div>
              </div>
            </div>
            """,
        },
        # SLIDE 10: PATENT TRENDS
        {
            "kicker": "PATENT TRENDS",
            "title": "Physics-AI Patents Grew <em>+1,400% Since 2021</em>, Yet Two-Thirds Sit With Small Filers",
            "subhead": "No single company owns the field yet, and Western industrial leaders are only starting to file.",
            "notes": "Walk through all three verified PatSnap charts (Sep 2026): 1 to 15 to 36 filings, top-5 hold only 21%, and 59 of 81 are routed through China — leaving US/EU space wide open.",
            "body": f"""
            {SVG_PATENT_CHARTS}
            <div class="callout-bar dark-bar">
              <strong>What This Means:</strong> Two-thirds of all filings sit across small one- or two-patent entrants. Western industrial software giants (such as Siemens, <code>WO2025023920A1</code>, Jan 2025) are only beginning to file.
            </div>
            """,
        },
        # SLIDE 11: OPEN PATENT SPACE
        {
            "kicker": "OPEN PATENT SPACE",
            "title": "Offline Training Is Crowded — <em>Hard Walls and Live Self-Checks</em> Are Wide Open",
            "subhead": "Four unclaimed patent areas sit where live speed meets guaranteed physical limits.",
            "notes": "Skip generic offline soft-penalty models (dashed boxes). File in the dark espresso boxes: hard safety walls, live self-audits, and noise-proof edge rule finding.",
            "body": f"""
            {SVG_PATENT_HEATMAP}
            <div class="callout-bar dark-bar">
              <strong>Four Wide-Open Patent Areas:</strong> Hard-wall fast physics models · Live safety-brake wrappers for AI controllers · Self-checking drift &amp; spike-proof trackers · Noise-proof live rule finding.
            </div>
            """,
        },
        # SLIDE 12: TEST RESULTS
        {
            "kicker": "TEST RESULTS",
            "title": "Fixing the Exact Failure Mode Cuts Error by <em>14× to 2,455×</em>",
            "subhead": "Every bar below comes from a repeatable test anyone can run in two seconds.",
            "notes": "Every bar comes from a fixed-seed test anyone can re-run in two seconds with no special hardware.",
            "body": f"""
            {SVG_VERIFIED_PROOFS}
            <div class="callout-bar dark-bar">
              <strong>Why This Holds Up Under Scrutiny:</strong> Every claim is backed by an open break-test that shows the naive method failing and proves the exact fix.
            </div>
            """,
        },
        # SLIDE 13: ARCHITECTURE
        {
            "kicker": "HOW IT FITS TOGETHER",
            "title": "Hard Walls at the Bottom, Self-Checking Sensors in the Middle, <em>Human Sign-Off on Top</em>",
            "subhead": "Combining all three layers prevents silent failures without slowing down live decisions.",
            "notes": "Old vendors sell slow safety; new startups sell fast uncertified guesses. Combining all three layers stops silent failure without slowing down decisions.",
            "body": f"""
            {SVG_ARCHITECTURE_STACK}
            <div class="three-col">
              <div class="mini-card"><strong>Why It Works:</strong> Directly solves the exact six hard walls where unchecked AI fails in real plants.</div>
              <div class="mini-card"><strong>Gets Safer Over Time:</strong> Every caught near-miss and break-test makes the next deployment safer.</div>
              <div class="mini-card dark-card"><strong>Clear Written Records:</strong> Plain-word logs and exact source records for safety teams and regulators.</div>
            </div>
            """,
        },
        # SLIDE 14: ROLLOUT
        {
            "kicker": "COMMERCIAL ROLLOUT",
            "title": "Land in 30 Days as a <em>Safety Layer</em> — Never Ask a Plant to Rip Out Working Gear",
            "subhead": "Protect existing cooling, robot, or design tools first, then expand as field evidence grows.",
            "notes": "Never ask a plant leader to rip out working gear on day one. Land fast as a protective wrapper, then expand.",
            "body": f"""
            {SVG_GTM_ROADMAP}
            <div class="callout-bar dark-bar">
              <strong>Why Plants Adopt This Fast:</strong> Adding a safety layer needs no new hardware, stops outages right away, and collects the field data needed to expand.
            </div>
            """,
        },
        # SLIDE 15: BUYERS
        {
            "kicker": "WHO NEEDS THIS TODAY",
            "title": "Four Buyer Groups Have <em>Urgent Daily Losses</em> We Can Measure Today",
            "subhead": "Server halls, aerospace teams, aviation operators, and factory lines each map to a tested fix.",
            "notes": "Tie each buyer's budget directly to an urgent operational pain and a measured benchmark.",
            "body": f"""
            <table class="buyer-table">
              <thead>
                <tr><th>Buyer Group</th><th>Urgent Daily Pain</th><th>First 30 Days</th><th>Measured Benchmark</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td><div class="buyer-cell"><span class="mini-ico">{ICON_ENERGY}</span><strong>AI Server Halls &amp; Grids</strong></div></td>
                  <td>Cooling lag and power limits slow down servers</td>
                  <td>Hard-wall cooling &amp; load safety wrapper</td>
                  <td class="guide-num">&lt;10s reaction · 0 heat breaches</td>
                </tr>
                <tr>
                  <td><div class="buyer-cell"><span class="mini-ico">{ICON_SIM}</span><strong>Aerospace &amp; Auto Teams</strong></div></td>
                  <td>Slow grid runs stall wing, battery &amp; heat design</td>
                  <td>Hard-wall 8-anchor fast design models</td>
                  <td class="guide-num">25× less work · 877× lower wall error</td>
                </tr>
                <tr>
                  <td><div class="buyer-cell"><span class="mini-ico">{ICON_SENSING}</span><strong>Aviation, Drones &amp; Defense</strong></div></td>
                  <td>1,500+ daily GPS-jammed flights &amp; sensor spikes</td>
                  <td>Self-checking magnetic &amp; motion sensor blending</td>
                  <td class="guide-num">14× tighter lock · 150× spike defense</td>
                </tr>
                <tr>
                  <td><div class="buyer-cell"><span class="mini-ico">{ICON_ROBOT}</span><strong>Robotics &amp; Factory Lines</strong></div></td>
                  <td>Learned robot controls fail on new weights and noisy sensors</td>
                  <td>Live smooth rule finding + hard safety brake</td>
                  <td class="guide-num">2,455× lower noise error · 0 wall breaches</td>
                </tr>
              </tbody>
            </table>
            """,
        },
        # SLIDE 16: GLOSSARY & SOURCES
        {
            "kicker": "GLOSSARY & SOURCES",
            "title": "Plain Words Matched to <em>Formal Engineering Names</em> and December 2026 Sources",
            "subhead": "Every technical term and public figure in this deck is pinned to its original source below.",
            "notes": "All formal engineering terms and patent codes live here so non-technical listeners and specialists both get complete precision.",
            "body": """
            <div class="two-col compact">
              <div class="deep-card">
                <div class="tag">PLAIN PHRASE → FORMAL TERM</div>
                <ul class="gloss">
                  <li><strong>Soft-penalty AI</strong> → Physics-Informed Neural Network (PINN)</li>
                  <li><strong>Shape-to-shape learned map</strong> → Neural Operator (FNO / DeepONet)</li>
                  <li><strong>Smooth-average rule finding</strong> → Weak-Form SINDy</li>
                  <li><strong>8 smart anchor spots</strong> → DEIM Sparse Anchor Selection</li>
                  <li><strong>Hard safety-brake layer</strong> → Control Barrier Function (CBF-QP)</li>
                  <li><strong>Self-checking tracker</strong> → Calibrated-Q Kalman Filter + NEES Audit</li>
                  <li><strong>Patent groups</strong> → G06F (solvers), G06N (AI), G05B (control), G01C/S (nav)</li>
                </ul>
              </div>
              <div class="deep-card">
                <div class="tag">DECEMBER 2026 SOURCES</div>
                <ul class="gloss">
                  <li><strong>Contrary Research (2026):</strong> $803B–$828B AI build budget; $149B chip-fab gear; PhysicsX.</li>
                  <li><strong>Phaidra / Camus (Mar–Dec 2026):</strong> &lt;10s cooling; +10–15% output; grid energy alliance.</li>
                  <li><strong>R&amp;D World / SandboxAQ / Q-CTRL (2025–2026):</strong> 1,500+ jammed flights; magnetic nav tests.</li>
                  <li><strong>Gecko Robotics / Tracxn (2025–2026):</strong> $354M raised, $1.25B value, $100M+ plant deal.</li>
                  <li><strong>LeadWave (Nov 2026):</strong> 17 robot-brain leaders ($61B); Skild $14B+ / $100M+ yearly sales.</li>
                  <li><strong>NOAA / New Market Pitch (2026):</strong> Tomorrow.io forecast contract; CuspAI $580M Foundry.</li>
                  <li><strong>PatSnap Research (Sep 2026):</strong> 81 fluid-AI patents, +1,400%, 21% Top-5, Siemens WO2025023920A1.</li>
                </ul>
              </div>
            </div>
            """,
        },
    ]

    md_slides = _load_slides_from_md()
    slides_html = []
    for idx, s in enumerate(slides, start=1):
        if idx in md_slides:
            s = {**s, **md_slides[idx]}
        active = " active" if idx == 1 else ""
        plain_title = s["title"].replace("<em>", "").replace("</em>", "")
        slides_html.append(
            f"""
            <section class="slide{active}" data-idx="{idx}" aria-label="Slide {idx}: {plain_title}">
              <header class="slide-head">
                <div class="kicker">{s['kicker']}</div>
                <h2>{s['title']}</h2>
                <p class="subhead">{s.get('subhead', '')}</p>
              </header>
              <div class="slide-body">{s['body']}</div>
              <aside class="presenter-note" hidden><strong>Presenter Note:</strong> {s['notes']}</aside>
              <footer class="slide-foot">
                <span>DWG FP-KEY-{idx:02d} · INDUSTRY &amp; RESEARCH DECK (DEC 2026)</span>
                <span class="guide-num">SLIDE {idx:02d} / {len(slides):02d}</span>
              </footer>
            </section>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Physical-World AI: Research, Startups &amp; Open Patent Space — Keynote Deck</title>
  <link rel="stylesheet" href="../guide/kit/guide-tokens.css" />
  <style>
    @font-face {{ font-family: 'Fraunces'; src: url('../guide/fonts/fraunces-latin-400-normal.woff2') format('woff2'); font-weight: 400; font-style: normal; font-display: swap; }}
    @font-face {{ font-family: 'Fraunces'; src: url('../guide/fonts/fraunces-latin-400-italic.woff2') format('woff2'); font-weight: 400; font-style: italic; font-display: swap; }}
    @font-face {{ font-family: 'Inter Tight'; src: url('../guide/fonts/inter-tight-latin-400-normal.woff2') format('woff2'); font-weight: 400; font-style: normal; font-display: swap; }}
    @font-face {{ font-family: 'Inter Tight'; src: url('../guide/fonts/inter-tight-latin-500-normal.woff2') format('woff2'); font-weight: 500 700; font-style: normal; font-display: swap; }}
    @font-face {{ font-family: 'JetBrains Mono'; src: url('../guide/fonts/jetbrains-mono-latin-400-normal.woff2') format('woff2'); font-weight: 400; font-style: normal; font-display: swap; }}
    @font-face {{ font-family: 'JetBrains Mono'; src: url('../guide/fonts/jetbrains-mono-latin-500-normal.woff2') format('woff2'); font-weight: 500 700; font-style: normal; font-display: swap; }}

    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--guide-espresso, #3a2e26);
      color: var(--guide-ink, #211a16);
      font-family: var(--guide-sans, 'Inter Tight', system-ui, sans-serif);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }}
    .deck-bar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.75rem;
      padding: 0.65rem 1.25rem;
      background: #2e241e;
      color: var(--guide-paper, #fbf8f2);
      border-bottom: 1px solid #54493f;
      font-size: 0.85rem;
      flex-wrap: wrap;
    }}
    .deck-bar a, .deck-bar button {{
      color: var(--guide-paper, #fbf8f2);
      background: transparent;
      border: 1.5px solid #8f7d69;
      border-radius: 6px;
      padding: 0.36rem 0.72rem;
      font-size: 0.8rem;
      font-family: var(--guide-mono, 'JetBrains Mono', monospace);
      text-decoration: none;
      cursor: pointer;
    }}
    .deck-bar button:hover, .deck-bar a:hover {{ border-color: var(--guide-peach, #e3b98f); color: var(--guide-peach, #e3b98f); }}
    .deck-bar .primary-btn {{ background: var(--guide-paper, #fbf8f2); border-color: var(--guide-paper, #fbf8f2); font-weight: 500; color: var(--guide-ink, #211a16); }}
    .deck-bar .primary-btn:hover {{ background: var(--guide-sand, #ece4d5); color: var(--guide-ink, #211a16); }}
    .stage {{
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 1.35rem;
    }}
    .slide {{
      display: none;
      width: min(1160px, 100%);
      min-height: 660px;
      background: var(--guide-paper, #fbf8f2);
      border: 1.5px solid var(--guide-ink, #211a16);
      border-radius: 6px;
      box-shadow: 6px 6px 0 rgba(15, 11, 9, 0.35);
      padding: 1.9rem 2.3rem 1.4rem;
      flex-direction: column;
      justify-content: space-between;
      gap: 0.85rem;
    }}
    .slide.active {{ display: flex; }}
    .slide-head .kicker {{
      font-family: var(--guide-mono, 'JetBrains Mono', monospace);
      font-size: 0.74rem;
      font-weight: 500;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--guide-muted, #54493f);
      margin-bottom: 0.3rem;
    }}
    .slide-head h2 {{
      margin: 0;
      font-family: var(--guide-serif, 'Fraunces', Georgia, serif);
      font-weight: 400;
      font-size: clamp(1.52rem, 2.6vw, 2.15rem);
      line-height: 1.14;
      letter-spacing: -0.005em;
      color: var(--guide-ink, #211a16);
    }}
    .slide-head h2 em {{
      font-style: italic;
      color: var(--guide-rust, #9b4019);
    }}
    .slide-head .subhead {{
      margin: 0.38rem 0 0;
      font-size: 1rem;
      line-height: 1.45;
      color: var(--guide-muted, #54493f);
      max-width: 78ch;
    }}
    .slide-body {{
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 0.85rem;
    }}
    .slide-foot {{
      display: flex;
      justify-content: space-between;
      font-family: var(--guide-mono, 'JetBrains Mono', monospace);
      font-size: 0.72rem;
      letter-spacing: 0.04em;
      color: var(--guide-muted, #54493f);
      border-top: 1px solid var(--guide-line, #dccfba);
      padding-top: 0.6rem;
    }}
    .cover-grid {{ display: grid; grid-template-columns: 1.05fr 1fr; gap: 1.45rem; align-items: center; }}
    .lead {{ font-size: 1.02rem; line-height: 1.55; color: var(--guide-muted, #54493f); margin: 0 0 1rem; }}
    .kpi-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.72rem; margin-bottom: 1.05rem; }}
    .kpi {{ background: var(--guide-page, #f4ede1); border: 1px solid var(--guide-line, #dccfba); border-radius: 6px; padding: 0.75rem 0.92rem; }}
    .kpi-val {{ font-family: var(--guide-serif, 'Fraunces', Georgia, serif); font-size: 1.48rem; font-weight: 400; color: var(--guide-ink, #211a16); }}
    .kpi-lbl {{ font-family: var(--guide-mono, 'JetBrains Mono', monospace); font-size: 0.7rem; color: var(--guide-muted, #54493f); margin-top: 0.16rem; }}
    .cover-links {{ display: flex; gap: 0.6rem; flex-wrap: wrap; }}
    .btn-solid {{ background: var(--guide-ink, #211a16); color: var(--guide-paper, #fbf8f2); border: 1.5px solid var(--guide-ink, #211a16); padding: 0.54rem 0.96rem; border-radius: 6px; text-decoration: none; font-size: 0.86rem; font-weight: 500; }}
    .btn-solid:hover {{ background: var(--guide-espresso, #3a2e26); }}
    .btn-ghost {{ background: var(--guide-paper, #fbf8f2); color: var(--guide-ink, #211a16); border: 1.5px solid var(--guide-ink, #211a16); padding: 0.54rem 0.9rem; border-radius: 6px; text-decoration: none; font-size: 0.86rem; font-weight: 500; }}
    .btn-ghost:hover {{ background: var(--guide-sand, #ece4d5); }}
    .callout-bar {{
      background: var(--guide-page, #f4ede1);
      border: 1px solid var(--guide-line, #dccfba);
      border-left: 3px solid var(--guide-ink, #211a16);
      padding: 0.7rem 0.95rem;
      border-radius: 6px;
      font-size: 0.92rem;
      line-height: 1.45;
      color: var(--guide-ink, #211a16);
    }}
    .callout-bar.dark-bar {{ background: var(--guide-sand, #ece4d5); border-left-color: var(--guide-ink, #211a16); }}
    .three-col {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.8rem; }}
    .mini-card {{ background: var(--guide-page, #f4ede1); border: 1px solid var(--guide-line, #dccfba); border-radius: 6px; padding: 0.78rem 0.95rem; font-size: 0.87rem; line-height: 1.45; color: var(--guide-muted, #54493f); }}
    .mini-card strong {{ color: var(--guide-ink, #211a16); }}
    .dark-card {{ background: var(--guide-espresso, #3a2e26); border-color: var(--guide-ink, #211a16); color: var(--guide-sand, #ece4d5); }}
    .dark-card strong {{ color: var(--guide-peach, #e3b98f); }}
    .six-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.8rem; }}
    .limit-card, .vert-card {{
      background: var(--guide-page, #f4ede1);
      border: 1px solid var(--guide-line, #dccfba);
      border-radius: 6px;
      padding: 0.82rem 0.95rem;
    }}
    .limit-card.focus-card {{
      background: var(--guide-paper, #fbf8f2);
      border: 1.5px solid var(--guide-rust, #9b4019);
    }}
    .limit-card h4, .vert-card h4 {{ margin: 0.22rem 0 0.22rem; font-size: 1.02rem; font-family: var(--guide-serif, 'Fraunces', Georgia, serif); font-weight: 400; color: var(--guide-ink, #211a16); }}
    .limit-card p, .vert-card p {{ margin: 0.2rem 0; font-size: 0.84rem; line-height: 1.42; color: var(--guide-muted, #54493f); }}
    .limit-card strong, .vert-card strong {{ color: var(--guide-ink, #211a16); }}
    .muted {{ color: var(--guide-muted, #54493f) !important; }}
    .tag {{ font-family: var(--guide-mono, 'JetBrains Mono', monospace); font-size: 0.68rem; font-weight: 500; color: var(--guide-muted, #54493f); letter-spacing: 0.06em; text-transform: uppercase; }}
    .focus-tag {{ color: var(--guide-rust, #9b4019); }}
    .vert-ico {{ width: 42px; height: 42px; border-radius: 6px; display: inline-flex; align-items: center; justify-content: center; margin-bottom: 0.28rem; background: var(--guide-paper, #fbf8f2); border: 1px solid var(--guide-line, #dccfba); }}
    .two-col {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.95rem; }}
    .deep-card {{
      background: var(--guide-page, #f4ede1);
      border: 1px solid var(--guide-line, #dccfba);
      border-radius: 6px;
      padding: 0.92rem 1.05rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 0.5rem;
    }}
    .deep-card h3 {{ margin: 0.16rem 0 0.3rem; font-family: var(--guide-serif, 'Fraunces', Georgia, serif); font-weight: 400; font-size: 1.18rem; color: var(--guide-ink, #211a16); }}
    .deep-card ul {{ margin: 0; padding-left: 1.05rem; font-size: 0.85rem; line-height: 1.46; color: var(--guide-muted, #54493f); }}
    .deep-card li {{ margin-bottom: 0.34rem; }}
    .deep-card strong {{ color: var(--guide-ink, #211a16); }}
    .gloss li {{ font-size: 0.82rem; margin-bottom: 0.3rem; }}
    .gap-box {{
      background: var(--guide-sand, #ece4d5);
      border-left: 3px solid var(--guide-ink, #211a16);
      padding: 0.56rem 0.78rem;
      border-radius: 4px;
      font-size: 0.82rem;
      line-height: 1.4;
      color: var(--guide-ink, #211a16);
    }}
    .buyer-table {{
      width: 100%;
      border-collapse: collapse;
      background: var(--guide-paper, #fbf8f2);
      border-radius: 6px;
      overflow: hidden;
      border: 1.5px solid var(--guide-ink, #211a16);
      font-size: 0.88rem;
    }}
    .buyer-table th {{
      text-align: left;
      background: var(--guide-espresso, #3a2e26);
      color: var(--guide-paper, #fbf8f2);
      padding: 0.74rem 0.9rem;
      font-family: var(--guide-mono, 'JetBrains Mono', monospace);
      font-size: 0.74rem;
      font-weight: 500;
      letter-spacing: 0.05em;
      text-transform: uppercase;
    }}
    .buyer-table td {{
      padding: 0.82rem 0.9rem;
      border-bottom: 1px solid var(--guide-line, #dccfba);
      vertical-align: middle;
      line-height: 1.45;
      color: var(--guide-muted, #54493f);
    }}
    .buyer-table tr:nth-child(even) td {{ background: var(--guide-page, #f4ede1); }}
    .buyer-table tr:last-child td {{ border-bottom: none; }}
    .buyer-cell {{ display: flex; align-items: center; gap: 0.55rem; color: var(--guide-ink, #211a16); }}
    .mini-ico {{ width: 36px; height: 36px; border-radius: 6px; background: var(--guide-sand, #ece4d5); border: 1px solid var(--guide-line, #dccfba); display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; }}
    .presenter-note {{
      background: var(--guide-sand, #ece4d5);
      border: 1px solid var(--guide-ink, #211a16);
      border-radius: 6px;
      padding: 0.6rem 0.85rem;
      font-size: 0.82rem;
      color: var(--guide-ink, #211a16);
    }}
    .dots {{ display: flex; gap: 5px; align-items: center; }}
    .dot {{
      width: 8px; height: 8px; border-radius: 99px; background: #8f7d69; border: none; padding: 0; cursor: pointer;
    }}
    .dot.active {{ width: 22px; background: var(--guide-peach, #e3b98f); }}

    body.overview .stage {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(460px, 1fr)); gap: 1.25rem; align-items: stretch; }}
    body.overview .slide {{ display: flex; min-height: auto; cursor: pointer; }}

    @media (max-width: 860px) {{
      .cover-grid, .two-col, .three-col, .six-grid {{ grid-template-columns: 1fr; }}
      .slide {{ padding: 1.2rem; }}
    }}
    @media print {{
      body {{ background: #fbf8f2; }}
      .deck-bar, .presenter-note {{ display: none !important; }}
      .stage {{ display: block; padding: 0; }}
      .slide {{
        display: flex !important;
        width: 100%;
        min-height: 96vh;
        box-shadow: none;
        border-radius: 0;
        page-break-after: always;
        break-after: page;
      }}
    }}
  </style>
</head>
<body>
  <nav class="deck-bar" aria-label="Deck Controls">
    <div style="display:flex;gap:0.5rem;align-items:center">
      <a href="../index.html">← Signal OS</a>
      <a href="./index.html">9-Topic Technical Deck</a>
      <strong style="margin-left:0.35rem;font-family:'JetBrains Mono',monospace;font-size:0.78rem;color:#e3b98f">INDUSTRY &amp; RESEARCH DECK</strong>
    </div>
    <div class="dots" id="dots"></div>
    <div style="display:flex;gap:0.45rem;align-items:center">
      <button type="button" id="prevBtn">← Prev</button>
      <span id="counter" class="guide-num" style="font-family:'JetBrains Mono',monospace;font-size:0.78rem">1 / {len(slides)}</span>
      <button type="button" id="nextBtn">Next →</button>
      <button type="button" id="notesBtn" title="Toggle presenter notes (N)">Notes</button>
      <button type="button" id="gridBtn" title="Toggle grid overview (G)">Grid</button>
      <button type="button" class="primary-btn" onclick="window.print()">Print / PDF</button>
    </div>
  </nav>

  <main class="stage" id="stage">
    {''.join(slides_html)}
  </main>

  <script>
    const slides = Array.from(document.querySelectorAll('.slide'));
    const dotsWrap = document.getElementById('dots');
    const counter = document.getElementById('counter');
    let cur = 0;

    slides.forEach((s, i) => {{
      const d = document.createElement('button');
      d.className = 'dot' + (i === 0 ? ' active' : '');
      d.title = 'Slide ' + (i + 1);
      d.onclick = () => go(i);
      dotsWrap.appendChild(d);
      s.onclick = () => {{ if (document.body.classList.contains('overview')) {{ document.body.classList.remove('overview'); go(i); }} }};
    }});

    function go(n) {{
      cur = Math.max(0, Math.min(slides.length - 1, n));
      slides.forEach((s, i) => s.classList.toggle('active', i === cur));
      Array.from(dotsWrap.children).forEach((d, i) => d.classList.toggle('active', i === cur));
      counter.textContent = (cur + 1) + ' / ' + slides.length;
    }}
    document.getElementById('prevBtn').onclick = () => go(cur - 1);
    document.getElementById('nextBtn').onclick = () => go(cur + 1);
    document.getElementById('notesBtn').onclick = () => {{
      document.querySelectorAll('.presenter-note').forEach((n) => n.hidden = !n.hidden);
    }};
    document.getElementById('gridBtn').onclick = () => document.body.classList.toggle('overview');
    window.addEventListener('keydown', (e) => {{
      if (e.key === 'ArrowRight' || e.key === ' ') {{ e.preventDefault(); go(cur + 1); }}
      if (e.key === 'ArrowLeft') {{ e.preventDefault(); go(cur - 1); }}
      if (e.key.toLowerCase() === 'n') document.getElementById('notesBtn').click();
      if (e.key.toLowerCase() === 'g') document.getElementById('gridBtn').click();
    }});
  </script>
</body>
</html>
"""


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    html = build_html()
    OUT_PATH.write_text(html, encoding="utf-8")
    print(f"wrote {OUT_PATH} ({OUT_PATH.stat().st_size:,} bytes, 16 slides)")


if __name__ == "__main__":
    main()
