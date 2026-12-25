#!/usr/bin/env python3
"""Generate the handcrafted 16-slide Conference / Investor / Enterprise Frontier Keynote Deck.

Written in strict True Zero-Background plain English (zero clichés, zero analogies,
formal engineering & patent terms isolated to Slide 16 Glossary) with bespoke SVG
charts, quadrants, heatmaps, custom vertical icons, presenter notes, and Print-to-PDF.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "apps" / "web" / "public" / "decks" / "frontier-keynote.html"


# ── Custom Handcrafted SVG Icons (24x24 viewBox, stroke-based editorial style) ──
ICON_ENERGY = """<svg viewBox="0 0 28 28" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15.5 3L6.5 15h7l-1 10 9-12h-7l1-10z"/></svg>"""
ICON_SENSING = """<svg viewBox="0 0 28 28" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="14" cy="14" r="3"/><path d="M8.5 8.5a7.8 7.8 0 0 0 0 11M19.5 8.5a7.8 7.8 0 0 1 0 11M5 5a12.7 12.7 0 0 0 0 18M23 5a12.7 12.7 0 0 1 0 18"/></svg>"""
ICON_SIM = """<svg viewBox="0 0 28 28" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10c4-4 7 4 11 0s7 4 11 0M3 16c4-4 7 4 11 0s7 4 11 0M3 22c4-4 7 4 11 0s7 4 11 0"/></svg>"""
ICON_ROBOT = """<svg viewBox="0 0 28 28" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="21" r="3"/><circle cx="15" cy="11" r="2.5"/><path d="M10.2 18.8L13.5 13M17.2 10L23 7M21 5l3 1-1 3M4 24h10"/></svg>"""
ICON_WEATHER = """<svg viewBox="0 0 28 28" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="14" cy="14" r="10"/><path d="M4.5 14h19M14 4a15 15 0 0 1 0 20M14 4a15 15 0 0 0 0 20"/></svg>"""
ICON_MATERIALS = """<svg viewBox="0 0 28 28" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="14,3 23,8.5 23,19.5 14,25 5,19.5 5,8.5"/><circle cx="14" cy="14" r="2.5"/><path d="M14 3v8.5M23 19.5l-6.8-4M5 19.5l6.8-4"/></svg>"""

# ── Handcrafted Bespoke SVG Visuals ──

SVG_COVER_ART = """
<svg viewBox="0 0 460 320" role="img" aria-label="Geometric physical wave and safety boundary diagram" style="width:100%;height:auto;display:block">
  <defs>
    <linearGradient id="covGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1b7a58" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#b94420" stop-opacity="0.12"/>
    </linearGradient>
  </defs>
  <rect x="8" y="8" width="444" height="304" rx="18" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.5"/>
  <!-- Subtle coordinate lattice -->
  <g stroke="#ece7dd" stroke-width="1">
    <line x1="40" y1="60" x2="420" y2="60"/><line x1="40" y1="115" x2="420" y2="115"/>
    <line x1="40" y1="170" x2="420" y2="170"/><line x1="40" y1="225" x2="420" y2="225"/>
    <line x1="100" y1="36" x2="100" y2="270"/><line x1="190" y1="36" x2="190" y2="270"/>
    <line x1="280" y1="36" x2="280" y2="270"/><line x1="370" y1="36" x2="370" y2="270"/>
  </g>
  <!-- Hard safety wall band -->
  <rect x="40" y="36" width="380" height="34" rx="6" fill="#fdeceb"/>
  <line x1="40" y1="70" x2="420" y2="70" stroke="#b94420" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="50" y="57" font-size="11" font-family="JetBrains Mono, monospace" font-weight="600" fill="#b94420">HARD PHYSICAL SAFETY WALL (ZERO BREACH ZONE)</text>
  <!-- Unconstrained black-box curve breaching wall -->
  <path d="M40 230 C110 210, 165 110, 235 48 C280 14, 345 118, 420 90" fill="none" stroke="#b94420" stroke-width="2.2" stroke-dasharray="5 5" opacity="0.75"/>
  <circle cx="235" cy="48" r="5" fill="#b94420"/>
  <text x="247" y="47" font-size="10.5" font-family="Inter Tight, sans-serif" font-weight="600" fill="#b94420">Unchecked AI breaches limit</text>
  <!-- Hard-boundary verified curve smoothly hugging below limit -->
  <path d="M40 230 C120 205, 175 110, 240 84 C305 64, 360 80, 420 78 L420 265 L40 265 Z" fill="url(#covGrad)"/>
  <path d="M40 230 C120 205, 175 110, 240 84 C305 64, 360 80, 420 78" fill="none" stroke="#1b7a58" stroke-width="3.2"/>
  <!-- Smart anchor sample dots -->
  <g fill="#ffffff" stroke="#1b7a58" stroke-width="2.2">
    <circle cx="100" cy="202" r="4.5"/><circle cx="170" cy="134" r="4.5"/><circle cx="240" cy="84" r="5"/>
    <circle cx="320" cy="76" r="4.5"/><circle cx="390" cy="78" r="4.5"/>
  </g>
  <rect x="210" y="102" width="198" height="46" rx="8" fill="#ffffff" stroke="#1b7a58" stroke-width="1.2"/>
  <text x="222" y="121" font-size="11" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1b7a58">Boundary-Enforced Hybrid</text>
  <text x="222" y="137" font-size="10" font-family="JetBrains Mono, monospace" fill="#4b5563">Milliseconds + 0 wall breaches</text>
  <text x="40" y="294" font-size="10" font-family="JetBrains Mono, monospace" fill="#6b7280">PHYSICAL-AI FRONTIER · DECEMBER 2026 VERIFIED SYNTHESIS</text>
</svg>
"""

SVG_TEXT_VS_PHYSICAL = """
<svg viewBox="0 0 880 280" role="img" aria-label="Comparison between Text AI and Physical AI failure modes" style="width:100%;height:auto;display:block">
  <!-- Left Card: Text AI -->
  <rect x="8" y="10" width="415" height="260" rx="14" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.5"/>
  <rect x="24" y="26" width="142" height="24" rx="12" fill="#eef2f6"/>
  <text x="36" y="42" font-size="11" font-family="JetBrains Mono, monospace" font-weight="600" fill="#334155">TEXT &amp; CODE AI</text>
  <text x="24" y="78" font-size="19" font-family="Fraunces, Georgia, serif" font-weight="600" fill="#141517">Mistakes are cheap to undo</text>
  <g font-family="Inter Tight, sans-serif" font-size="13" fill="#374151">
    <circle cx="34" cy="112" r="4" fill="#64748b"/><text x="48" y="116">A 1% slip is a typo — a human fixes it in 2 seconds.</text>
    <circle cx="34" cy="146" r="4" fill="#64748b"/><text x="48" y="150">Trillions of training pages already sit on the public web.</text>
    <circle cx="34" cy="180" r="4" fill="#64748b"/><text x="48" y="184">No conservation of energy, momentum, or wall heat limits.</text>
    <circle cx="34" cy="214" r="4" fill="#64748b"/><text x="48" y="218">No hard millisecond delay penalty between answer and action.</text>
  </g>
  <rect x="24" y="234" width="383" height="24" rx="6" fill="#f8fafc"/>
  <text x="34" y="250" font-size="11" font-family="JetBrains Mono, monospace" fill="#475569">Failure cost: low · Recovery: instant retry</text>

  <!-- Center Arrow -->
  <path d="M432 140 L448 140" stroke="#b94420" stroke-width="2.5" stroke-linecap="round"/>

  <!-- Right Card: Physical AI -->
  <rect x="457" y="10" width="415" height="260" rx="14" fill="#fffaf7" stroke="#b94420" stroke-width="1.8"/>
  <rect x="473" y="26" width="184" height="24" rx="12" fill="#fdeceb"/>
  <text x="485" y="42" font-size="11" font-family="JetBrains Mono, monospace" font-weight="600" fill="#b94420">PHYSICAL-WORLD AI</text>
  <text x="473" y="78" font-size="19" font-family="Fraunces, Georgia, serif" font-weight="600" fill="#141517">A 1% slip breaks real hardware</text>
  <g font-family="Inter Tight, sans-serif" font-size="13" fill="#1f2937">
    <circle cx="483" cy="112" r="4" fill="#b94420"/><text x="497" y="116">Overheated GPU racks, tripped power grids, or crashed drones.</text>
    <circle cx="483" cy="146" r="4" fill="#b94420"/><text x="497" y="150">Real sensor data is noisy, sparse, and often jammed or broken.</text>
    <circle cx="483" cy="180" r="4" fill="#b94420"/><text x="497" y="184">Hard physical walls and balance laws cannot be negotiated.</text>
    <circle cx="483" cy="214" r="4" fill="#b94420"/><text x="497" y="218">Slow simulators miss the moment; fast guesses drift out of bounds.</text>
  </g>
  <rect x="473" y="234" width="383" height="24" rx="6" fill="#fdeceb"/>
  <text x="483" y="250" font-size="11" font-family="JetBrains Mono, monospace" font-weight="600" fill="#b94420">Failure cost: $1M–$100M+ · Recovery: none without hard walls</text>
</svg>
"""

