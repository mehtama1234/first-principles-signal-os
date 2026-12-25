#!/usr/bin/env python3
"""Generate the handcrafted 16-slide Conference / Investor / Enterprise Frontier Keynote Deck.

Design System: Coffee, Cream, Espresso, and Occasional Rust ONLY.
Writing Standard: Plain everyday words anyone can understand, zero clichés,
zero analogies, zero unanchored jargon (all formal terms isolated to Slide 16 Glossary).
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "apps" / "web" / "public" / "decks" / "frontier-keynote.html"

# ── Palette Constants (Coffee / Cream / Espresso / Occasional Rust) ──
# Cream Paper:    #F6F1E7
# Milk Foam:      #FCF9F3
# Toasted Cream:  #EDE4D5
# Latte Border:   #D8CBB8
# Caramel:        #8A6A4E
# Dark Roast:     #4A3728
# Espresso Ink:   #1E1510
# Occasional Rust:#A84223 (soft wash: #F3E2DA)

# ── Custom Handcrafted Vertical Icons (Espresso / Caramel strokes) ──
ICON_ENERGY = """<svg viewBox="0 0 28 28" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15.5 3L6.5 15h7l-1 10 9-12h-7l1-10z"/></svg>"""
ICON_SENSING = """<svg viewBox="0 0 28 28" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="14" cy="14" r="3"/><path d="M8.5 8.5a7.8 7.8 0 0 0 0 11M19.5 8.5a7.8 7.8 0 0 1 0 11M5 5a12.7 12.7 0 0 0 0 18M23 5a12.7 12.7 0 0 1 0 18"/></svg>"""
ICON_SIM = """<svg viewBox="0 0 28 28" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10c4-4 7 4 11 0s7 4 11 0M3 16c4-4 7 4 11 0s7 4 11 0M3 22c4-4 7 4 11 0s7 4 11 0"/></svg>"""
ICON_ROBOT = """<svg viewBox="0 0 28 28" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="21" r="3"/><circle cx="15" cy="11" r="2.5"/><path d="M10.2 18.8L13.5 13M17.2 10L23 7M21 5l3 1-1 3M4 24h10"/></svg>"""
ICON_WEATHER = """<svg viewBox="0 0 28 28" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="14" cy="14" r="10"/><path d="M4.5 14h19M14 4a15 15 0 0 1 0 20M14 4a15 15 0 0 0 0 20"/></svg>"""
ICON_MATERIALS = """<svg viewBox="0 0 28 28" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="14,3 23,8.5 23,19.5 14,25 5,19.5 5,8.5"/><circle cx="14" cy="14" r="2.5"/><path d="M14 3v8.5M23 19.5l-6.8-4M5 19.5l6.8-4"/></svg>"""

# ── 6 Mini-Illustrations for the 6 Hard Limits (Slide 4) ──
MINI_NOISE = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#F6F1E7"/><polyline fill="none" stroke="#A84223" stroke-width="1.5" points="8,24 18,9 28,39 38,12 48,38 58,10 68,36 78,14 88,37 98,11 108,35 118,13 128,38 138,10 148,36 158,15 172,24"/><path d="M8 26 Q 48 14, 90 24 T 172 24" fill="none" stroke="#1E1510" stroke-width="2.4"/></svg>"""
MINI_WALL = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#F6F1E7"/><line x1="16" y1="8" x2="16" y2="42" stroke="#A84223" stroke-width="2" stroke-dasharray="3 2"/><line x1="164" y1="8" x2="164" y2="42" stroke="#A84223" stroke-width="2" stroke-dasharray="3 2"/><path d="M16 38 Q 90 12, 164 38" fill="none" stroke="#1E1510" stroke-width="2.2" stroke-dasharray="4 3"/><path d="M16 20 Q 90 -2, 164 20" fill="none" stroke="#A84223" stroke-width="2.2"/></svg>"""
MINI_SPIKE = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#F6F1E7"/><line x1="12" y1="36" x2="168" y2="14" stroke="#1E1510" stroke-width="2.2"/><line x1="12" y1="32" x2="168" y2="30" stroke="#A84223" stroke-width="1.8" stroke-dasharray="4 3"/><g fill="#4A3728"><circle cx="24" cy="34" r="2.6"/><circle cx="48" cy="31" r="2.6"/><circle cx="74" cy="27" r="2.6"/><circle cx="100" cy="24" r="2.6"/><circle cx="126" cy="20" r="2.6"/></g><circle cx="154" cy="40" r="4" fill="#A84223"/></svg>"""
MINI_WATERBED = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#F6F1E7"/><line x1="10" y1="26" x2="170" y2="26" stroke="#8A6A4E" stroke-width="1" stroke-dasharray="3 3"/><path d="M10 38 C 45 38, 70 34, 92 26 C 115 16, 132 6, 148 16 C 158 22, 165 25, 170 26" fill="none" stroke="#1E1510" stroke-width="2.3"/><path d="M92 26 C 115 16, 132 6, 148 16 C 158 22, 165 25, 170 26 Z" fill="#A84223" opacity="0.28"/></svg>"""
MINI_ANCHORS = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#F6F1E7"/><g stroke="#D8CBB8" stroke-width="1"><line x1="20" y1="12" x2="160" y2="12"/><line x1="20" y1="24" x2="160" y2="24"/><line x1="20" y1="36" x2="160" y2="36"/><line x1="40" y1="8" x2="40" y2="40"/><line x1="80" y1="8" x2="80" y2="40"/><line x1="120" y1="8" x2="120" y2="40"/></g><g fill="#1E1510"><circle cx="40" cy="24" r="4"/><circle cx="80" cy="12" r="4"/><circle cx="120" cy="36" r="4"/><circle cx="145" cy="24" r="4"/></g></svg>"""
MINI_TRACKER = """<svg viewBox="0 0 180 48" style="width:100%;height:42px;display:block;margin-bottom:0.35rem"><rect width="180" height="48" rx="6" fill="#F6F1E7"/><path d="M12 34 C 55 32, 110 20, 168 12" fill="none" stroke="#1E1510" stroke-width="2.4"/><path d="M12 34 C 55 35, 110 38, 168 41" fill="none" stroke="#A84223" stroke-width="2" stroke-dasharray="4 3"/><g fill="#8A6A4E"><circle cx="48" cy="28" r="2.6"/><circle cx="96" cy="21" r="2.6"/><circle cx="142" cy="14" r="2.6"/></g></svg>"""

# ── Handcrafted Bespoke Editorial SVG Visuals (Coffee / Cream / Espresso / Rust) ──