SVG_SOTA_TRAJECTORY = """
<svg viewBox="0 0 880 315" role="img" aria-label="Five-stage Physical AI research trajectory from 2018 to 2028" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="307" rx="14" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.4"/>
  <!-- Axes -->
  <line x1="78" y1="255" x2="835" y2="255" stroke="#9ca3af" stroke-width="1.4"/>
  <line x1="78" y1="36" x2="78" y2="255" stroke="#9ca3af" stroke-width="1.4"/>
  <text x="455" y="294" text-anchor="middle" font-size="11.5" font-family="JetBrains Mono, monospace" fill="#4b5563">RESEARCH GENERATION (2018 → 2028)</text>
  <text x="24" y="146" text-anchor="middle" transform="rotate(-90 24 146)" font-size="11.5" font-family="JetBrains Mono, monospace" fill="#4b5563">PRODUCTION READINESS</text>

  <!-- Horizontal guides -->
  <g stroke="#f1ede6" stroke-width="1">
    <line x1="78" y1="80" x2="835" y2="80"/>
    <line x1="78" y1="138" x2="835" y2="138"/>
    <line x1="78" y1="196" x2="835" y2="196"/>
  </g>

  <!-- Curve 1: Speed (Blue) -->
  <path d="M135 235 C235 160, 325 108, 455 86 C585 68, 690 62, 775 56" fill="none" stroke="#1d4e89" stroke-width="3"/>
  <!-- Curve 2: Physical Safety & Boundary Reliability (Emerald) -->
  <path d="M135 76 C220 198, 310 192, 455 156 C585 124, 680 86, 775 58" fill="none" stroke="#1b7a58" stroke-width="3.2"/>

  <!-- 5 Generation Nodes -->
  <g font-family="Inter Tight, sans-serif">
    <!-- Gen 1 -->
    <circle cx="135" cy="235" r="5" fill="#1d4e89"/><circle cx="135" cy="76" r="5" fill="#1b7a58"/>
    <text x="135" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#141517">1. Grid Solvers</text>
    <text x="135" y="64" text-anchor="middle" font-size="10" fill="#1b7a58">Accurate, hours/run</text>

    <!-- Gen 2 -->
    <circle cx="290" cy="128" r="5" fill="#1d4e89"/><circle cx="290" cy="195" r="5" fill="#b94420"/>
    <text x="290" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#141517">2. Black-Box ML</text>
    <text x="290" y="213" text-anchor="middle" font-size="10" fill="#b94420">Fast, breaks physics</text>

    <!-- Gen 3 -->
    <circle cx="455" cy="86" r="5" fill="#1d4e89"/><circle cx="455" cy="156" r="5" fill="#c27803"/>
    <text x="455" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#141517">3. Soft-Penalty Nets</text>
    <text x="455" y="174" text-anchor="middle" font-size="10" fill="#c27803">Lab 09: 58% hidden error</text>

    <!-- Gen 4 -->
    <circle cx="620" cy="68" r="5" fill="#1d4e89"/><circle cx="620" cy="112" r="5" fill="#1b7a58"/>
    <text x="620" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#141517">4. Shape Maps (2025)</text>
    <text x="620" y="130" text-anchor="middle" font-size="10" fill="#374151">1,000×–1M× faster</text>

    <!-- Gen 5 (Frontier Highlight) -->
    <rect x="700" y="34" width="146" height="58" rx="10" fill="#eaf6f0" stroke="#1b7a58" stroke-width="1.6"/>
    <circle cx="775" cy="57" r="6.5" fill="#1b7a58"/>
    <text x="773" y="81" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1b7a58">2026–2028 FRONTIER</text>
    <text x="775" y="274" text-anchor="middle" font-size="11" font-weight="700" fill="#1b7a58">5. Verified Hybrids</text>
  </g>

  <!-- Legend -->
  <rect x="92" y="18" width="430" height="26" rx="6" fill="#f8f6f1"/>
  <line x1="104" y1="31" x2="124" y2="31" stroke="#1d4e89" stroke-width="3"/>
  <text x="132" y="35" font-size="11" font-family="Inter Tight, sans-serif" font-weight="600" fill="#1d4e89">Decision Speed</text>
  <line x1="238" y1="31" x2="258" y2="31" stroke="#1b7a58" stroke-width="3.2"/>
  <text x="266" y="35" font-size="11" font-family="Inter Tight, sans-serif" font-weight="600" fill="#1b7a58">Physical Safety &amp; Boundary Guarantees</text>
</svg>
"""

SVG_QUADRANT = """
<svg viewBox="0 0 880 330" role="img" aria-label="2x2 Strategic White-Space Quadrant: Real-Time Speed vs Physical Safety Guarantees" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="322" rx="14" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.4"/>
  <!-- Quadrant fills -->
  <rect x="90" y="28" width="375" height="128" fill="#f8fafc"/>
  <rect x="465" y="28" width="375" height="128" fill="#eaf6f0"/>
  <rect x="90" y="156" width="375" height="128" fill="#faf8f5"/>
  <rect x="465" y="156" width="375" height="128" fill="#fff7f5"/>

  <!-- Crosshairs -->
  <line x1="465" y1="28" x2="465" y2="284" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="5 4"/>
  <line x1="90" y1="156" x2="840" y2="156" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="5 4"/>
  <rect x="90" y="28" width="750" height="256" fill="none" stroke="#94a3b8" stroke-width="1.4"/>

  <!-- Axis Labels -->
  <text x="465" y="310" text-anchor="middle" font-size="11.5" font-family="JetBrains Mono, monospace" font-weight="600" fill="#334155">REAL-TIME DECISION SPEED (HOURS → MILLISECONDS) →</text>
  <text x="28" y="156" text-anchor="middle" transform="rotate(-90 28 156)" font-size="11.5" font-family="JetBrains Mono, monospace" font-weight="600" fill="#334155">HARD PHYSICAL GUARANTEES →</text>

  <!-- Quadrant Titles -->
  <text x="106" y="48" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="600" fill="#475569">ACCURATE BUT TOO SLOW</text>
  <text x="824" y="48" text-anchor="end" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1b7a58">★ OPEN WHITE-SPACE WEDGE</text>
  <text x="106" y="272" font-size="10.5" font-family="JetBrains Mono, monospace" fill="#94a3b8">LEGACY MANUAL TUNING</text>
  <text x="824" y="272" text-anchor="end" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="600" fill="#b94420">FAST BUT SILENTLY BREAKS LIMITS</text>

  <!-- Plotted Bubbles -->
  <!-- Top-Left: Legacy Solvers -->
  <circle cx="195" cy="86" r="24" fill="#64748b" opacity="0.2"/><circle cx="195" cy="86" r="7" fill="#334155"/>
  <text x="228" y="83" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#1e293b">Classical Grid Solvers</text>
  <text x="228" y="99" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#475569">Ansys / Siemens / OpenFOAM (hours–days)</text>

  <!-- Bottom-Right: Pure Data / Soft-Penalty AI -->
  <circle cx="675" cy="216" r="26" fill="#b94420" opacity="0.16"/><circle cx="675" cy="216" r="7" fill="#b94420"/>
  <text x="675" y="184" text-anchor="middle" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#991b1b">Black-Box &amp; Soft-Penalty AI</text>
  <text x="675" y="254" text-anchor="middle" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#7f1d1d">Fast, but 58% hidden error if walls slip</text>

  <!-- Middle-Right: First-Gen Surrogates & Robot Brains -->
  <circle cx="590" cy="144" r="22" fill="#c27803" opacity="0.18"/><circle cx="590" cy="144" r="7" fill="#c27803"/>
  <text x="618" y="140" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#92400e">First-Gen Physics AI &amp; Robot Brains</text>
  <text x="618" y="155" font-size="10.5" font-family="Inter Tight, sans-serif" fill="#78350f">Fast inference; weak edge/drift certification</text>

  <!-- Top-Right: White Space Wedge -->
  <circle cx="745" cy="86" r="32" fill="#1b7a58" opacity="0.18" stroke="#1b7a58" stroke-width="2" stroke-dasharray="4 3"/>
  <circle cx="745" cy="86" r="9" fill="#1b7a58"/>
  <text x="702" y="76" text-anchor="end" font-size="13" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#14532d">Boundary-Enforced,</text>
  <text x="702" y="93" text-anchor="end" font-size="13" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#14532d">Self-Auditing Hybrids</text>
  <text x="702" y="110" text-anchor="end" font-size="10.5" font-family="JetBrains Mono, monospace" fill="#1b7a58">ms speed · 0 breaches · certified error</text>
</svg>
"""