SVG_COVER_ART = """
<svg viewBox="0 0 460 320" role="img" aria-label="Physical safety wall versus unchecked AI curve" style="width:100%;height:auto;display:block">
  <defs>
    <linearGradient id="covGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4A3728" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#EDE4D5" stop-opacity="0.04"/>
    </linearGradient>
  </defs>
  <rect x="6" y="6" width="448" height="308" rx="16" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.5"/>
  <!-- Soft cream coordinate grid -->
  <g stroke="#EDE4D5" stroke-width="1">
    <line x1="36" y1="88" x2="424" y2="88"/><line x1="36" y1="142" x2="424" y2="142"/>
    <line x1="36" y1="196" x2="424" y2="196"/><line x1="36" y1="250" x2="424" y2="250"/>
    <line x1="100" y1="42" x2="100" y2="268"/><line x1="190" y1="42" x2="190" y2="268"/>
    <line x1="280" y1="42" x2="280" y2="268"/><line x1="370" y1="42" x2="370" y2="268"/>
  </g>
  <!-- Hard safety wall band (occasional rust) -->
  <rect x="36" y="34" width="388" height="44" rx="6" fill="#F3E2DA"/>
  <line x1="36" y1="78" x2="424" y2="78" stroke="#A84223" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="48" y="52" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">HARD PHYSICAL SAFETY WALL (DO NOT CROSS)</text>
  <!-- Unchecked AI breaching wall -->
  <path d="M36 244 C105 220, 155 126, 212 64 C244 36, 305 132, 424 102" fill="none" stroke="#A84223" stroke-width="2.2" stroke-dasharray="5 4"/>
  <circle cx="212" cy="64" r="5" fill="#A84223"/>
  <rect x="226" y="54" width="186" height="20" rx="4" fill="#FCF9F3" stroke="#A84223" stroke-width="1"/>
  <text x="234" y="68" font-size="10" font-family="Inter Tight, sans-serif" font-weight="700" fill="#A84223">Unchecked AI crosses the wall</text>
  <!-- Espresso verified curve smoothly hugging below limit -->
  <path d="M36 244 C118 214, 174 126, 238 98 C302 82, 360 92, 424 90 L424 268 L36 268 Z" fill="url(#covGrad)"/>
  <path d="M36 244 C118 214, 174 126, 238 98 C302 82, 360 92, 424 90" fill="none" stroke="#1E1510" stroke-width="3.2"/>
  <g fill="#FCF9F3" stroke="#1E1510" stroke-width="2.2">
    <circle cx="100" cy="210" r="4.5"/><circle cx="170" cy="144" r="4.5"/><circle cx="238" cy="98" r="5"/>
    <circle cx="320" cy="89" r="4.5"/><circle cx="390" cy="90" r="4.5"/>
  </g>
  <rect x="192" y="132" width="218" height="48" rx="9" fill="#FCF9F3" stroke="#4A3728" stroke-width="1.3"/>
  <text x="204" y="152" font-size="11.5" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1E1510">Hard-Wall Verified System</text>
  <text x="204" y="169" font-size="10" font-family="JetBrains Mono, monospace" fill="#6B5340">Milliseconds + zero wall crossings</text>
  <text x="36" y="295" font-size="10" font-family="JetBrains Mono, monospace" fill="#8A6A4E">PHYSICAL-WORLD AI · DECEMBER 2026 VERIFIED BRIEF</text>
</svg>
"""

SVG_TEXT_VS_PHYSICAL = """
<svg viewBox="0 0 880 285" role="img" aria-label="Text AI versus Physical-World AI diagram" style="width:100%;height:auto;display:block">
  <!-- Left Card: Text AI -->
  <rect x="6" y="8" width="418" height="268" rx="14" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.4"/>
  <rect x="24" y="24" width="142" height="24" rx="12" fill="#EDE4D5"/>
  <text x="38" y="40" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">TEXT &amp; WORD AI</text>
  <text x="24" y="76" font-size="19" font-family="Fraunces, Georgia, serif" font-weight="600" fill="#1E1510">Mistakes are cheap to fix</text>
  <!-- Visual loop icon -->
  <rect x="24" y="92" width="380" height="44" rx="8" fill="#F6F1E7" stroke="#D8CBB8"/>
  <text x="40" y="118" font-size="12" font-family="Inter Tight, sans-serif" font-weight="600" fill="#4A3728">Wrong word  →  Tap edit  →  Fixed in 2 seconds</text>
  <g font-family="Inter Tight, sans-serif" font-size="13" fill="#4A3728">
    <circle cx="34" cy="162" r="3.5" fill="#8A6A4E"/><text x="48" y="166">Billions of written pages already exist on the web.</text>
    <circle cx="34" cy="192" r="3.5" fill="#8A6A4E"/><text x="48" y="196">No physical heat, pressure, or collision walls.</text>
    <circle cx="34" cy="222" r="3.5" fill="#8A6A4E"/><text x="48" y="226">Waiting two extra seconds for an answer rarely hurts.</text>
  </g>
  <text x="24" y="256" font-size="10.5" font-family="JetBrains Mono, monospace" fill="#8A6A4E">Cost of a 1% slip: near zero · Instant retry</text>

  <!-- Center Divider Arrow -->
  <path d="M432 142 L448 142" stroke="#8A6A4E" stroke-width="2.2" stroke-linecap="round"/>

  <!-- Right Card: Physical AI -->
  <rect x="456" y="8" width="418" height="268" rx="14" fill="#FCF9F3" stroke="#A84223" stroke-width="1.8"/>
  <rect x="474" y="24" width="186" height="24" rx="12" fill="#F3E2DA"/>
  <text x="486" y="40" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">PHYSICAL-WORLD AI</text>
  <text x="474" y="76" font-size="19" font-family="Fraunces, Georgia, serif" font-weight="600" fill="#1E1510">A 1% slip breaks real hardware</text>
  <!-- Visual warning bar -->
  <rect x="474" y="92" width="380" height="44" rx="8" fill="#F3E2DA" stroke="#A84223" stroke-width="1"/>
  <text x="490" y="118" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#A84223">Wrong command  →  Overheated rack / tripped grid</text>
  <g font-family="Inter Tight, sans-serif" font-size="13" fill="#1E1510">
    <circle cx="484" cy="162" r="3.5" fill="#A84223"/><text x="498" y="166">Real sensors shake, drop out, or get jammed.</text>
    <circle cx="484" cy="192" r="3.5" fill="#A84223"/><text x="498" y="196">Heat, force, and energy rules cannot be negotiated.</text>
    <circle cx="484" cy="222" r="3.5" fill="#A84223"/><text x="498" y="226">Slow simulators arrive late; fast guesses drift off.</text>
  </g>
  <text x="474" y="256" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">Cost of a 1% slip: $1M–$100M+ · Hard walls required</text>
</svg>
"""

SVG_SOTA_TRAJECTORY = """
<svg viewBox="0 0 880 315" role="img" aria-label="Five stages of Physical-World AI from 2018 to 2028" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="307" rx="14" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.4"/>
  <line x1="78" y1="255" x2="835" y2="255" stroke="#8A6A4E" stroke-width="1.4"/>
  <line x1="78" y1="36" x2="78" y2="255" stroke="#8A6A4E" stroke-width="1.4"/>
  <text x="455" y="294" text-anchor="middle" font-size="11" font-family="JetBrains Mono, monospace" fill="#6B5340">FIVE STAGES OF FIELD PROGRESS (2018 → 2028)</text>
  <text x="24" y="146" text-anchor="middle" transform="rotate(-90 24 146)" font-size="11" font-family="JetBrains Mono, monospace" fill="#6B5340">REAL-WORLD READINESS</text>

  <g stroke="#EDE4D5" stroke-width="1">
    <line x1="78" y1="80" x2="835" y2="80"/><line x1="78" y1="138" x2="835" y2="138"/><line x1="78" y1="196" x2="835" y2="196"/>
  </g>

  <!-- Curve 1: Speed (Caramel) -->
  <path d="M135 235 C235 160, 325 108, 455 86 C585 68, 690 62, 775 56" fill="none" stroke="#8A6A4E" stroke-width="2.8" stroke-dasharray="6 4"/>
  <!-- Curve 2: Physical Safety & Wall Guarantees (Espresso) -->
  <path d="M135 76 C220 198, 310 192, 455 156 C585 124, 680 86, 775 58" fill="none" stroke="#1E1510" stroke-width="3.2"/>

  <g font-family="Inter Tight, sans-serif">
    <circle cx="135" cy="235" r="5" fill="#8A6A4E"/><circle cx="135" cy="76" r="5" fill="#1E1510"/>
    <text x="135" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#1E1510">Full Grid Math</text>
    <text x="135" y="64" text-anchor="middle" font-size="10" fill="#4A3728">Safe, hours per run</text>

    <circle cx="290" cy="128" r="5" fill="#8A6A4E"/><circle cx="290" cy="195" r="5" fill="#A84223"/>
    <text x="290" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#1E1510">Pure Pattern AI</text>
    <text x="290" y="213" text-anchor="middle" font-size="10" fill="#A84223">Fast, breaks rules</text>

    <circle cx="455" cy="86" r="5" fill="#8A6A4E"/><circle cx="455" cy="156" r="5" fill="#A84223"/>
    <text x="455" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#1E1510">Soft-Penalty AI</text>
    <text x="455" y="174" text-anchor="middle" font-size="10" fill="#A84223">58% hidden wall error</text>

    <circle cx="620" cy="68" r="5" fill="#8A6A4E"/><circle cx="620" cy="112" r="5" fill="#4A3728"/>
    <text x="620" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#1E1510">Shape Maps</text>
    <text x="620" y="130" text-anchor="middle" font-size="10" fill="#4A3728">1,000×–1M× faster</text>

    <!-- Frontier Highlight (Espresso + Rust accent) -->
    <rect x="698" y="32" width="150" height="60" rx="10" fill="#EDE4D5" stroke="#1E1510" stroke-width="1.6"/>
    <circle cx="775" cy="57" r="6.5" fill="#A84223"/>
    <text x="773" y="82" text-anchor="middle" font-size="10" font-weight="700" font-family="JetBrains Mono, monospace" fill="#1E1510">NEXT STEP</text>
    <text x="775" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#A84223">Hard-Wall Models</text>
  </g>

  <rect x="92" y="16" width="445" height="26" rx="6" fill="#F6F1E7" stroke="#D8CBB8"/>
  <line x1="104" y1="29" x2="124" y2="29" stroke="#8A6A4E" stroke-width="2.8" stroke-dasharray="5 3"/>
  <text x="132" y="33" font-size="11" font-family="Inter Tight, sans-serif" font-weight="600" fill="#6B5340">Decision Speed</text>
  <line x1="234" y1="29" x2="254" y2="29" stroke="#1E1510" stroke-width="3.2"/>
  <text x="262" y="33" font-size="11" font-family="Inter Tight, sans-serif" font-weight="600" fill="#1E1510">Physical Safety &amp; Hard Wall Guarantees</text>
</svg>
"""

SVG_QUADRANT = """
<svg viewBox="0 0 880 330" role="img" aria-label="2x2 Unclaimed Quadrant: Real-Time Speed versus Hard Physical Guarantees" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="322" rx="14" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.4"/>
  <!-- Quadrant fills in pure Cream / Toasted Cream / Soft Rust -->
  <rect x="90" y="28" width="375" height="128" fill="#F6F1E7"/>
  <rect x="465" y="28" width="375" height="128" fill="#EDE4D5"/>
  <rect x="90" y="156" width="375" height="128" fill="#FAF6EF"/>
  <rect x="465" y="156" width="375" height="128" fill="#F3E2DA"/>

  <line x1="465" y1="28" x2="465" y2="284" stroke="#B8A68E" stroke-width="1.5" stroke-dasharray="5 4"/>
  <line x1="90" y1="156" x2="840" y2="156" stroke="#B8A68E" stroke-width="1.5" stroke-dasharray="5 4"/>
  <rect x="90" y="28" width="750" height="256" fill="none" stroke="#8A6A4E" stroke-width="1.4"/>

  <text x="465" y="310" text-anchor="middle" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">DECISION SPEED (HOURS → MILLISECONDS) →</text>
  <text x="28" y="156" text-anchor="middle" transform="rotate(-90 28 156)" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">HARD PHYSICAL GUARANTEES →</text>

  <text x="106" y="48" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#6B5340">SAFE BUT TOO SLOW</text>
  <text x="824" y="48" text-anchor="end" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1E1510">★ UNCLAIMED</text>
  <text x="106" y="272" font-size="10.5" font-family="JetBrains Mono, monospace" fill="#8A6A4E">MANUAL HAND TUNING</text>
  <text x="824" y="272" text-anchor="end" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">FAST BUT SILENTLY BREAKS LIMITS</text>

  <!-- Legacy Solvers -->
  <circle cx="195" cy="88" r="24" fill="#8A6A4E" opacity="0.22"/><circle cx="195" cy="88" r="7" fill="#4A3728"/>
  <text x="228" y="85" font-size="12.5" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1E1510">Old Grid Simulators</text>
  <text x="228" y="102" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#6B5340">Ansys / Siemens / OpenFOAM (hours–days)</text>

  <!-- Pure Pattern / Soft-Penalty AI -->
  <circle cx="665" cy="214" r="26" fill="#A84223" opacity="0.18"/><circle cx="665" cy="214" r="7" fill="#A84223"/>
  <text x="665" y="182" text-anchor="middle" font-size="12.5" font-family="Inter Tight, sans-serif" font-weight="700" fill="#A84223">Pure Pattern &amp; Soft-Penalty AI</text>
  <text x="665" y="252" text-anchor="middle" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#7C2D12">Fast, but 58% hidden error when walls slip</text>

  <!-- First-Gen Surrogates -->
  <circle cx="578" cy="142" r="20" fill="#8A6A4E" opacity="0.25"/><circle cx="578" cy="142" r="6.5" fill="#6B5340"/>
  <text x="606" y="138" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#4A3728">Fast AI Models &amp; Robot Brains</text>
  <text x="606" y="153" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#6B5340">Fast answers; weak edge &amp; drift checks</text>

  <!-- Unclaimed Space Wedge -->
  <circle cx="755" cy="86" r="30" fill="#1E1510" opacity="0.12" stroke="#1E1510" stroke-width="2" stroke-dasharray="4 3"/>
  <circle cx="755" cy="86" r="8.5" fill="#1E1510"/>
  <text x="714" y="77" text-anchor="end" font-size="13.5" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#1E1510">Hard-Wall,</text>
  <text x="714" y="95" text-anchor="end" font-size="13.5" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#1E1510">Self-Checking Models</text>
  <text x="714" y="112" text-anchor="end" font-size="10.5" font-family="JetBrains Mono, monospace" fill="#A84223">ms speed · 0 breaches · proven bounds</text>
</svg>
"""

SVG_VERTICAL_1_2_CHART = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="8" fill="#F6F1E7"/>
  <text x="12" y="20" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">COOLING REACTION DELAY IN PRODUCTION</text>
  <text x="12" y="42" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#6B5340">Old Chiller Loop</text>
  <rect x="112" y="32" width="210" height="12" rx="4" fill="#A84223" opacity="0.8"/>
  <text x="328" y="42" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">Minutes</text>
  <text x="12" y="68" font-size="10.5" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1E1510">Early-Power Control</text>
  <rect x="112" y="58" width="28" height="12" rx="4" fill="#1E1510"/>
  <text x="148" y="68" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1E1510">&lt; 10 sec (+10–15% output)</text>
</svg>
"""

SVG_VERTICAL_2_CHART = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="8" fill="#F6F1E7"/>
  <text x="12" y="20" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">DAILY FLIGHTS HIT BY GPS JAMMING (~5× SURGE)</text>
  <text x="12" y="42" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#6B5340">Early 2024</text>
  <rect x="112" y="32" width="44" height="12" rx="4" fill="#8A6A4E"/>
  <text x="164" y="42" font-size="10" font-family="JetBrains Mono, monospace" fill="#6B5340">~300 / day</text>
  <text x="12" y="68" font-size="10.5" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1E1510">2025–2026</text>
  <rect x="112" y="58" width="212" height="12" rx="4" fill="#A84223"/>
  <text x="330" y="68" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">1,500+</text>
</svg>
"""