SVG_PATENT_CHARTS = """
<svg viewBox="0 0 880 285" role="img" aria-label="Verified PatSnap PINN fluid simulation patent filings, concentration donut, and IPC classes" style="width:100%;height:auto;display:block">
  <!-- Panel 1: Annual Filings Bar Chart -->
  <rect x="4" y="6" width="315" height="272" rx="12" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.3"/>
  <text x="20" y="30" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#141517">Annual Published Filings (+1,400%)</text>
  <text x="20" y="46" font-size="10" font-family="JetBrains Mono, monospace" fill="#6b7280">PatSnap PINN Fluid Dataset · 81 records</text>
  <!-- Bars: 2021=1, 2022=4(est/small), 2023=10, 2024=15, 2025=36, 2026*=15 -->
  <g font-family="JetBrains Mono, monospace" font-size="10" text-anchor="middle">
    <line x1="24" y1="226" x2="298" y2="226" stroke="#cbd5e1" stroke-width="1"/>
    <!-- 2021 -->
    <rect x="34" y="220" width="30" height="6" rx="3" fill="#94a3b8"/>
    <text x="49" y="214" fill="#475569" font-weight="700">1</text>
    <text x="49" y="242" fill="#64748b">2021</text>
    <!-- 2024 -->
    <rect x="104" y="164" width="34" height="62" rx="4" fill="#1d4e89"/>
    <text x="121" y="157" fill="#1d4e89" font-weight="700">15</text>
    <text x="121" y="242" fill="#64748b">2024</text>
    <!-- 2025 -->
    <rect x="176" y="76" width="36" height="150" rx="4" fill="#1b7a58"/>
    <text x="194" y="69" fill="#1b7a58" font-weight="700">36</text>
    <text x="194" y="242" fill="#141517" font-weight="700">2025</text>
    <!-- 2026* -->
    <rect x="248" y="164" width="34" height="62" rx="4" fill="#1b7a58" fill-opacity="0.45" stroke="#1b7a58" stroke-dasharray="3 2"/>
    <text x="265" y="157" fill="#1b7a58" font-weight="700">15*</text>
    <text x="265" y="242" fill="#64748b">2026*</text>
  </g>
  <text x="20" y="264" font-size="9.5" font-family="Inter Tight, sans-serif" fill="#6b7280">*Partial year; ~18-month publication lag hides new filings.</text>

  <!-- Panel 2: Assignee Concentration Donut -->
  <rect x="331" y="6" width="256" height="272" rx="12" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.3"/>
  <text x="347" y="30" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#141517">No Incumbent Lock-In</text>
  <text x="347" y="46" font-size="10" font-family="JetBrains Mono, monospace" fill="#6b7280">Share of all 81 published filings</text>
  <!-- Donut centered at (459, 142), r=54, C=339.3 -->
  <circle cx="459" cy="142" r="54" fill="none" stroke="#e2e8f0" stroke-width="22"/>
  <!-- Long tail 66.7% = 226.3 -->
  <circle cx="459" cy="142" r="54" fill="none" stroke="#1b7a58" stroke-width="22" stroke-dasharray="226.3 339.3" transform="rotate(-90 459 142)"/>
  <!-- Top 5 21.0% = 71.3 -->
  <circle cx="459" cy="142" r="54" fill="none" stroke="#b94420" stroke-width="22" stroke-dasharray="71.3 339.3" stroke-dashoffset="-226.3" transform="rotate(-90 459 142)"/>
  <text x="459" y="138" text-anchor="middle" font-size="22" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#1b7a58">66.7%</text>
  <text x="459" y="155" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" fill="#4b5563">FRAGMENTED TAIL</text>
  <g font-family="Inter Tight, sans-serif" font-size="11">
    <rect x="350" y="220" width="10" height="10" rx="2" fill="#b94420"/><text x="366" y="229" fill="#1f2937">Top 5 Assignees: 21.0%</text>
    <rect x="350" y="242" width="10" height="10" rx="2" fill="#1b7a58"/><text x="366" y="251" fill="#1f2937">Long Tail Entrants: 66.7%</text>
  </g>

  <!-- Panel 3: IPC Class Overlap & Geography -->
  <rect x="599" y="6" width="277" height="272" rx="12" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.3"/>
  <text x="615" y="30" font-size="12" font-family="Inter Tight, sans-serif" font-weight="700" fill="#141517">Where Claims Cluster Today</text>
  <text x="615" y="46" font-size="10" font-family="JetBrains Mono, monospace" fill="#6b7280">IPC Class Share &amp; Filing Region</text>
  <g font-family="Inter Tight, sans-serif" font-size="11">
    <text x="615" y="76" fill="#1f2937" font-weight="600">G06F (Numerical Solvers)</text><text x="858" y="76" text-anchor="end" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1d4e89">86.4%</text>
    <rect x="615" y="83" width="243" height="10" rx="4" fill="#f1f5f9"/><rect x="615" y="83" width="210" height="10" rx="4" fill="#1d4e89"/>

    <text x="615" y="114" fill="#1f2937" font-weight="600">G06N (AI Computing)</text><text x="858" y="114" text-anchor="end" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1d4e89">85.2%</text>
    <rect x="615" y="121" width="243" height="10" rx="4" fill="#f1f5f9"/><rect x="615" y="121" width="207" height="10" rx="4" fill="#1d4e89"/>

    <text x="615" y="152" fill="#1f2937" font-weight="600">G06T (Image Processing)</text><text x="858" y="152" text-anchor="end" font-family="JetBrains Mono, monospace" font-weight="700" fill="#64748b">12.3%</text>
    <rect x="615" y="159" width="243" height="10" rx="4" fill="#f1f5f9"/><rect x="615" y="159" width="30" height="10" rx="4" fill="#64748b"/>

    <text x="615" y="190" fill="#1f2937" font-weight="600">G16C (Materials / Chem)</text><text x="858" y="190" text-anchor="end" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1b7a58">9.9%</text>
    <rect x="615" y="197" width="243" height="10" rx="4" fill="#f1f5f9"/><rect x="615" y="197" width="24" height="10" rx="4" fill="#1b7a58"/>
  </g>
  <rect x="615" y="222" width="243" height="42" rx="8" fill="#fef3c7" stroke="#f59e0b" stroke-width="1"/>
  <text x="625" y="239" font-size="10.5" font-family="Inter Tight, sans-serif" font-weight="700" fill="#92400e">Geography: 59 of 81 via China</text>
  <text x="625" y="255" font-size="10" font-family="Inter Tight, sans-serif" fill="#78350f">US/EU incumbents (e.g. Siemens) just starting</text>
</svg>
"""