SVG_VERTICAL_3_CHART = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="8" fill="#F6F1E7"/>
  <text x="12" y="20" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">HEAT ERROR WITH WEAK VS. HARD WALLS</text>
  <text x="12" y="42" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#6B5340">Weak Wall Weight</text>
  <rect x="122" y="32" width="190" height="12" rx="4" fill="#A84223"/>
  <text x="318" y="42" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">58.2% err</text>
  <text x="12" y="68" font-size="10.5" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1E1510">Hard Wall Enforced</text>
  <rect x="122" y="58" width="8" height="12" rx="4" fill="#1E1510"/>
  <text x="138" y="68" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1E1510">0.066% err (877× cleaner)</text>
</svg>
"""

SVG_VERTICAL_4_CHART = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="8" fill="#F6F1E7"/>
  <text x="12" y="20" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">$61B ACROSS 17 BILLION-DOLLAR ROBOT FIRMS</text>
  <rect x="12" y="34" width="86" height="20" rx="4" fill="#1E1510"/>
  <rect x="102" y="34" width="70" height="20" rx="4" fill="#4A3728"/>
  <rect x="176" y="34" width="192" height="20" rx="4" fill="#D8CBB8"/>
  <text x="55" y="48" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" fill="#FCF9F3" font-weight="700">Skild $14B+</text>
  <text x="137" y="48" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" fill="#FCF9F3" font-weight="700">PI $11.5B</text>
  <text x="272" y="48" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" fill="#1E1510" font-weight="700">15 Other Leaders ($35.5B)</text>
  <text x="12" y="72" font-size="9.5" font-family="Inter Tight, sans-serif" fill="#6B5340">Source: LeadWave Nov 2026 · Skild reports $100M+ yearly sales across 60+ buyers</text>
</svg>
"""

SVG_VERTICAL_5_FLOW = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="8" fill="#F6F1E7"/>
  <text x="12" y="20" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">WEATHER SENSING &amp; STEERING LOOP</text>
  <rect x="12" y="34" width="96" height="36" rx="7" fill="#FCF9F3" stroke="#8A6A4E"/><text x="60" y="56" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E1510">Satellites</text>
  <path d="M112 52 L134 52" stroke="#4A3728" stroke-width="1.8"/>
  <rect x="138" y="34" width="104" height="36" rx="7" fill="#1E1510"/><text x="190" y="56" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FCF9F3">Fast Storm Map</text>
  <path d="M246 52 L268 52" stroke="#4A3728" stroke-width="1.8"/>
  <rect x="272" y="34" width="96" height="36" rx="7" fill="#F3E2DA" stroke="#A84223"/><text x="320" y="56" text-anchor="middle" font-size="10.5" font-weight="700" fill="#A84223">Steer Sensors</text>
</svg>
"""

SVG_VERTICAL_6_FLOW = """
<svg viewBox="0 0 380 86" style="width:100%;height:auto;display:block;margin-top:0.25rem">
  <rect width="380" height="86" rx="8" fill="#F6F1E7"/>
  <text x="12" y="20" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">FROM SOFTWARE IDEA TO REAL LAB MATERIAL</text>
  <rect x="12" y="34" width="96" height="36" rx="7" fill="#FCF9F3" stroke="#8A6A4E"/><text x="60" y="56" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E1510">3D Shape Lock</text>
  <path d="M112 52 L134 52" stroke="#4A3728" stroke-width="1.8"/>
  <rect x="138" y="34" width="104" height="36" rx="7" fill="#1E1510"/><text x="190" y="56" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FCF9F3">Wet-Lab Test</text>
  <path d="M246 52 L268 52" stroke="#4A3728" stroke-width="1.8"/>
  <rect x="272" y="34" width="96" height="36" rx="7" fill="#EDE4D5" stroke="#4A3728"/><text x="320" y="56" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E1510">Repeat Orders</text>
</svg>
"""

SVG_PATENT_CHARTS = """
<svg viewBox="0 0 880 285" role="img" aria-label="Verified PatSnap patent filings, concentration donut, and patent group overlap" style="width:100%;height:auto;display:block">
  <!-- Panel 1: Annual Filings Bar Chart -->
  <rect x="4" y="6" width="315" height="272" rx="12" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.3"/>
  <text x="20" y="30" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1E1510">Annual Published Filings (+1,400%)</text>
  <text x="20" y="46" font-size="10" font-family="JetBrains Mono, monospace" fill="#8A6A4E">PatSnap Fluid-AI Dataset · 81 records</text>
  <g font-family="JetBrains Mono, monospace" font-size="10" text-anchor="middle">
    <line x1="24" y1="226" x2="298" y2="226" stroke="#D8CBB8" stroke-width="1.2"/>
    <rect x="34" y="220" width="30" height="6" rx="3" fill="#B8A68E"/>
    <text x="49" y="214" fill="#6B5340" font-weight="700">1</text>
    <text x="49" y="242" fill="#6B5340">2021</text>

    <rect x="104" y="164" width="34" height="62" rx="4" fill="#8A6A4E"/>
    <text x="121" y="157" fill="#4A3728" font-weight="700">15</text>
    <text x="121" y="242" fill="#6B5340">2024</text>

    <rect x="176" y="76" width="36" height="150" rx="4" fill="#1E1510"/>
    <text x="194" y="69" fill="#1E1510" font-weight="700">36</text>
    <text x="194" y="242" fill="#1E1510" font-weight="700">2025</text>

    <rect x="248" y="164" width="34" height="62" rx="4" fill="#EDE4D5" stroke="#4A3728" stroke-dasharray="3 2"/>
    <text x="265" y="157" fill="#4A3728" font-weight="700">15*</text>
    <text x="265" y="242" fill="#6B5340">2026*</text>
  </g>
  <text x="20" y="264" font-size="9.5" font-family="Inter Tight, sans-serif" fill="#8A6A4E">*Partial year; ~18-month lag hides recent filings.</text>

  <!-- Panel 2: Assignee Concentration Donut -->
  <rect x="331" y="6" width="256" height="272" rx="12" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.3"/>
  <text x="347" y="30" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1E1510">No Single Owner Yet</text>
  <text x="347" y="46" font-size="10" font-family="JetBrains Mono, monospace" fill="#8A6A4E">Share of all 81 published filings</text>
  <circle cx="459" cy="142" r="54" fill="none" stroke="#EDE4D5" stroke-width="22"/>
  <circle cx="459" cy="142" r="54" fill="none" stroke="#1E1510" stroke-width="22" stroke-dasharray="226.3 339.3" transform="rotate(-90 459 142)"/>
  <circle cx="459" cy="142" r="54" fill="none" stroke="#A84223" stroke-width="22" stroke-dasharray="71.3 339.3" stroke-dashoffset="-226.3" transform="rotate(-90 459 142)"/>
  <text x="459" y="138" text-anchor="middle" font-size="22" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#1E1510">66.7%</text>
  <text x="459" y="155" text-anchor="middle" font-size="9" font-family="JetBrains Mono, monospace" fill="#6B5340">SMALL ENTRANTS</text>
  <g font-family="Inter Tight, sans-serif" font-size="11">
    <rect x="350" y="220" width="10" height="10" rx="2" fill="#A84223"/><text x="366" y="229" fill="#1E1510">Top 5 Owners: 21.0%</text>
    <rect x="350" y="242" width="10" height="10" rx="2" fill="#1E1510"/><text x="366" y="251" fill="#1E1510">Small Entrants: 66.7%</text>
  </g>

  <!-- Panel 3: Patent Group Overlap & Region -->
  <rect x="599" y="6" width="277" height="272" rx="12" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.3"/>
  <text x="615" y="30" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1E1510">Where Filings Cluster Today</text>
  <text x="615" y="46" font-size="10" font-family="JetBrains Mono, monospace" fill="#8A6A4E">Patent Group Share &amp; Region</text>
  <g font-family="Inter Tight, sans-serif" font-size="11">
    <text x="615" y="76" fill="#1E1510" font-weight="600">Number Solvers (G06F)</text><text x="858" y="76" text-anchor="end" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1E1510">86.4%</text>
    <rect x="615" y="83" width="243" height="10" rx="4" fill="#EDE4D5"/><rect x="615" y="83" width="210" height="10" rx="4" fill="#1E1510"/>

    <text x="615" y="114" fill="#1E1510" font-weight="600">Learning Math (G06N)</text><text x="858" y="114" text-anchor="end" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">85.2%</text>
    <rect x="615" y="121" width="243" height="10" rx="4" fill="#EDE4D5"/><rect x="615" y="121" width="207" height="10" rx="4" fill="#4A3728"/>

    <text x="615" y="152" fill="#1E1510" font-weight="600">Image Data (G06T)</text><text x="858" y="152" text-anchor="end" font-family="JetBrains Mono, monospace" font-weight="700" fill="#8A6A4E">12.3%</text>
    <rect x="615" y="159" width="243" height="10" rx="4" fill="#EDE4D5"/><rect x="615" y="159" width="30" height="10" rx="4" fill="#8A6A4E"/>

    <text x="615" y="190" fill="#1E1510" font-weight="600">Chemistry &amp; Materials (G16C)</text><text x="858" y="190" text-anchor="end" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">9.9%</text>
    <rect x="615" y="197" width="243" height="10" rx="4" fill="#EDE4D5"/><rect x="615" y="197" width="24" height="10" rx="4" fill="#A84223"/>
  </g>
  <rect x="615" y="222" width="243" height="42" rx="8" fill="#F3E2DA" stroke="#A84223" stroke-width="1"/>
  <text x="625" y="239" font-size="10.5" font-family="Inter Tight, sans-serif" font-weight="700" fill="#A84223">Region: 59 of 81 filed via China</text>
  <text x="625" y="255" font-size="10" font-family="Inter Tight, sans-serif" fill="#4A3728">US &amp; EU giants (e.g. Siemens) just starting</text>