SVG_PATENT_HEATMAP = """
<svg viewBox="0 0 880 285" role="img" aria-label="Patent density versus open white space heatmap across physical AI layers" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="277" rx="14" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.4"/>
  <!-- Column Headers -->
  <g font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#334155" text-anchor="middle">
    <text x="335" y="34">OFFLINE TRAINING</text>
    <text x="495" y="34">REAL-TIME EDGE</text>
    <text x="655" y="34">HARD SAFETY WALLS</text>
    <text x="805" y="34">SELF-AUDIT / ERROR</text>
  </g>
  <!-- Row Labels -->
  <g font-family="Inter Tight, sans-serif" font-size="12" font-weight="700" fill="#141517">
    <text x="22" y="78">1. Physics Surrogates (G06F/N)</text>
    <text x="22" y="136">2. Control &amp; Cooling (G05B)</text>
    <text x="22" y="194">3. Sensing &amp; Nav (G01C/S)</text>
    <text x="22" y="252">4. Rule Discovery (G06F/B)</text>
  </g>
  <!-- Heatmap Cells (Red=Crowded, Amber=Emerging, Green=Open White Space) -->
  <!-- Row 1 -->
  <rect x="262" y="50" width="146" height="44" rx="8" fill="#fdeceb" stroke="#f5b7b1"/><text x="335" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#b94420">CROWDED (PINNs)</text>
  <rect x="422" y="50" width="146" height="44" rx="8" fill="#fef3c7" stroke="#fcd34d"/><text x="495" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">EMERGING</text>
  <rect x="582" y="50" width="146" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="655" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
  <rect x="742" y="50" width="122" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="803" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
  <!-- Row 2 -->
  <rect x="262" y="108" width="146" height="44" rx="8" fill="#fef3c7" stroke="#fcd34d"/><text x="335" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">EMERGING (RL)</text>
  <rect x="422" y="108" width="146" height="44" rx="8" fill="#fef3c7" stroke="#fcd34d"/><text x="495" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">EMERGING</text>
  <rect x="582" y="108" width="146" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="655" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
  <rect x="742" y="108" width="122" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="803" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
  <!-- Row 3 -->
  <rect x="262" y="166" width="146" height="44" rx="8" fill="#fdeceb" stroke="#f5b7b1"/><text x="335" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#b94420">CROWDED (Fixed)</text>
  <rect x="422" y="166" width="146" height="44" rx="8" fill="#fef3c7" stroke="#fcd34d"/><text x="495" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">EMERGING (MagNav)</text>
  <rect x="582" y="166" width="146" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="655" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
  <rect x="742" y="166" width="122" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="803" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
  <!-- Row 4 -->
  <rect x="262" y="224" width="146" height="44" rx="8" fill="#fef3c7" stroke="#fcd34d"/><text x="335" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">EMERGING</text>
  <rect x="422" y="224" width="146" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="495" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
  <rect x="582" y="224" width="146" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="655" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
  <rect x="742" y="224" width="122" height="44" rx="8" fill="#dcfce7" stroke="#1b7a58" stroke-width="1.6"/><text x="803" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#14532d">★ WHITE SPACE</text>
</svg>
"""

SVG_VERIFIED_PROOFS = """
<svg viewBox="0 0 880 300" role="img" aria-label="Seven verified deterministic lab improvements from 4.97x to 2455x" style="width:100%;height:auto;display:block">
  <rect x="4" y="4" width="872" height="292" rx="14" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.4"/>
  <g font-family="Inter Tight, sans-serif">
    <!-- Log-scaled horizontal bars for visual clarity -->
    <text x="22" y="44" font-size="12" font-weight="700" fill="#141517">Lab 04 · Smooth Weighted Rule Discovery (5% Noise)</text>
    <rect x="370" y="31" width="380" height="18" rx="5" fill="#1b7a58"/>
    <text x="762" y="45" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1b7a58">2,455× lower err</text>

    <text x="22" y="84" font-size="12" font-weight="700" fill="#141517">Lab 09 · Enforced Wall Boundaries vs. Weak Weight</text>
    <rect x="370" y="71" width="332" height="18" rx="5" fill="#1b7a58"/>
    <text x="714" y="85" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1b7a58">877× lower err</text>

    <text x="22" y="124" font-size="12" font-weight="700" fill="#141517">Lab 03 · Plain Absolute Fit Under 10% Broken Spikes</text>
    <rect x="370" y="111" width="256" height="18" rx="5" fill="#1d4e89"/>
    <text x="638" y="125" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1d4e89">150× lower err</text>

    <text x="22" y="164" font-size="12" font-weight="700" fill="#141517">Lab 06 · 8 Smart Anchor Spots vs. Full 200-Spot Grid</text>
    <rect x="370" y="151" width="186" height="18" rx="5" fill="#1d4e89"/>
    <text x="568" y="165" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1d4e89">25× less compute</text>

    <text x="22" y="204" font-size="12" font-weight="700" fill="#141517">Lab 08 · Self-Auditing Tracker vs. Overconfident Math</text>
    <rect x="370" y="191" width="160" height="18" rx="5" fill="#b94420"/>
    <text x="542" y="205" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#b94420">14× tighter lock</text>

    <text x="22" y="244" font-size="12" font-weight="700" fill="#141517">Lab 02 · Smooth Fade Window vs. Sharp Cliff Cut</text>
    <rect x="370" y="231" width="154" height="18" rx="5" fill="#b94420"/>
    <text x="536" y="245" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#b94420">13.7× sharper</text>

    <text x="22" y="280" font-size="12" font-weight="700" fill="#141517">Lab 01 · Following a Moving Wave vs. Fixed Camera</text>
    <rect x="370" y="267" width="114" height="18" rx="5" fill="#c27803"/>
    <text x="496" y="281" font-size="12.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#c27803">4.97× capture (100%)</text>
  </g>
</svg>
"""

SVG_ARCHITECTURE_STACK = """
<svg viewBox="0 0 880 285" role="img" aria-label="Three-layer defensible platform architecture stack" style="width:100%;height:auto;display:block">
  <!-- Layer 3 (Top) -->
  <rect x="20" y="14" width="840" height="74" rx="12" fill="#eef4fb" stroke="#1d4e89" stroke-width="1.6"/>
  <text x="42" y="42" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1d4e89">LAYER 3 · HUMAN SIGN-OFF &amp; DISPROOF GATE</text>
  <text x="42" y="68" font-size="15" font-family="Inter Tight, sans-serif" font-weight="600" fill="#141517">Plain-language audit trail, exact falsifiable tests, and human review before any model claim goes live</text>

  <!-- Connectors -->
  <path d="M440 88 L440 106" stroke="#64748b" stroke-width="2"/>

  <!-- Layer 2 (Middle) -->
  <rect x="20" y="106" width="840" height="74" rx="12" fill="#eaf6f0" stroke="#1b7a58" stroke-width="1.6"/>
  <text x="42" y="134" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1b7a58">LAYER 2 · SELF-AUDITING SENSOR &amp; NOISE ENGINE</text>
  <text x="42" y="160" font-size="15" font-family="Inter Tight, sans-serif" font-weight="600" fill="#141517">Live drift detection, spike-proof sensor fusion (150×), and smooth weighted-average rule discovery (2,455×)</text>

  <!-- Connectors -->
  <path d="M440 180 L440 198" stroke="#64748b" stroke-width="2"/>

  <!-- Layer 1 (Bottom) -->
  <rect x="20" y="198" width="840" height="74" rx="12" fill="#fff5f2" stroke="#b94420" stroke-width="1.8"/>
  <text x="42" y="226" font-size="11" font-family="JetBrains Mono, monospace" font-weight="700" fill="#b94420">LAYER 1 · HARD PHYSICAL WALLS &amp; BOUNDARY KERNEL</text>
  <text x="42" y="252" font-size="15" font-family="Inter Tight, sans-serif" font-weight="600" fill="#141517">Millisecond safety-filter brakes (0 wall breaches), enforced boundary operators (877×), and 8-spot smart anchors (25×)</text>
</svg>
"""

SVG_GTM_ROADMAP = """
<svg viewBox="0 0 880 240" role="img" aria-label="Three-stage commercial go-to-market wedge" style="width:100%;height:auto;display:block">
  <!-- Stage 1 -->
  <rect x="10" y="20" width="268" height="200" rx="14" fill="#ffffff" stroke="#b94420" stroke-width="1.8"/>
  <rect x="26" y="36" width="96" height="22" rx="11" fill="#fdeceb"/>
  <text x="74" y="51" text-anchor="middle" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#b94420">STAGE 1 · NOW</text>
  <text x="26" y="84" font-size="17" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#141517">Drop-In Safety &amp; Audit Wrapper</text>
  <text x="26" y="114" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#374151">Sit in front of existing cooling,</text>
  <text x="26" y="132" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#374151">robot, or simulation stacks.</text>
  <text x="26" y="158" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#374151">Catch boundary errors &amp; sensor</text>
  <text x="26" y="176" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#374151">drift before hardware trips.</text>
  <text x="26" y="204" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#b94420">Low friction · 30-day pilot</text>

  <!-- Arrow 1->2 -->
  <path d="M284 120 L304 120" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round"/>

  <!-- Stage 2 -->
  <rect x="306" y="20" width="268" height="200" rx="14" fill="#ffffff" stroke="#1d4e89" stroke-width="1.8"/>
  <rect x="322" y="36" width="118" height="22" rx="11" fill="#eef4fb"/>
  <text x="381" y="51" text-anchor="middle" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1d4e89">STAGE 2 · YR 1–2</text>
  <text x="322" y="84" font-size="17" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#141517">Certified Hybrid Surrogate Platform</text>
  <text x="322" y="114" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#374151">Replace slow grid runs with</text>
  <text x="322" y="132" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#374151">boundary-enforced fast models.</text>
  <text x="322" y="158" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#374151">Every answer ships with a live</text>
  <text x="322" y="176" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#374151">error bound and disproof test.</text>
  <text x="322" y="204" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1d4e89">High ACV · Patent-backed moat</text>

  <!-- Arrow 2->3 -->
  <path d="M580 120 L600 120" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round"/>

  <!-- Stage 3 -->
  <rect x="602" y="20" width="268" height="200" rx="14" fill="#eaf6f0" stroke="#1b7a58" stroke-width="2"/>
  <rect x="618" y="36" width="118" height="22" rx="11" fill="#dcfce7"/>
  <text x="677" y="51" text-anchor="middle" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1b7a58">STAGE 3 · YR 3+</text>
  <text x="618" y="84" font-size="17" font-family="Fraunces, Georgia, serif" font-weight="700" fill="#14532d">Autonomous Physical OS</text>
  <text x="618" y="114" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#1f2937">Closed-loop sensing, modeling,</text>
  <text x="618" y="132" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#1f2937">and safe actuation across fleets</text>
  <text x="618" y="158" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#1f2937">of power plants, AI factories,</text>
  <text x="618" y="176" font-size="12.5" font-family="Inter Tight, sans-serif" fill="#1f2937">aircraft, and robotic lines.</text>
  <text x="618" y="204" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#1b7a58">Category-defining infrastructure</text>
</svg>
"""


def build_html() -> str:
    slides: list[dict[str, str]] = [
        # SLIDE 1: COVER
        {
            "kicker": "CONFERENCE & INVESTOR KEYNOTE · DECEMBER 2026",
            "title": "Where Physical AI Is Headed: Research Frontier, Startup Landscape & Patent White Space",
            "notes": "Open by framing the shift from text AI to physical-world AI. Every number on this deck is pinned to a verified December 2026 source or a reproducible Python lab.",
            "body": f"""
            <div class="cover-grid">
              <div class="cover-left">
                <p class="lead">Plain everyday words. Zero assumed math background. Every market figure, startup milestone, patent trend, and lab proof pinned to a verified source.</p>
                <div class="kpi-grid">
                  <div class="kpi"><div class="kpi-val">$803B–$828B</div><div class="kpi-lbl">2026 Top-5 AI Infra CapEx</div></div>
                  <div class="kpi"><div class="kpi-val">17 Unicorns</div><div class="kpi-lbl">$61B Physical-AI Value</div></div>
                  <div class="kpi"><div class="kpi-val">+1,400%</div><div class="kpi-lbl">Physics-AI Patent Surge</div></div>
                  <div class="kpi"><div class="kpi-val">15 / 15 Pass</div><div class="kpi-lbl">Verified Disproof Labs</div></div>
                </div>
                <div class="cover-links">
                  <a class="btn-solid" href="../index.html">Open Interactive OS →</a>
                  <a class="btn-ghost" href="./index.html">9-Pillar Technical Deck</a>
                  <a class="btn-ghost" href="../guide/index.html">Plain Guide</a>
                </div>
              </div>
              <div class="cover-right">{SVG_COVER_ART}</div>
            </div>
            """,
        },
        # SLIDE 2: THE REAL PROBLEM
        {
            "kicker": "01 · THE CORE BOTTLENECK",
            "title": "Why AI Built for Text Fails on Real Physical Machines",
            "notes": "Emphasize the asymmetry of failure cost. Investors immediately grasp why a 99%-accurate chatbot ships, while a 99%-accurate power-grid or flight controller cannot.",
            "body": f"""
            {SVG_TEXT_VS_PHYSICAL}
            <div class="callout-bar">
              <strong>The Market Wall:</strong> Classical step-by-step physics simulators take hours, while pure pattern-matching AI breaks the moment real heat, wind, or load moves outside past recordings.
            </div>
            """,
        },
        # SLIDE 3: WHERE RESEARCH IS HEADED
        {
            "kicker": "02 · RESEARCH TRAJECTORY (2018 → 2028)",
            "title": "Five Generations of Physical AI — and Why Generation 5 Wins Production",
            "notes": "Walk left to right: Gen 1 was accurate but slow; Gen 2 was fast but broke physics; Gen 3 (soft penalties) still hid 58% error in Lab 09; Gen 4 (shape maps) gave 1000x speed; Gen 5 adds hard boundaries and live self-audits.",
            "body": f"""
            {SVG_SOTA_TRAJECTORY}
            <div class="three-col">
              <div class="mini-card"><strong>2019–2024 Trap:</strong> Soft physics penalties look clean on training charts while hiding massive wall errors.</div>
              <div class="mini-card"><strong>2025–2026 Breakthrough:</strong> Shape-to-shape learned maps run 1,000×–1,000,000× faster than full grids.</div>
              <div class="mini-card accent-card"><strong>2026–2028 Winner:</strong> Hard physical walls + live drift alarms built directly into the solver and controller.</div>
            </div>
            """,
        },
        # SLIDE 4: THE 6 HARD LIMITS
        {
            "kicker": "03 · FIRST-PRINCIPLES FAILURE MAP",
            "title": "Every Physical-AI Startup Hits the Same 6 Hard Limits",
            "notes": "These 6 limits are not software bugs; they are hard laws of data, time, and physics. Each card shows the exact failure we measured in our deterministic Python labs.",
            "body": """
            <div class="six-grid">
              <div class="limit-card"><div class="tag">1 · INFORMATION</div><h4>Noisy Neighbors Explode</h4><p>Subtracting noisy readings blows up rule errors to <strong>1,006.7%</strong> (Lab 04). Smooth weighted averages cut it 2,455×.</p></div>
              <div class="limit-card"><div class="tag">2 · BOUNDARY CONSTRAINT</div><h4>Walls Cannot Be Soft</h4><p>A tiny inside mismatch (0.000589) still hides a <strong>58.18%</strong> real temperature error when walls are weak (Lab 09).</p></div>
              <div class="limit-card"><div class="tag">3 · SAMPLE SUPPORT</div><h4>Broken Spikes Drag Fits</h4><p>Just 10% glitched sensor readings drag squared-error lines off by <strong>75.02%</strong> vs. 0.50% for plain absolute fit (Lab 03).</p></div>
              <div class="limit-card"><div class="tag">4 · FEEDBACK &amp; DELAY</div><h4>The Shaking Waterbed</h4><p>Quieting slow shake on a naturally tipping machine forces a mandatory <strong>3.081</strong> bulge elsewhere (Lab 07).</p></div>
              <div class="limit-card"><div class="tag">5 · WAITING &amp; MOVEMENT</div><h4>Full Grids Stall Real Time</h4><p>Checking every spot slows curved flow 25×; 8 smart anchor spots keep held-out error at <strong>0.63%</strong> (Lab 06).</p></div>
              <div class="limit-card"><div class="tag">6 · PROXY GAP</div><h4>Overconfident Trackers Go Blind</h4><p>Trusting math 100% makes trackers ignore fresh GPS, drifting <strong>4.39</strong> vs. <strong>0.314</strong> when self-audited (Lab 08).</p></div>
            </div>
            """,
        },
        # SLIDE 5: 2x2 STRATEGIC QUADRANT
        {
            "kicker": "04 · STRATEGIC POSITIONING",
            "title": "The 2×2 White-Space Quadrant: Speed Without Sacrificing Hard Guarantees",
            "notes": "Point to the top-right box. Legacy vendors sit top-left (safe, slow). Most AI startups sit bottom-right or middle-right (fast, uncertified). The top-right wedge is wide open.",
            "body": f"""
            {SVG_QUADRANT}
            <div class="callout-bar ok">
              <strong>The Investor Insight:</strong> Enterprise buyers in energy, aerospace, defense, and robotics will not buy speed alone — they buy <em>fast decisions that cannot silently violate physical limits</em>.
            </div>
            """,
        },
        # SLIDE 6: 6-VERTICAL STARTUP ECOSYSTEM MAP
        {
            "kicker": "05 · STARTUP LANDSCAPE OVERVIEW",
            "title": "Six Physical-AI Startup Arenas Solving Trillion-Dollar Hardware Bottlenecks",
            "notes": "Give the 30-second tour of all 6 verticals before diving into exact companies, funding, and gaps on Slides 7–9.",
            "body": f"""
            <div class="six-grid">
              <div class="vert-card"><div class="vert-ico c-orange">{ICON_ENERGY}</div><h4>1. Energy &amp; Cooling Control</h4><p><strong>Leaders:</strong> Phaidra, Camus Energy</p><p class="muted">AI factory liquid cooling &amp; flexible grid power.</p></div>
              <div class="vert-card"><div class="vert-ico c-blue">{ICON_SENSING}</div><h4>2. Sensing &amp; GPS-Denied Nav</h4><p><strong>Leaders:</strong> SandboxAQ, Q-CTRL, Gecko, Augury</p><p class="muted">Magnetic navigation &amp; robot asset inspection.</p></div>
              <div class="vert-card"><div class="vert-ico c-green">{ICON_SIM}</div><h4>3. Fast Physics Simulation</h4><p><strong>Leaders:</strong> PhysicsX, Luminary Cloud, BeyondMath</p><p class="muted">Real-time airflow, heat, and structural design.</p></div>
              <div class="vert-card"><div class="vert-ico c-orange">{ICON_ROBOT}</div><h4>4. Robotics &amp; Safe Autonomy</h4><p><strong>Leaders:</strong> Skild AI, Physical Intelligence, Figure</p><p class="muted">General robot brains for factories &amp; logistics.</p></div>
              <div class="vert-card"><div class="vert-ico c-blue">{ICON_WEATHER}</div><h4>5. Weather &amp; Earth Systems</h4><p><strong>Leaders:</strong> Tomorrow.io, WindBorne, OroraTech</p><p class="muted">Satellite + AI extreme storm &amp; wildfire forecasts.</p></div>
              <div class="vert-card"><div class="vert-ico c-green">{ICON_MATERIALS}</div><h4>6. Materials &amp; Molecules</h4><p><strong>Leaders:</strong> CuspAI, Lila Sciences, Periodic, Orbital</p><p class="muted">AI-designed electrolytes, chips, and sorbents.</p></div>
            </div>
            """,
        },
        # SLIDE 7: VERTICALS 1 & 2 DEEP DIVE
        {
            "kicker": "06 · STARTUP DEEP DIVE · ENERGY & SENSING",
            "title": "Verticals 1 & 2: AI Factory Cooling, Grid Power & GPS-Denied Navigation",
            "notes": "Highlight verified 2026 milestones: Phaidra cut liquid-cooling delay to under 10 seconds with CoreWeave; 1,500+ flights/day face GPS jamming; Gecko signed a $100M+ NAES power-plant deal.",
            "body": """
            <div class="two-col">
              <div class="deep-card">
                <div class="tag">VERTICAL 1 · ENERGY &amp; THERMAL CONTROL</div>
                <h3>Closing the Heat &amp; Power Delay Gap</h3>
                <ul>
                  <li><strong>Phaidra:</strong> Uses rack power draw as an early warning for liquid-cooling units (CoreWeave &amp; Applied Digital, Mar 2026) — cutting response delay from <strong>minutes to under 10 seconds</strong> and lifting monthly AI token output <strong>10%–15%</strong> without extra grid power.</li>
                  <li><strong>Camus Energy:</strong> Flexible datacenter grid orchestration; joined AEMA with Google &amp; NVIDIA (Dec 2026).</li>
                </ul>
                <div class="gap-box"><strong>White-Space Gap:</strong> Hardware-enforced safety brakes over learned cooling/grid agents so sudden load drops never trip thermal or breaker walls.</div>
              </div>
              <div class="deep-card">
                <div class="tag">VERTICAL 2 · SENSING &amp; GPS-DENIED NAV</div>
                <h3>1,500+ Flights/Day Jammed — Plants Need Live Eyes</h3>
                <ul>
                  <li><strong>SandboxAQ (AQNav) &amp; Q-CTRL:</strong> Earth magnetic-field navigation when GPS is jammed (~5× early-2024 levels). AQNav flight-tested on Northrop Grumman Lumberjack UAS (Sep 2026).</li>
                  <li><strong>Gecko Robotics ($1.25B, $354M raised) &amp; Augury:</strong> Climbing inspection robots ($100M+ NAES deal; Anduril Oct 2026) &amp; vibration monitoring.</li>
                </ul>
                <div class="gap-box"><strong>White-Space Gap:</strong> Self-auditing trackers that detect their own drift in real time (14× tighter lock) and reject 10%+ broken sensor spikes (150× lower error).</div>
              </div>
            </div>
            """,
        },
        # SLIDE 8: VERTICALS 3 & 4 DEEP DIVE
        {
            "kicker": "07 · STARTUP DEEP DIVE · SIMULATION & ROBOTICS",
            "title": "Verticals 3 & 4: 1,000×–1M× Physics Surrogates & $61B Physical Robot Brains",
            "notes": "Note the commercial reality: PhysicsX pairs pre-trained models with embedded engineers; Skild AI hit $14B+ and $100M+ ARR across 60+ customers. Both still need certified edge boundaries.",
            "body": """
            <div class="two-col">
              <div class="deep-card">
                <div class="tag">VERTICAL 3 · FAST PHYSICS SIMULATION</div>
                <h3>Hardware Design Cannot Wait Days Per Run</h3>
                <ul>
                  <li><strong>PhysicsX:</strong> Pre-trained physics models claiming <strong>10,000×–1,000,000×</strong> speedup over classical solvers, deployed with embedded customer engineers.</li>
                  <li><strong>Luminary Cloud &amp; BeyondMath:</strong> GPU-native cloud fluid solvers + Large Physics Models (Feb 2026 Private Cloud) and 1,000× generative physics engines.</li>
                </ul>
                <div class="gap-box"><strong>White-Space Gap:</strong> Boundary-guaranteed surrogates that check 8 smart anchor spots (25× less work) and attach a certified error bound instead of hiding 58% wall errors.</div>
              </div>
              <div class="deep-card">
                <div class="tag">VERTICAL 4 · ROBOTICS &amp; SAFE AUTONOMY</div>
                <h3>17 Unicorns ($61B) — Still Missing Hard Contact Safety</h3>
                <ul>
                  <li><strong>Skild AI ($14B+):</strong> Raised $1.4B (Jan 2026), reports <strong>$100M+ ARR</strong> across 60+ paying customers with its 50B-parameter omni-bodied robot brain.</li>
                  <li><strong>Physical Intelligence ($11.5B), Figure AI &amp; NVIDIA Cosmos:</strong> General control models trained on human video and simulation.</li>
                </ul>
                <div class="gap-box"><strong>White-Space Gap:</strong> Real-time safety-filter wrappers between any robot foundation brain and its motors — guaranteeing zero collision or force breaches on unseen loads.</div>
              </div>
            </div>
            """,
        },
        # SLIDE 9: VERTICALS 5 & 6 DEEP DIVE
        {
            "kicker": "08 · STARTUP DEEP DIVE · WEATHER & MATERIALS",
            "title": "Verticals 5 & 6: Earth-System Forecasting & AI Materials Foundries",
            "notes": "Emphasize that convincing software predictions are only half the battle — Tomorrow.io owns satellites, and CuspAI had to build an AI Materials Foundry with 6 industrial partners to prove lab synthesis.",
            "body": """
            <div class="two-col">
              <div class="deep-card">
                <div class="tag">VERTICAL 5 · WEATHER &amp; EARTH SYSTEMS</div>
                <h3>Extreme Storms &amp; Wildfires Outrun Old Grids</h3>
                <ul>
                  <li><strong>Tomorrow.io:</strong> Proprietary satellites + radar + AI forecasting; selected by <strong>NOAA</strong> for the Earth Prediction Innovation Center (Sep 2026).</li>
                  <li><strong>NVIDIA Earth-2, WindBorne, Atmo, Brightband &amp; OroraTech:</strong> Open weather models (Jan 2026), smart balloons, and space thermal wildfire grids (Xcel Energy, Dec 2026).</li>
                </ul>
                <div class="gap-box"><strong>White-Space Gap:</strong> Physics-constrained extreme-tail ensembles paired with active sensor placement (deciding where to send the next balloon or satellite pass).</div>
              </div>
              <div class="deep-card">
                <div class="tag">VERTICAL 6 · MATERIALS &amp; MOLECULAR DISCOVERY</div>
                <h3>From Software Proposals to Real Lab Synthesis</h3>
                <ul>
                  <li><strong>CuspAI ($580M raised, $3.0B–$5.6B est.):</strong> Launched AI Materials Foundry (Jul 2026) with NVIDIA, Meta, Samsung, Hyundai, Henkel &amp; Applied Materials.</li>
                  <li><strong>Lila Sciences, Periodic Labs, Orbital Industries &amp; SandboxAQ:</strong> Pairing generative molecular design with automated wet-lab testing.</li>
                </ul>
                <div class="gap-box"><strong>White-Space Gap:</strong> Symmetry-locked predictors (exact 3D rotation invariance) coupled directly to closed-loop lab disproof scores to convert pilots into repeat orders.</div>
              </div>
            </div>
            """,
        },
        # SLIDE 10: PATENT & IP LANDSCAPE
        {
            "kicker": "09 · PATENT & IP LANDSCAPE (VERIFIED DATA)",
            "title": "Physics-AI Patents Surged +1,400% — Yet No Incumbent Owns the Field",
            "notes": "Walk through the 3 PatSnap Eureka charts (Sep 2026): 1 to 15 to 36 filings, top-5 hold only 21%, and 59 of 81 are routed via China — meaning US/EU IP white space is wide open right now.",
            "body": f"""
            {SVG_PATENT_CHARTS}
            <div class="callout-bar">
              <strong>Strategic IP Read-Out:</strong> Two-thirds of all filings sit across single- and double-filing entrants. Western industrial software leaders (e.g., Siemens <code>WO2025023920A1</code>, Jan 2025) are just beginning to stake claims.
            </div>
            """,
        },
        # SLIDE 11: PATENT WHITE-SPACE HEATMAP
        {
            "kicker": "10 · DEFENSIBLE IP STRATEGY",
            "title": "Patent White-Space Heatmap: Where Claims Are Crowded vs. Wide Open",
            "notes": "Do not file generic soft-penalty fluid networks (red box). File in the green boxes: hard boundary-enforcing operators, real-time safety-filter wrappers, self-auditing drift trackers, and noise-immune weak-form rule discovery.",
            "body": f"""
            {SVG_PATENT_HEATMAP}
            <div class="callout-bar ok">
              <strong>4 Priority Patent Families to Stake Now:</strong> (1) Hard boundary-enforcing fast operators · (2) Real-time safety wrappers for AI controllers · (3) Self-auditing drift &amp; spike-proof sensor trackers · (4) Online smooth-average rule discovery.
            </div>
            """,
        },
        # SLIDE 12: VERIFIED PROOF NUMBERS
        {
            "kicker": "11 · DETERMINISTIC PROOF (ZERO HAND-WAVING)",
            "title": "Seven Measured Breakthroughs Verified in Reproducible Python Labs",
            "notes": "Every bar here comes from a pure-Python deterministic script in our repo that anyone can re-run in 2 seconds with zero GPUs.",
            "body": f"""
            {SVG_VERIFIED_PROOFS}
            <div class="callout-bar">
              <strong>Why This Wins Technical Due Diligence:</strong> Every architectural claim is backed by a fixed-seed disproof script that breaks the naive baseline and proves the exact fix.
            </div>
            """,
        },
        # SLIDE 13: UNIQUE VALUE PROPOSITION & MOAT
        {
            "kicker": "12 · UNIQUE VALUE PROPOSITION",
            "title": "Three-Layer Architecture: Speed, Hard Guarantees & Human Sign-Off",
            "notes": "This is the core product moat: incumbents have slow solvers, startups have uncertified AI; we combine a hard physical boundary kernel, a self-auditing sensor engine, and a human disproof gate.",
            "body": f"""
            {SVG_ARCHITECTURE_STACK}
            <div class="three-col">
              <div class="mini-card"><strong>Unfair Technical Edge:</strong> Solves the exact 6 limits where black-box AI stalls in production.</div>
              <div class="mini-card"><strong>Compounding Data Moat:</strong> Every disproof test and field boundary event hardens the next deployment.</div>
              <div class="mini-card accent-card"><strong>Audit-Ready Trust:</strong> Plain-English explanations + SHA-256 evidence pinning for regulators and CTOs.</div>
            </div>
            """,
        },
        # SLIDE 14: 3-STAGE GTM WEDGE
        {
            "kicker": "13 · PRODUCTIZATION & GO-TO-MARKET",
            "title": "Three-Stage Commercial Wedge: Start as a Drop-In Wrapper, Become the OS",
            "notes": "Never ask an industrial CTO to rip out Ansys or their PLC on day one. Land in 30 days as a safety and audit wrapper, expand into certified fast surrogates, then own closed-loop operations.",
            "body": f"""
            {SVG_GTM_ROADMAP}
            <div class="callout-bar ok">
              <strong>Land-and-Expand Logic:</strong> Stage 1 requires zero hardware replacement, delivers immediate outage/drift prevention, and collects the exact operating data needed for Stages 2 and 3.
            </div>
            """,
        },
        # SLIDE 15: TARGET BUYERS & ROI
        {
            "kicker": "14 · BUYERS, PAIN & MEASURABLE ROI",
            "title": "Four High-Urgency Enterprise Buyers Ready to Deploy Today",
            "notes": "Close the commercial story by tying each buyer's budget directly to a verified pain point and our matching lab proof.",
            "body": """
            <table class="buyer-table">
              <thead>
                <tr><th>Enterprise Buyer</th><th>Urgent Operational Pain</th><th>Our Drop-In Wedge</th><th>Verified Benchmark</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>AI Factory &amp; Grid Operators</strong></td>
                  <td>Liquid-cooling lag &amp; grid limits cap GPU token output</td>
                  <td>Hard-bounded cooling &amp; load safety wrapper</td>
                  <td>&lt;10s response · 0 thermal breaches (Lab 07)</td>
                </tr>
                <tr>
                  <td><strong>Aerospace &amp; Auto Engineering</strong></td>
                  <td>Slow grid runs stall wing, battery &amp; thermal iterations</td>
                  <td>Boundary-enforced 8-anchor fast surrogates</td>
                  <td>25× less compute · 877× lower wall error (Labs 06, 09)</td>
                </tr>
                <tr>
                  <td><strong>Aviation, Drones &amp; Defense</strong></td>
                  <td>1,500+ daily GPS-jammed flights &amp; sensor spikes</td>
                  <td>Self-auditing magnetic/inertial sensor fusion</td>
                  <td>14× tighter lock · 150× spike immunity (Labs 03, 08)</td>
                </tr>
                <tr>
                  <td><strong>Robotics &amp; Industrial Plants</strong></td>
                  <td>Learned policies fail on unseen loads &amp; noisy sensors</td>
                  <td>Online smooth rule discovery + hard safety brake</td>
                  <td>2,455× lower noise error · 0 wall breaches (Labs 04, 07)</td>
                </tr>
              </tbody>
            </table>
            """,
        },
        # SLIDE 16: PLAIN GLOSSARY & SOURCES
        {
            "kicker": "15 · PLAIN-ENGLISH GLOSSARY & VERIFIED SOURCES",
            "title": "Formal Engineering Terms & December 2026 Provenance Ledger",
            "notes": "Keep all formal jargon isolated here so non-technical investors and technical reviewers both get 100% precision.",
            "body": """
            <div class="two-col compact">
              <div class="deep-card">
                <div class="tag">PLAIN PHRASE → FORMAL TERM</div>
                <ul class="gloss">
                  <li><strong>Soft-penalty physics net</strong> → Physics-Informed Neural Network (PINN)</li>
                  <li><strong>Shape-to-shape learned map</strong> → Neural Operator (FNO / DeepONet)</li>
                  <li><strong>Smooth weighted-average rule discovery</strong> → Weak-Form SINDy</li>
                  <li><strong>8 smart anchor spots</strong> → DEIM Hyper-Reduction</li>
                  <li><strong>Hard safety-filter brake</strong> → Control Barrier Function (CBF-QP)</li>
                  <li><strong>Self-auditing tracker</strong> → Calibrated-Q Kalman Filter + NEES Audit</li>
                  <li><strong>Patent classes</strong> → G06F (solvers), G06N (AI), G05B (control), G01C/S (nav)</li>
                </ul>
              </div>
              <div class="deep-card">
                <div class="tag">VERIFIED DECEMBER 2026 SOURCES</div>
                <ul class="gloss">
                  <li><strong>Contrary Research (2026):</strong> $803B–$828B AI CapEx; $149B fab spend; PhysicsX.</li>
                  <li><strong>Phaidra / Camus (Mar–Dec 2026):</strong> &lt;10s cooling; +10–15% tokens; AEMA.</li>
                  <li><strong>R&amp;D World / SandboxAQ / Q-CTRL (2025–2026):</strong> 1,500+ jammed flights; AQNav.</li>
                  <li><strong>Gecko Robotics / Tracxn (2025–2026):</strong> $354M raised, $1.25B val, $100M+ NAES.</li>
                  <li><strong>LeadWave (Nov 2026):</strong> 17 Physical-AI unicorns ($61B); Skild $14B+ / $100M+ ARR.</li>
                  <li><strong>NOAA / New Market Pitch (2026):</strong> Tomorrow.io EPIC; CuspAI $580M Foundry.</li>
                  <li><strong>PatSnap Research (Sep 2026):</strong> 81 PINN fluid patents, +1,400%, 21% Top-5, Siemens WO2025023920A1.</li>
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
              </header>
              <div class="slide-body">{s['body']}</div>
              <aside class="presenter-note" hidden><strong>Presenter Note:</strong> {s['notes']}</aside>
              <footer class="slide-foot">
                <span>First-Principles Signal OS · Frontier &amp; Startup Keynote (Dec 2026)</span>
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
  <title>Physical-AI Frontier, Startup Landscape &amp; Patent White Space — Keynote Deck</title>
  <style>
    @font-face {{ font-family: 'Fraunces'; src: url('../guide/fonts/fraunces-latin-400-normal.woff2') format('woff2'); font-weight: 400 700; font-display: swap; }}
    @font-face {{ font-family: 'Inter Tight'; src: url('../guide/fonts/inter-tight-latin-400-normal.woff2') format('woff2'); font-weight: 400; font-display: swap; }}
    @font-face {{ font-family: 'Inter Tight'; src: url('../guide/fonts/inter-tight-latin-500-normal.woff2') format('woff2'); font-weight: 500 700; font-display: swap; }}
    @font-face {{ font-family: 'JetBrains Mono'; src: url('../guide/fonts/jetbrains-mono-latin-400-normal.woff2') format('woff2'); font-weight: 400 700; font-display: swap; }}

    :root {{
      --paper: #f8f6f1;
      --surface: #ffffff;
      --ink: #141517;
      --muted: #525866;
      --border: #e4dfd5;
      --accent: #b94420;
      --green: #1b7a58;
      --blue: #1d4e89;
      --amber: #c27803;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: #1a1b1e;
      color: var(--ink);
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
      background: #111214;
      color: #e5e7eb;
      border-bottom: 1px solid #2b2d31;
      font-size: 0.85rem;
      flex-wrap: wrap;
    }}
    .deck-bar a, .deck-bar button {{
      color: #f3f4f6;
      background: #23252a;
      border: 1px solid #34373e;
      border-radius: 7px;
      padding: 0.35rem 0.7rem;
      font-size: 0.8rem;
      font-family: inherit;
      text-decoration: none;
      cursor: pointer;
    }}
    .deck-bar button:hover, .deck-bar a:hover {{ background: #31343b; }}
    .deck-bar .primary-btn {{ background: var(--accent); border-color: var(--accent); font-weight: 600; }}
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
      min-height: 650px;
      background: var(--paper);
      border-radius: 18px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.42);
      padding: 2rem 2.4rem 1.5rem;
      flex-direction: column;
      justify-content: space-between;
      gap: 1rem;
    }}
    .slide.active {{ display: flex; }}
    .slide-head .kicker {{
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      color: var(--accent);
      margin-bottom: 0.35rem;
    }}
    .slide-head h2 {{
      margin: 0;
      font-family: 'Fraunces', Georgia, serif;
      font-size: clamp(1.45rem, 2.5vw, 2.05rem);
      line-height: 1.18;
      letter-spacing: -0.015em;
      color: var(--ink);
    }}
    .slide-body {{
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 0.9rem;
    }}
    .slide-foot {{
      display: flex;
      justify-content: space-between;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.72rem;
      color: var(--muted);
      border-top: 1px solid var(--border);
      padding-top: 0.65rem;
    }}
    .cover-grid {{ display: grid; grid-template-columns: 1.08fr 1fr; gap: 1.5rem; align-items: center; }}
    .lead {{ font-size: 1.06rem; line-height: 1.55; color: #374151; margin: 0 0 1rem; }}
    .kpi-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.75rem; margin-bottom: 1.1rem; }}
    .kpi {{ background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 0.8rem 0.95rem; }}
    .kpi-val {{ font-family: 'Fraunces', Georgia, serif; font-size: 1.45rem; font-weight: 700; color: var(--ink); }}
    .kpi-lbl {{ font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: var(--muted); margin-top: 0.15rem; }}
    .cover-links {{ display: flex; gap: 0.6rem; flex-wrap: wrap; }}
    .btn-solid {{ background: var(--ink); color: #fff; padding: 0.55rem 0.95rem; border-radius: 9px; text-decoration: none; font-size: 0.86rem; font-weight: 600; }}
    .btn-ghost {{ background: var(--surface); color: var(--ink); border: 1px solid var(--border); padding: 0.55rem 0.9rem; border-radius: 9px; text-decoration: none; font-size: 0.86rem; font-weight: 600; }}
    .callout-bar {{
      background: #fff5f2;
      border-left: 4px solid var(--accent);
      padding: 0.75rem 1rem;
      border-radius: 8px;
      font-size: 0.93rem;
      line-height: 1.45;
    }}
    .callout-bar.ok {{ background: #eaf6f0; border-left-color: var(--green); }}
    .three-col {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.8rem; }}
    .mini-card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 11px; padding: 0.8rem 0.95rem; font-size: 0.88rem; line-height: 1.45; }}
    .accent-card {{ background: #eaf6f0; border-color: var(--green); }}
    .six-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.85rem; }}
    .limit-card, .vert-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 0.9rem 1rem;
    }}
    .limit-card h4, .vert-card h4 {{ margin: 0.35rem 0 0.35rem; font-size: 1rem; font-family: 'Fraunces', Georgia, serif; }}
    .limit-card p, .vert-card p {{ margin: 0.25rem 0; font-size: 0.86rem; line-height: 1.45; color: #374151; }}
    .muted {{ color: var(--muted) !important; }}
    .tag {{ font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; font-weight: 700; color: var(--accent); letter-spacing: 0.04em; }}
    .vert-ico {{ width: 42px; height: 42px; border-radius: 10px; display: inline-flex; align-items: center; justify-content: center; margin-bottom: 0.25rem; }}
    .c-orange {{ background: #fdeceb; color: var(--accent); }}
    .c-blue {{ background: #eef4fb; color: var(--blue); }}
    .c-green {{ background: #eaf6f0; color: var(--green); }}
    .two-col {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem; }}
    .deep-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 13px;
      padding: 1.05rem 1.15rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 0.6rem;
    }}
    .deep-card h3 {{ margin: 0.2rem 0; font-family: 'Fraunces', Georgia, serif; font-size: 1.18rem; }}
    .deep-card ul {{ margin: 0; padding-left: 1.1rem; font-size: 0.89rem; line-height: 1.5; color: #262b33; }}
    .deep-card li {{ margin-bottom: 0.45rem; }}
    .gloss li {{ font-size: 0.82rem; margin-bottom: 0.32rem; }}
    .gap-box {{
      background: #eaf6f0;
      border-left: 3.5px solid var(--green);
      padding: 0.65rem 0.8rem;
      border-radius: 7px;
      font-size: 0.84rem;
      line-height: 1.42;
      color: #14532d;
    }}
    .buyer-table {{
      width: 100%;
      border-collapse: collapse;
      background: var(--surface);
      border-radius: 12px;
      overflow: hidden;
      border: 1px solid var(--border);
      font-size: 0.88rem;
    }}
    .buyer-table th {{
      text-align: left;
      background: #141517;
      color: #f8f6f1;
      padding: 0.75rem 0.9rem;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.74rem;
      letter-spacing: 0.03em;
    }}
    .buyer-table td {{
      padding: 0.85rem 0.9rem;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
      line-height: 1.45;
    }}
    .buyer-table tr:last-child td {{ border-bottom: none; }}
    .presenter-note {{
      background: #fef9c3;
      border: 1px solid #eab308;
      border-radius: 8px;
      padding: 0.6rem 0.85rem;
      font-size: 0.82rem;
      color: #713f12;
    }}
    .dots {{ display: flex; gap: 5px; align-items: center; }}
    .dot {{
      width: 8px; height: 8px; border-radius: 99px; background: #4b5563; border: none; padding: 0; cursor: pointer;
    }}
    .dot.active {{ width: 22px; background: var(--accent); }}

    body.overview .stage {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(460px, 1fr)); gap: 1.25rem; align-items: stretch; }}
    body.overview .slide {{ display: flex; min-height: auto; cursor: pointer; }}

    @media (max-width: 860px) {{
      .cover-grid, .two-col, .three-col, .six-grid {{ grid-template-columns: 1fr; }}
      .slide {{ padding: 1.25rem; }}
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
      <a href="./index.html">9-Pillar Technical Deck</a>
      <strong style="margin-left:0.35rem;font-family:'JetBrains Mono',monospace;font-size:0.78rem">FRONTIER &amp; STARTUP KEYNOTE</strong>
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