</svg>
"""

SVG_PATENT_HEATMAP = """
<svg viewBox="0 0 880 285" role="img" aria-label="Patent density versus open unclaimed space heatmap" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="277" rx="14" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.4"/>
  <g font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#4A3728" text-anchor="middle">
    <text x="335" y="34">OFFLINE TRAINING</text>
    <text x="495" y="34">LIVE EDGE SPEED</text>
    <text x="655" y="34">HARD SAFETY WALLS</text>
    <text x="805" y="34">SELF-AUDIT CHECK</text>
  </g>
  <g font-family="Inter Tight, sans-serif" font-size="12" font-weight="700" fill="#1E1510">
    <text x="22" y="78">Fast Physics Models</text>
    <text x="22" y="136">Control &amp; Cooling</text>
    <text x="22" y="194">Sensing &amp; Navigation</text>
    <text x="22" y="252">Live Rule Finding</text>
  </g>
  <!-- Rust=Crowded, Toasted Cream=Early, Espresso=Wide Open -->
  <!-- Row 1 -->
  <rect x="262" y="50" width="146" height="44" rx="8" fill="#F3E2DA" stroke="#A84223"/><text x="335" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#A84223">CROWDED</text>
  <rect x="422" y="50" width="146" height="44" rx="8" fill="#EDE4D5" stroke="#B8A68E"/><text x="495" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#6B5340">EARLY</text>
  <rect x="582" y="50" width="146" height="44" rx="8" fill="#1E1510"/><text x="655" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
  <rect x="742" y="50" width="122" height="44" rx="8" fill="#1E1510"/><text x="803" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
  <!-- Row 2 -->
  <rect x="262" y="108" width="146" height="44" rx="8" fill="#EDE4D5" stroke="#B8A68E"/><text x="335" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#6B5340">EARLY</text>
  <rect x="422" y="108" width="146" height="44" rx="8" fill="#EDE4D5" stroke="#B8A68E"/><text x="495" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#6B5340">EARLY</text>
  <rect x="582" y="108" width="146" height="44" rx="8" fill="#1E1510"/><text x="655" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
  <rect x="742" y="108" width="122" height="44" rx="8" fill="#1E1510"/><text x="803" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
  <!-- Row 3 -->
  <rect x="262" y="166" width="146" height="44" rx="8" fill="#F3E2DA" stroke="#A84223"/><text x="335" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#A84223">CROWDED</text>
  <rect x="422" y="166" width="146" height="44" rx="8" fill="#EDE4D5" stroke="#B8A68E"/><text x="495" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#6B5340">EARLY</text>
  <rect x="582" y="166" width="146" height="44" rx="8" fill="#1E1510"/><text x="655" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
  <rect x="742" y="166" width="122" height="44" rx="8" fill="#1E1510"/><text x="803" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
  <!-- Row 4 -->
  <rect x="262" y="224" width="146" height="44" rx="8" fill="#EDE4D5" stroke="#B8A68E"/><text x="335" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#6B5340">EARLY</text>
  <rect x="422" y="224" width="146" height="44" rx="8" fill="#1E1510"/><text x="495" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
  <rect x="582" y="224" width="146" height="44" rx="8" fill="#1E1510"/><text x="655" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
  <rect x="742" y="224" width="122" height="44" rx="8" fill="#1E1510"/><text x="803" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#FCF9F3">★ WIDE OPEN</text>
</svg>
"""

SVG_VERIFIED_PROOFS = """
<svg viewBox="0 0 880 300" role="img" aria-label="Seven measured improvements in reproducible tests" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="292" rx="14" fill="#FCF9F3" stroke="#D8CBB8" stroke-width="1.4"/>
  <g font-family="Inter Tight, sans-serif">
    <text x="22" y="44" font-size="12" font-weight="700" fill="#1E1510">Smooth-Average Rule Finding (5% Noise)</text>
    <rect x="370" y="31" width="380" height="18" rx="5" fill="#1E1510"/>
    <text x="762" y="45" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1E1510">2,455× lower err</text>

    <text x="22" y="84" font-size="12" font-weight="700" fill="#1E1510">Hard Wall Enforcement vs. Weak Weight</text>
    <rect x="370" y="71" width="332" height="18" rx="5" fill="#A84223"/>
    <text x="714" y="85" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">877× lower err</text>

    <text x="22" y="124" font-size="12" font-weight="700" fill="#1E1510">Plain Distance Fit Under 10% Broken Spikes</text>
    <rect x="370" y="111" width="256" height="18" rx="5" fill="#4A3728"/>
    <text x="638" y="125" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">150× lower err</text>

    <text x="22" y="164" font-size="12" font-weight="700" fill="#1E1510">8 Smart Anchor Spots vs. Full 200-Spot Grid</text>
    <rect x="370" y="151" width="186" height="18" rx="5" fill="#6B5340"/>
    <text x="568" y="165" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#6B5340">25× less work</text>

    <text x="22" y="204" font-size="12" font-weight="700" fill="#1E1510">Self-Checking Tracker vs. Blind Forecast</text>
    <rect x="370" y="191" width="160" height="18" rx="5" fill="#8A6A4E"/>
    <text x="542" y="205" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#6B5340">14× tighter lock</text>

    <text x="22" y="244" font-size="12" font-weight="700" fill="#1E1510">Smooth Fade Window vs. Sharp Cliff Cut</text>
    <rect x="370" y="231" width="154" height="18" rx="5" fill="#8A6A4E"/>
    <text x="536" y="245" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#6B5340">13.7× sharper</text>

    <text x="22" y="280" font-size="12" font-weight="700" fill="#1E1510">Following a Moving Wave vs. Fixed Camera</text>
    <rect x="370" y="267" width="114" height="18" rx="5" fill="#B8A68E"/>
    <text x="496" y="281" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">4.97× capture (100%)</text>
  </g>
</svg>
"""

SVG_ARCHITECTURE_STACK = """
<svg viewBox="0 0 880 285" role="img" aria-label="Three-layer system architecture" style="width:100%;height:auto;display:block">
  <!-- Top -->
  <rect x="20" y="14" width="840" height="74" rx="12" fill="#FCF9F3" stroke="#8A6A4E" stroke-width="1.6"/>
  <text x="42" y="42" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#6B5340">HUMAN SIGN-OFF &amp; PROOF GATE</text>
  <text x="42" y="68" font-size="15" font-family="Inter Tight, sans-serif" font-weight="600" fill="#1E1510">Plain-word records, exact break tests, and human approval before any claim controls hardware</text>

  <path d="M440 88 L440 106" stroke="#8A6A4E" stroke-width="2"/>

  <!-- Middle -->
  <rect x="20" y="106" width="840" height="74" rx="12" fill="#EDE4D5" stroke="#4A3728" stroke-width="1.6"/>
  <text x="42" y="134" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">SELF-CHECKING SENSOR &amp; NOISE ENGINE</text>
  <text x="42" y="160" font-size="15" font-family="Inter Tight, sans-serif" font-weight="600" fill="#1E1510">Live drift alarms, spike-proof sensor blending (150×), and smooth-average rule finding (2,455×)</text>

  <path d="M440 180 L440 198" stroke="#8A6A4E" stroke-width="2"/>

  <!-- Bottom -->
  <rect x="20" y="198" width="840" height="74" rx="12" fill="#1E1510"/>
  <text x="42" y="226" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#D8CBB8">HARD PHYSICAL WALLS &amp; FAST MATH</text>
  <text x="42" y="252" font-size="15" font-family="Inter Tight, sans-serif" font-weight="600" fill="#FCF9F3">Millisecond safety brakes (0 wall crossings), hard-wall models (877×), and 8 smart anchor spots (25×)</text>
</svg>
"""

SVG_GTM_ROADMAP = """
<svg viewBox="0 0 880 240" role="img" aria-label="Three-step commercial rollout" style="width:100%;height:auto;display:block">
  <!-- First -->
  <rect x="10" y="20" width="268" height="200" rx="14" fill="#FCF9F3" stroke="#A84223" stroke-width="1.8"/>
  <rect x="26" y="36" width="96" height="22" rx="11" fill="#F3E2DA"/>
  <text x="74" y="51" text-anchor="middle" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">START NOW</text>
  <text x="26" y="84" font-size="17" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#1E1510">Add a Safety Layer First</text>
  <text x="26" y="114" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#4A3728">Sit in front of existing cooling,</text>
  <text x="26" y="132" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#4A3728">robot, or simulation software.</text>
  <text x="26" y="158" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#4A3728">Catch wall slips &amp; sensor drift</text>
  <text x="26" y="176" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#4A3728">before real hardware trips.</text>
  <text x="26" y="204" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#A84223">Low friction · 30-day trial</text>

  <path d="M284 120 L304 120" stroke="#8A6A4E" stroke-width="2.2" stroke-linecap="round"/>

  <!-- Next -->
  <rect x="306" y="20" width="268" height="200" rx="14" fill="#EDE4D5" stroke="#4A3728" stroke-width="1.8"/>
  <rect x="322" y="36" width="118" height="22" rx="11" fill="#FCF9F3"/>
  <text x="381" y="51" text-anchor="middle" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">YEAR 1–2</text>
  <text x="322" y="84" font-size="17" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#1E1510">Verified Fast Simulator</text>
  <text x="322" y="114" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#4A3728">Replace slow grid runs with</text>
  <text x="322" y="132" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#4A3728">hard-wall fast models.</text>
  <text x="322" y="158" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#4A3728">Every answer ships with a live</text>
  <text x="322" y="176" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#4A3728">error bound and break test.</text>
  <text x="322" y="204" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#4A3728">Large contracts · Hard to copy</text>

  <path d="M580 120 L600 120" stroke="#8A6A4E" stroke-width="2.2" stroke-linecap="round"/>

  <!-- Long Term -->
  <rect x="602" y="20" width="268" height="200" rx="14" fill="#1E1510"/>
  <rect x="618" y="36" width="118" height="22" rx="11" fill="#4A3728"/>
  <text x="677" y="51" text-anchor="middle" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#FCF9F3">YEAR 3+</text>
  <text x="618" y="84" font-size="17" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#FCF9F3">Physical Operating Layer</text>
  <text x="618" y="114" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#EDE4D5">Reading sensors, checking the math,</text>
  <text x="618" y="132" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#EDE4D5">and safe control across fleets</text>
  <text x="618" y="158" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#EDE4D5">of power plants, server halls,</text>
  <text x="618" y="176" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#EDE4D5">aircraft, and factory lines.</text>
  <text x="618" y="204" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#D8CBB8">Everyday plant software</text>
</svg>
"""


def build_html() -> str:
    slides: list[dict[str, str]] = [
        # SLIDE 1: COVER
        {
            "kicker": "PHYSICAL-WORLD AI · DECEMBER 2026",
            "title": "Physical-World AI Needs Hard Walls, Not Just Faster Guesses",
            "subhead": "A 1% mistake in text is a typo; in a server hall, aircraft, or factory, it breaks real hardware.",
            "notes": "Open by framing the shift from word-predicting AI to machine-controlling AI. Every number on this deck is pinned to a verified December 2026 source or a live reproducible test.",
            "body": f"""
            <div class="cover-grid">
              <div class="cover-left">
                <p class="lead">Plain everyday words anyone can follow. No advanced math assumed. Every market figure, startup milestone, patent trend, and lab test is tied to a verified source.</p>
                <div class="kpi-grid">
                  <div class="kpi"><div class="kpi-val">$803B–$828B</div><div class="kpi-lbl">2026 Top-5 AI Build Budget</div></div>
                  <div class="kpi"><div class="kpi-val">17 Leaders</div><div class="kpi-lbl">$61B Robot-Brain Value</div></div>
                  <div class="kpi"><div class="kpi-val">+1,400%</div><div class="kpi-lbl">Physics-AI Patent Surge</div></div>
                  <div class="kpi"><div class="kpi-val">15 / 15 Pass</div><div class="kpi-lbl">Reproducible Break Tests</div></div>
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
            "title": "Word Software Can Retry for Free — Physical Machines Cannot",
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
            "title": "Ten Years of Physics AI Led to One Gap: Speed With Guaranteed Walls",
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
            "title": "Six Physical and Data Laws Break Unchecked AI in Real Plants",
            "subhead": "Noise, weak walls, broken spikes, shaking tradeoffs, slow grids, and blind trackers each fail in a measured way.",
            "notes": "Each card pairs a simple visual of the failure with the exact error measured in our reproducible tests.",
            "body": f"""
            <div class="six-grid">
              <div class="limit-card">{MINI_NOISE}<div class="tag">NOISY SENSORS</div><h4>Noisy Readings Explode</h4><p>Subtracting noisy neighbors blows up rule error to <strong>1,006.7%</strong>. Smooth averages cut it 2,455×.</p></div>
              <div class="limit-card">{MINI_WALL}<div class="tag">SOFT WALLS</div><h4>Walls Hide Real Drift</h4><p>A tiny inside score (0.00059) still hides a <strong>58.18%</strong> real heat error when walls are weak.</p></div>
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
            "title": "Buyers Pay for Fast Decisions That Cannot Silently Cross a Limit",
            "subhead": "Old tools sit in the safe-but-slow corner; most new AI sits in the fast-but-unproven corner.",
            "notes": "Old vendors sit top-left (safe, slow). Most new AI startups sit bottom-right or middle-right (fast, uncertified). Top-right is the wide-open commercial wedge.",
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
            "title": "Six Physical Industries Are Racing to Replace Slow Guesswork",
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
            "title": "Cooling Lag Costs Server Output, While GPS Jamming Hits 1,500+ Flights Daily",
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
            "title": "Fast Design Models and $61B Robot Brains Still Lack Hard Safety Brakes",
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
            "title": "Software Predictions Only Matter When Tied to Real Satellites and Wet Labs",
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
            "title": "Physics-AI Patents Grew +1,400% Since 2021, Yet Two-Thirds Sit With Small Filers",
            "subhead": "No single company owns the field yet, and Western industrial leaders are only starting to file.",
            "notes": "Walk through all three verified PatSnap charts (Sep 2026): 1 to 15 to 36 filings, top-5 hold only 21%, and 59 of 81 are routed through China — leaving US/EU space wide open.",
            "body": f"""
            {SVG_PATENT_CHARTS}
            <div class="callout-bar">
              <strong>What This Means:</strong> Two-thirds of all filings sit across small one- or two-patent entrants. Western industrial software giants (such as Siemens, <code>WO2025023920A1</code>, Jan 2025) are only beginning to file.
            </div>
            """,
        },
        # SLIDE 11: OPEN PATENT SPACE
        {
            "kicker": "OPEN PATENT SPACE",
            "title": "Offline Training Is Crowded — Hard Walls and Live Self-Checks Are Wide Open",
            "subhead": "Four unclaimed patent areas sit where live speed meets guaranteed physical limits.",
            "notes": "Skip generic offline soft-penalty models (rust boxes). File in the dark espresso boxes: hard safety walls, live self-audits, and noise-proof edge rule finding.",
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
            "title": "Fixing the Exact Failure Mode Cuts Error by 14× to 2,455×",
            "subhead": "Every bar below comes from a repeatable test anyone can run in two seconds.",
            "notes": "Every bar comes from a fixed-seed test anyone can re-run in two seconds with no special hardware.",
            "body": f"""
            {SVG_VERIFIED_PROOFS}
            <div class="callout-bar">
              <strong>Why This Holds Up Under Scrutiny:</strong> Every claim is backed by an open break-test that shows the naive method failing and proves the exact fix.
            </div>
            """,
        },
        # SLIDE 13: ARCHITECTURE
        {
            "kicker": "HOW IT FITS TOGETHER",
            "title": "Hard Walls at the Bottom, Self-Checking Sensors in the Middle, Human Sign-Off on Top",
            "subhead": "Combining all three layers prevents silent failures without slowing down live decisions.",
            "notes": "Old vendors sell slow safety; new startups sell fast uncertified guesses. Combining all three layers creates a durable moat.",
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
            "title": "Land in 30 Days as a Safety Layer — Never Ask a Plant to Rip Out Working Gear",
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
            "title": "Four Buyer Groups Have Urgent Daily Losses We Can Measure Today",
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
                  <td>&lt;10s reaction · 0 heat breaches</td>
                </tr>
                <tr>
                  <td><div class="buyer-cell"><span class="mini-ico">{ICON_SIM}</span><strong>Aerospace &amp; Auto Teams</strong></div></td>
                  <td>Slow grid runs stall wing, battery &amp; heat design</td>
                  <td>Hard-wall 8-anchor fast design models</td>
                  <td>25× less work · 877× lower wall error</td>
                </tr>
                <tr>
                  <td><div class="buyer-cell"><span class="mini-ico">{ICON_SENSING}</span><strong>Aviation, Drones &amp; Defense</strong></div></td>
                  <td>1,500+ daily GPS-jammed flights &amp; sensor spikes</td>
                  <td>Self-checking magnetic &amp; motion sensor blending</td>
                  <td>14× tighter lock · 150× spike defense</td>
                </tr>
                <tr>
                  <td><div class="buyer-cell"><span class="mini-ico">{ICON_ROBOT}</span><strong>Robotics &amp; Factory Lines</strong></div></td>
                  <td>Learned robot controls fail on new weights and noisy sensors</td>
                  <td>Live smooth rule finding + hard safety brake</td>
                  <td>2,455× lower noise error · 0 wall breaches</td>
                </tr>
              </tbody>
            </table>
            """,
        },
        # SLIDE 16: GLOSSARY & SOURCES
        {
            "kicker": "GLOSSARY & SOURCES",
            "title": "Plain Words Matched to Formal Engineering Names and December 2026 Sources",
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

    slides_html = []
    for idx, s in enumerate(slides, start=1):
        active = " active" if idx == 1 else ""
        slides_html.append(
            f"""
            <section class="slide{active}" data-idx="{idx}" aria-label="Slide {idx}: {s['title']}">
              <header class="slide-head">
                <div class="kicker">{s['kicker']}</div>
                <h2>{s['title']}</h2>
                <p class="subhead">{s.get('subhead', '')}</p>
              </header>
              <div class="slide-body">{s['body']}</div>
              <aside class="presenter-note" hidden><strong>Presenter Note:</strong> {s['notes']}</aside>
              <footer class="slide-foot">
                <span>Industry &amp; Research Deck (Dec 2026)</span>
                <span>Slide {idx} / {len(slides)}</span>
              </footer>
            </section>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Physical-World AI: Research, Startups &amp; Open Patent Space — Keynote Deck</title>
  <style>
    @font-face {{ font-family: 'Fraunces'; src: url('../guide/fonts/fraunces-latin-400-normal.woff2') format('woff2'); font-weight: 400 700; font-display: swap; }}
    @font-face {{ font-family: 'Inter Tight'; src: url('../guide/fonts/inter-tight-latin-400-normal.woff2') format('woff2'); font-weight: 400; font-display: swap; }}
    @font-face {{ font-family: 'Inter Tight'; src: url('../guide/fonts/inter-tight-latin-500-normal.woff2') format('woff2'); font-weight: 500 700; font-display: swap; }}
    @font-face {{ font-family: 'JetBrains Mono'; src: url('../guide/fonts/jetbrains-mono-latin-400-normal.woff2') format('woff2'); font-weight: 400 700; font-display: swap; }}

    :root {{
      --cream: #F6F1E7;
      --foam: #FCF9F3;
      --toasted: #EDE4D5;
      --latte: #D8CBB8;
      --caramel: #8A6A4E;
      --roast: #4A3728;
      --espresso: #1E1510;
      --rust: #A84223;
      --rust-wash: #F3E2DA;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: #17110D;
      color: var(--espresso);
      font-family: 'Inter Tight', system-ui, -apple-system, sans-serif;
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
      background: #110C09;
      color: var(--cream);
      border-bottom: 1px solid #2D211A;
      font-size: 0.85rem;
      flex-wrap: wrap;
    }}
    .deck-bar a, .deck-bar button {{
      color: var(--cream);
      background: #241A14;
      border: 1px solid #3B2C22;
      border-radius: 7px;
      padding: 0.35rem 0.7rem;
      font-size: 0.8rem;
      font-family: inherit;
      text-decoration: none;
      cursor: pointer;
    }}
    .deck-bar button:hover, .deck-bar a:hover {{ background: #34261D; }}
    .deck-bar .primary-btn {{ background: var(--rust); border-color: var(--rust); font-weight: 600; color: var(--foam); }}
    .stage {{
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 1.25rem;
    }}
    .slide {{
      display: none;
      width: min(1160px, 100%);
      min-height: 660px;
      background: var(--cream);
      border-radius: 18px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.48);
      padding: 1.95rem 2.35rem 1.45rem;
      flex-direction: column;
      justify-content: space-between;
      gap: 0.9rem;
    }}
    .slide.active {{ display: flex; }}
    .slide-head .kicker {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.74rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      color: var(--rust);
      margin-bottom: 0.3rem;
    }}
    .slide-head h2 {{
      margin: 0;
      font-family: 'Fraunces', Georgia, serif;
      font-size: clamp(1.42rem, 2.45vw, 2.02rem);
      line-height: 1.18;
      letter-spacing: -0.015em;
      color: var(--espresso);
    }}
    .slide-head .subhead {{ margin: 0.35rem 0 0; font-size: 0.98rem; line-height: 1.45; color: var(--roast); max-width: 78ch; }}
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
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.72rem;
      color: var(--caramel);
      border-top: 1px solid var(--latte);
      padding-top: 0.6rem;
    }}
    .cover-grid {{ display: grid; grid-template-columns: 1.06fr 1fr; gap: 1.45rem; align-items: center; }}
    .lead {{ font-size: 1.04rem; line-height: 1.55; color: var(--roast); margin: 0 0 1rem; }}
    .kpi-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.75rem; margin-bottom: 1.05rem; }}
    .kpi {{ background: var(--foam); border: 1px solid var(--latte); border-radius: 12px; padding: 0.78rem 0.95rem; }}
    .kpi-val {{ font-family: 'Fraunces', Georgia, serif; font-size: 1.42rem; font-weight: 700; color: var(--espresso); }}
    .kpi-lbl {{ font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: var(--caramel); margin-top: 0.15rem; }}
    .cover-links {{ display: flex; gap: 0.6rem; flex-wrap: wrap; }}
    .btn-solid {{ background: var(--espresso); color: var(--foam); padding: 0.55rem 0.95rem; border-radius: 9px; text-decoration: none; font-size: 0.86rem; font-weight: 600; }}
    .btn-ghost {{ background: var(--foam); color: var(--espresso); border: 1px solid var(--latte); padding: 0.55rem 0.9rem; border-radius: 9px; text-decoration: none; font-size: 0.86rem; font-weight: 600; }}
    .callout-bar {{
      background: var(--rust-wash);
      border-left: 4px solid var(--rust);
      padding: 0.72rem 1rem;
      border-radius: 8px;
      font-size: 0.92rem;
      line-height: 1.45;
      color: var(--espresso);
    }}
    .callout-bar.dark-bar {{ background: var(--toasted); border-left-color: var(--espresso); }}
    .three-col {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.8rem; }}
    .mini-card {{ background: var(--foam); border: 1px solid var(--latte); border-radius: 11px; padding: 0.78rem 0.95rem; font-size: 0.87rem; line-height: 1.45; color: var(--roast); }}
    .dark-card {{ background: var(--espresso); border-color: var(--espresso); color: var(--cream); }}
    .six-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.8rem; }}
    .limit-card, .vert-card {{
      background: var(--foam);
      border: 1px solid var(--latte);
      border-radius: 12px;
      padding: 0.82rem 0.95rem;
    }}
    .limit-card h4, .vert-card h4 {{ margin: 0.25rem 0 0.25rem; font-size: 0.98rem; font-family: 'Fraunces', Georgia, serif; color: var(--espresso); }}
    .limit-card p, .vert-card p {{ margin: 0.2rem 0; font-size: 0.84rem; line-height: 1.42; color: var(--roast); }}
    .muted {{ color: var(--caramel) !important; }}
    .tag {{ font-family: 'JetBrains Mono', monospace; font-size: 0.67rem; font-weight: 700; color: var(--rust); letter-spacing: 0.04em; }}
    .vert-ico {{ width: 40px; height: 40px; border-radius: 10px; display: inline-flex; align-items: center; justify-content: center; margin-bottom: 0.25rem; background: var(--toasted); color: var(--espresso); border: 1px solid var(--latte); }}
    .two-col {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.95rem; }}
    .deep-card {{
      background: var(--foam);
      border: 1px solid var(--latte);
      border-radius: 13px;
      padding: 0.95rem 1.05rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 0.5rem;
    }}
    .deep-card h3 {{ margin: 0.18rem 0 0.3rem; font-family: 'Fraunces', Georgia, serif; font-size: 1.12rem; color: var(--espresso); }}
    .deep-card ul {{ margin: 0; padding-left: 1.05rem; font-size: 0.85rem; line-height: 1.46; color: var(--roast); }}
    .deep-card li {{ margin-bottom: 0.35rem; }}
    .gloss li {{ font-size: 0.82rem; margin-bottom: 0.3rem; }}
    .gap-box {{
      background: var(--toasted);
      border-left: 3.5px solid var(--espresso);
      padding: 0.58rem 0.78rem;
      border-radius: 7px;
      font-size: 0.82rem;
      line-height: 1.4;
      color: var(--espresso);
    }}
    .buyer-table {{
      width: 100%;
      border-collapse: collapse;
      background: var(--foam);
      border-radius: 12px;
      overflow: hidden;
      border: 1px solid var(--latte);
      font-size: 0.88rem;
    }}
    .buyer-table th {{
      text-align: left;
      background: var(--espresso);
      color: var(--cream);
      padding: 0.75rem 0.9rem;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.74rem;
      letter-spacing: 0.03em;
    }}
    .buyer-table td {{
      padding: 0.85rem 0.9rem;
      border-bottom: 1px solid var(--latte);
      vertical-align: middle;
      line-height: 1.45;
      color: var(--roast);
    }}
    .buyer-table tr:nth-child(even) td {{ background: #FBF7F0; }}
    .buyer-table tr:last-child td {{ border-bottom: none; }}
    .buyer-cell {{ display: flex; align-items: center; gap: 0.55rem; color: var(--espresso); }}
    .mini-ico {{ width: 32px; height: 32px; border-radius: 8px; background: var(--toasted); color: var(--espresso); display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; }}
    .presenter-note {{
      background: var(--toasted);
      border: 1px solid var(--caramel);
      border-radius: 8px;
      padding: 0.6rem 0.85rem;
      font-size: 0.82rem;
      color: var(--espresso);
    }}
    .dots {{ display: flex; gap: 5px; align-items: center; }}
    .dot {{
      width: 8px; height: 8px; border-radius: 99px; background: #5C4738; border: none; padding: 0; cursor: pointer;
    }}
    .dot.active {{ width: 22px; background: var(--rust); }}

    body.overview .stage {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(460px, 1fr)); gap: 1.25rem; align-items: stretch; }}
    body.overview .slide {{ display: flex; min-height: auto; cursor: pointer; }}

    @media (max-width: 860px) {{
      .cover-grid, .two-col, .three-col, .six-grid {{ grid-template-columns: 1fr; }}
      .slide {{ padding: 1.2rem; }}
    }}
    @media print {{
      body {{ background: #ffffff; }}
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
      <strong style="margin-left:0.35rem;font-family:'JetBrains Mono',monospace;font-size:0.78rem">INDUSTRY &amp; RESEARCH DECK</strong>
    </div>
    <div class="dots" id="dots"></div>
    <div style="display:flex;gap:0.45rem;align-items:center">
      <button type="button" id="prevBtn">← Prev</button>
      <span id="counter" style="font-family:'JetBrains Mono',monospace;font-size:0.78rem">1 / {len(slides)}</span>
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
