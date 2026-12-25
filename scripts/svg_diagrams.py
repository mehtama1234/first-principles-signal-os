#!/usr/bin/env python3
"""Handcrafted Sense-to-Silicon SVG technical diagrams, graphs, and charts.

Exact house palette (guide-tokens.css):
  Page: #f4ede1  Paper: #fbf8f2  Sand: #ece4d5  Line: #dccfba
  Ink: #211a16   Muted: #54493f  Seam: #8f7d69  Rust: #9b4019
  Espresso: #3a2e26  Peach: #e3b98f
Zero #ffffff, zero gradients, zero emojis, crisp 1.5px strokes, 6px radii.
"""
from __future__ import annotations

import html


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _frame(title: str, subtitle: str, body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 350" role="img" aria-label="{_esc(title)}" class="s2s-diagram">
  <rect x="1" y="1" width="878" height="348" rx="6" fill="#fbf8f2" stroke="#211a16" stroke-width="1.5"/>
  <line x1="24" y1="54" x2="856" y2="54" stroke="#dccfba" stroke-width="1"/>
  <text x="24" y="26" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019" letter-spacing="0.08em">{_esc(title.upper())}</text>
  <text x="24" y="45" font-family="'Inter Tight',sans-serif" font-size="13.5" fill="#54493f">{_esc(subtitle)}</text>
  {body}
</svg>"""


def svg_heat_bar_boundary(caption: str = "") -> str:
    body = """
  <!-- Left panel: Unpinned bar -->
  <rect x="24" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  <text x="40" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#54493f">WEAK WALL WEIGHT · LOCAL BEND LOOKS CLEAN</text>
  <line x1="56" y1="278" x2="394" y2="278" stroke="#211a16" stroke-width="1.5"/>
  <line x1="56" y1="112" x2="56" y2="278" stroke="#211a16" stroke-width="1.5"/>
  <!-- Grid lines -->
  <line x1="56" y1="168" x2="394" y2="168" stroke="#dccfba" stroke-dasharray="3 4"/>
  <line x1="56" y1="223" x2="394" y2="223" stroke="#dccfba" stroke-dasharray="3 4"/>
  <!-- True curve (grounded at 0) -->
  <path d="M56 278 Q225 142 394 278" fill="none" stroke="#211a16" stroke-width="2.2"/>
  <!-- Shifted curve (+50 deg, identical curvature!) -->
  <path d="M56 218 Q225 82 394 218" fill="none" stroke="#9b4019" stroke-width="2.4" stroke-dasharray="7 5"/>
  <!-- Shift arrows -->
  <line x1="120" y1="242" x2="120" y2="188" stroke="#9b4019" stroke-width="1.5"/>
  <polygon points="120,183 116,191 124,191" fill="#9b4019"/>
  <line x1="330" y1="242" x2="330" y2="188" stroke="#9b4019" stroke-width="1.5"/>
  <polygon points="330,183 326,191 334,191" fill="#9b4019"/>
  <text x="150" y="182" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">+50° whole-bar shift</text>
  <text x="150" y="197" font-family="'Inter Tight',sans-serif" font-size="12" fill="#54493f">Same inside bend everywhere</text>
  <text x="64" y="298" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Left end (0°)</text>
  <text x="310" y="298" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Right end (0°)</text>

  <!-- Right panel: Pinned walls -->
  <rect x="460" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <text x="476" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">PINNED WALLS · SHIFT &amp; TILT LOCKED OUT</text>
  <line x1="492" y1="278" x2="830" y2="278" stroke="#211a16" stroke-width="1.5"/>
  <line x1="492" y1="112" x2="492" y2="278" stroke="#211a16" stroke-width="1.5"/>
  <line x1="492" y1="168" x2="830" y2="168" stroke="#dccfba" stroke-dasharray="3 4"/>
  <line x1="492" y1="223" x2="830" y2="223" stroke="#dccfba" stroke-dasharray="3 4"/>
  <!-- Locked curve -->
  <path d="M492 278 Q661 142 830 278" fill="none" stroke="#9b4019" stroke-width="2.6"/>
  <!-- Hard wall clamps -->
  <rect x="484" y="266" width="16" height="24" rx="3" fill="#211a16"/>
  <rect x="822" y="266" width="16" height="24" rx="3" fill="#211a16"/>
  <circle cx="492" cy="278" r="5" fill="#9b4019" stroke="#fbf8f2" stroke-width="1.5"/>
  <circle cx="830" cy="278" r="5" fill="#9b4019" stroke="#fbf8f2" stroke-width="1.5"/>
  <text x="580" y="148" font-family="'Inter Tight',sans-serif" font-size="13" font-weight="500" fill="#211a16">Unique true curve locked</text>
  <text x="580" y="166" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Both ends clamped hard at 0°</text>
  <text x="502" y="302" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Pinned wall</text>
  <text x="752" y="302" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Pinned wall</text>
"""
    return _frame(
        "Physical Mechanism · Local Bend vs. Pinned Walls",
        caption or "Adding a constant shift leaves every neighbor-to-neighbor bend unchanged until both physical ends are pinned.",
        body,
    )


def svg_moving_wave_frame(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  <text x="40" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#54493f">FIXED CAMERA · ONE PULSE BECOMES MANY SHAPES</text>
  <line x1="48" y1="266" x2="396" y2="266" stroke="#211a16" stroke-width="1.5"/>
  <!-- 5 shifted pulses -->
  <path d="M56 266 Q88 150 120 266" fill="none" stroke="#8f7d69" stroke-width="1.6"/>
  <path d="M110 266 Q142 150 174 266" fill="none" stroke="#8f7d69" stroke-width="1.6"/>
  <path d="M164 266 Q196 150 228 266" fill="none" stroke="#54493f" stroke-width="1.8"/>
  <path d="M218 266 Q250 150 282 266" fill="none" stroke="#54493f" stroke-width="1.8"/>
  <path d="M272 266 Q304 150 336 266" fill="none" stroke="#211a16" stroke-width="2.2"/>
  <!-- Motion arrow -->
  <line x1="90" y1="132" x2="310" y2="132" stroke="#9b4019" stroke-width="1.6"/>
  <polygon points="316,132 306,127 306,137" fill="#9b4019"/>
  <text x="148" y="124" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">Wave travels across fixed pixels</text>
  <text x="48" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Fixed grid sees 15+ separate overlapping shapes</text>

  <rect x="460" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <text x="476" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">MOVING FRAME · ONE SINGLE SHAPE</text>
  <line x1="484" y1="266" x2="832" y2="266" stroke="#211a16" stroke-width="1.5"/>
  <line x1="658" y1="120" x2="658" y2="266" stroke="#8f7d69" stroke-dasharray="4 4"/>
  <!-- Single collapsed pulse -->
  <path d="M580 266 Q658 118 736 266" fill="rgba(155,64,25,0.12)" stroke="#9b4019" stroke-width="2.8"/>
  <circle cx="658" cy="192" r="5" fill="#9b4019"/>
  <text x="670" y="142" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Center stays fixed</text>
  <text x="670" y="158" font-family="'Inter Tight',sans-serif" font-size="12" fill="#54493f">All frames stack cleanly</text>
  <text x="484" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#211a16">Tracking wave center collapses 15 shapes down to 1</text>
"""
    return _frame(
        "Physical Mechanism · Fixed Grid vs. Moving-Wave Frame",
        caption or "A fixed grid chops one traveling pulse into many shapes; riding with the wave center keeps it as one shape.",
        body,
    )


def svg_smooth_bump_noise(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  <text x="40" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#54493f">RAW NEIGHBOR SUBTRACTION · STATIC EXPLODES</text>
  <line x1="48" y1="264" x2="396" y2="264" stroke="#211a16" stroke-width="1.5"/>
  <!-- Jagged noisy signal -->
  <polyline points="54,230 74,170 94,250 114,132 134,242 154,120 174,252 194,128 214,246 234,116 254,254 274,136 294,240 314,122 334,248 354,142 374,234 390,158" fill="none" stroke="#9b4019" stroke-width="1.9"/>
  <text x="48" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Dividing jitter by a tiny time step magnifies static</text>

  <rect x="460" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <text x="476" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">SMOOTH BUMP AVERAGING · STATIC CANCELS OUT</text>
  <line x1="484" y1="264" x2="832" y2="264" stroke="#211a16" stroke-width="1.5"/>
  <!-- Smooth bell bump envelope -->
  <path d="M510 264 C560 264 590 128 658 128 C726 128 756 264 806 264 Z" fill="rgba(155,64,25,0.12)" stroke="#9b4019" stroke-width="2.4"/>
  <!-- True clean trend line -->
  <path d="M492 238 Q658 148 824 186" fill="none" stroke="#211a16" stroke-width="2.4"/>
  <text x="602" y="118" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">Smooth bump window</text>
  <text x="484" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#211a16">Up-and-down jitter cancels inside each smooth window</text>
"""
    return _frame(
        "Physical Mechanism · Neighbor Subtraction vs. Smooth Bump Averages",
        caption or "Tiny time steps amplify sensor jitter; shifting the rate check onto smooth bump curves cancels random static.",
        body,
    )


def svg_l1_vs_l2_spikes(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <line x1="78" y1="286" x2="824" y2="286" stroke="#211a16" stroke-width="1.5"/>
  <line x1="78" y1="96" x2="78" y2="286" stroke="#211a16" stroke-width="1.5"/>
  <line x1="78" y1="158" x2="824" y2="158" stroke="#dccfba" stroke-dasharray="3 4"/>
  <line x1="78" y1="222" x2="824" y2="222" stroke="#dccfba" stroke-dasharray="3 4"/>
  <!-- True / Plain-distance line -->
  <line x1="94" y1="268" x2="800" y2="174" stroke="#211a16" stroke-width="2.8"/>
  <!-- Hijacked Squared-error line -->
  <line x1="94" y1="262" x2="800" y2="108" stroke="#9b4019" stroke-width="2.2" stroke-dasharray="7 5"/>
  <!-- Honest sensor dots -->
  <circle cx="130" cy="262" r="4.5" fill="#211a16"/>
  <circle cx="195" cy="254" r="4.5" fill="#211a16"/>
  <circle cx="260" cy="245" r="4.5" fill="#211a16"/>
  <circle cx="330" cy="237" r="4.5" fill="#211a16"/>
  <circle cx="400" cy="227" r="4.5" fill="#211a16"/>
  <circle cx="470" cy="218" r="4.5" fill="#211a16"/>
  <circle cx="540" cy="208" r="4.5" fill="#211a16"/>
  <circle cx="620" cy="198" r="4.5" fill="#211a16"/>
  <circle cx="700" cy="187" r="4.5" fill="#211a16"/>
  <circle cx="770" cy="178" r="4.5" fill="#211a16"/>
  <!-- 2 Broken spike readings -->
  <circle cx="645" cy="108" r="6.5" fill="#9b4019" stroke="#fbf8f2" stroke-width="1.5"/>
  <circle cx="735" cy="102" r="6.5" fill="#9b4019" stroke="#fbf8f2" stroke-width="1.5"/>
  <line x1="645" y1="115" x2="645" y2="194" stroke="#9b4019" stroke-width="1.3" stroke-dasharray="3 3"/>
  <text x="530" y="98" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">Broken spikes (10× gap = 100× squared pull)</text>
  <text x="480" y="142" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">Squared-error fit dragged off course</text>
  <text x="480" y="254" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Plain-distance fit stays locked on honest readings</text>
  <text x="78" y="308" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Input reading →</text>
"""
    return _frame(
        "Physical Mechanism · Squared Error vs. Plain Absolute Distance",
        caption or "Squaring gaps lets a tiny handful of broken spikes hijack the line; plain distance follows the honest majority.",
        body,
    )


def svg_waterbed_brake(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="440" height="256" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  <text x="40" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#54493f">SPEED-SHAKING TRADEOFF · PUSH DOWN HERE, BULGE THERE</text>
  <line x1="56" y1="204" x2="438" y2="204" stroke="#211a16" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="366" y="196" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#54493f">1× neutral line</text>
  <!-- Waterbed curve: pushed below 1 on left, bulges above 1 in middle -->
  <path d="M56 266 C120 264 168 258 210 204 C252 146 284 114 328 148 C362 174 396 198 438 202" fill="none" stroke="#9b4019" stroke-width="2.6"/>
  <path d="M56 204 L56 266 C120 264 168 258 210 204 Z" fill="rgba(58,46,38,0.10)"/>
  <path d="M210 204 C252 146 284 114 328 148 C362 174 396 198 438 202 L438 204 Z" fill="rgba(155,64,25,0.14)"/>
  <text x="66" y="250" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#211a16">Slow wobble</text>
  <text x="66" y="263" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#211a16">pushed down</text>
  <text x="242" y="128" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#9b4019">Mandatory</text>
  <text x="242" y="142" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#9b4019">shaking bulge</text>
  <text x="56" y="302" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Slow disturbance → Fast disturbance</text>

  <rect x="484" y="70" width="372" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <text x="500" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">MILLISECOND SAFETY BRAKE · ZERO WALL BREACH</text>
  <!-- Hard physical wall -->
  <rect x="782" y="114" width="16" height="170" fill="#211a16"/>
  <text x="720" y="128" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#211a16">Hard wall</text>
  <!-- Unsafe command trajectory crossing wall -->
  <path d="M510 246 Q650 220 822 152" fill="none" stroke="#8f7d69" stroke-width="2" stroke-dasharray="6 4"/>
  <!-- Safe trimmed trajectory curving along wall -->
  <path d="M510 246 Q670 222 764 176 Q774 166 774 126" fill="none" stroke="#9b4019" stroke-width="2.8"/>
  <circle cx="712" cy="198" r="5" fill="#9b4019"/>
  <text x="520" y="176" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Unchecked guess crosses wall</text>
  <text x="520" y="280" font-family="'Inter Tight',sans-serif" font-size="12.5" font-weight="500" fill="#211a16">Brake trims only the unsafe push</text>
"""
    return _frame(
        "Physical Mechanism · Speed-Shaking Tradeoff & Millisecond Safety Brake",
        caption or "Quieting slow wobble on a tipping system forces shaking elsewhere; a hard safety brake trims commands before the wall.",
        body,
    )


def svg_kalman_doubt_audit(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <line x1="68" y1="280" x2="824" y2="280" stroke="#211a16" stroke-width="1.5"/>
  <line x1="68" y1="104" x2="68" y2="280" stroke="#211a16" stroke-width="1.5"/>
  <!-- True path curving under wind -->
  <path d="M84 236 C220 232 340 218 460 184 C580 150 690 132 806 122" fill="none" stroke="#211a16" stroke-width="2.6"/>
  <!-- Overconfident tracker (zero doubt) drifting straight -->
  <path d="M84 236 L806 254" fill="none" stroke="#8f7d69" stroke-width="2.2" stroke-dasharray="7 5"/>
  <!-- Self-checked tracker staying locked -->
  <path d="M84 236 C220 234 340 222 460 190 C580 156 690 136 806 126" fill="none" stroke="#9b4019" stroke-width="2.4"/>
  <!-- Fresh GPS fixes -->
  <circle cx="240" cy="226" r="4.5" fill="#9b4019"/>
  <circle cx="420" cy="196" r="4.5" fill="#9b4019"/>
  <circle cx="580" cy="152" r="4.5" fill="#9b4019"/>
  <circle cx="740" cy="128" r="4.5" fill="#9b4019"/>
  <!-- Drift gap callout -->
  <line x1="740" y1="134" x2="740" y2="246" stroke="#9b4019" stroke-width="1.4" stroke-dasharray="3 3"/>
  <text x="546" y="218" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Zero motion doubt ignores fresh GPS →</text>
  <text x="270" y="148" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">Self-checked tracker stays locked on live fixes</text>
  <text x="68" y="304" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Time (wind pushes real path off forecast) →</text>
"""
    return _frame(
        "Physical Mechanism · Overconfident Tracker vs. Live Self-Check",
        caption or "When motion doubt shrinks to zero, a tracker ignores fresh sensors; realistic doubt preserves lock under surprise.",
        body,
    )


def svg_deim_anchor_spots(caption: str = "") -> str:
    dots = []
    anchors = {(1, 1), (3, 0), (5, 2), (7, 1), (9, 3), (2, 3), (6, 0), (8, 2)}
    for gx in range(11):
        for gy in range(4):
            cx = 76 + gx * 30
            cy = 132 + gy * 42
            if (gx, gy) in anchors:
                dots.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#9b4019" stroke="#211a16" stroke-width="1.4"/>')
            else:
                dots.append(f'<circle cx="{cx}" cy="{cy}" r="2.6" fill="#8f7d69"/>')
    body = f"""
  <rect x="24" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <text x="40" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">8 CHOSEN ANCHOR SPOTS ON A FULL FLOW GRID</text>
  {''.join(dots)}
  <text x="48" y="302" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#211a16">Rust dots = 8 anchor spots · Grey dots = skipped cells</text>

  <rect x="460" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  <text x="476" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#54493f">RECONSTRUCTED SMOOTH FIELD WITHOUT FULL-GRID WORK</text>
  <path d="M490 250 C550 130 620 130 660 198 C700 264 760 256 826 146" fill="none" stroke="#211a16" stroke-width="2.6"/>
  <circle cx="536" cy="176" r="5" fill="#9b4019"/>
  <circle cx="604" cy="148" r="5" fill="#9b4019"/>
  <circle cx="672" cy="214" r="5" fill="#9b4019"/>
  <circle cx="748" cy="236" r="5" fill="#9b4019"/>
  <circle cx="804" cy="174" r="5" fill="#9b4019"/>
  <text x="490" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Smooth repeating shapes lock the whole curve from key spots</text>
"""
    return _frame(
        "Physical Mechanism · Full-Grid Work vs. Eight Chosen Anchor Spots",
        caption or "When a smooth field repeats a few core shapes, checking only key anchor spots rebuilds the entire grid.",
        body,
    )


def svg_time_freq_window(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  <text x="40" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#54493f">SHARP BOX CUT · SPLATTERS FALSE TONES</text>
  <line x1="48" y1="264" x2="396" y2="264" stroke="#211a16" stroke-width="1.5"/>
  <!-- Box window -->
  <polyline points="120,264 120,134 280,134 280,264" fill="rgba(58,46,38,0.08)" stroke="#211a16" stroke-width="2.2"/>
  <!-- Ripples / false sidelobes -->
  <path d="M52 264 Q72 222 92 264 Q106 238 120 264" fill="none" stroke="#9b4019" stroke-width="1.8"/>
  <path d="M280 264 Q294 238 308 264 Q328 222 348 264 Q368 242 388 264" fill="none" stroke="#9b4019" stroke-width="1.8"/>
  <text x="148" y="122" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Abrupt on/off cliff</text>
  <text x="48" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#9b4019">Sharp edges leak fake side-tones across pitch</text>

  <rect x="460" y="70" width="396" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <text x="476" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">ADAPTIVE SMOOTH WINDOWS · WIDE FOR HUMS, NARROW FOR CLICKS</text>
  <!-- Time-pitch tiling boxes -->
  <rect x="488" y="118" width="160" height="44" rx="4" fill="#ece4d5" stroke="#211a16" stroke-width="1.3"/>
  <rect x="656" y="118" width="160" height="44" rx="4" fill="#ece4d5" stroke="#211a16" stroke-width="1.3"/>
  <text x="514" y="144" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#211a16">Long window · slow hum</text>
  <rect x="488" y="172" width="76" height="92" rx="4" fill="rgba(155,64,25,0.12)" stroke="#9b4019" stroke-width="1.5"/>
  <rect x="572" y="172" width="76" height="92" rx="4" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/>
  <rect x="656" y="172" width="76" height="92" rx="4" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/>
  <rect x="740" y="172" width="76" height="92" rx="4" fill="#fbf8f2" stroke="#211a16" stroke-width="1.3"/>
  <text x="496" y="218" font-family="'JetBrains Mono',monospace" font-size="10" fill="#9b4019">Brief</text>
  <text x="496" y="232" font-family="'JetBrains Mono',monospace" font-size="10" fill="#9b4019">click</text>
  <text x="488" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#211a16">Equal area boxes respect the hard time-pitch floor</text>
"""
    return _frame(
        "Physical Mechanism · Sharp Cuts vs. Adaptive Time-Pitch Windows",
        caption or "No window gives exact timing and exact pitch together; adaptive smooth windows match window width to signal speed.",
        body,
    )


def svg_drift_vs_push(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <!-- Box 1: State now -->
  <rect x="52" y="156" width="166" height="84" rx="6" fill="#fbf8f2" stroke="#211a16" stroke-width="1.5"/>
  <text x="70" y="188" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">CURRENT STATE</text>
  <text x="70" y="212" font-family="'Inter Tight',sans-serif" font-size="14" font-weight="500" fill="#211a16">Position + Speed</text>

  <!-- Upper branch: Natural Drift -->
  <line x1="218" y1="180" x2="310" y2="138" stroke="#211a16" stroke-width="1.8"/>
  <polygon points="315,136 305,135 309,144" fill="#211a16"/>
  <rect x="318" y="102" width="234" height="72" rx="6" fill="#ece4d5" stroke="#211a16" stroke-width="1.5"/>
  <text x="336" y="130" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">NATURAL DRIFT</text>
  <text x="336" y="154" font-family="'Inter Tight',sans-serif" font-size="13" fill="#54493f">What the system does unforced</text>

  <!-- Lower branch: Motor Push -->
  <line x1="218" y1="218" x2="310" y2="256" stroke="#9b4019" stroke-width="1.8"/>
  <polygon points="315,258 309,250 305,259" fill="#9b4019"/>
  <rect x="318" y="220" width="234" height="72" rx="6" fill="rgba(155,64,25,0.12)" stroke="#9b4019" stroke-width="1.8"/>
  <text x="336" y="248" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">MOTOR / HEATER PUSH</text>
  <text x="336" y="272" font-family="'Inter Tight',sans-serif" font-size="13" fill="#211a16">Known external command</text>

  <!-- Combine into Next State -->
  <line x1="552" y1="138" x2="646" y2="184" stroke="#211a16" stroke-width="1.8"/>
  <line x1="552" y1="256" x2="646" y2="210" stroke="#9b4019" stroke-width="1.8"/>
  <rect x="650" y="156" width="176" height="84" rx="6" fill="#3a2e26" stroke="#211a16" stroke-width="1.5"/>
  <text x="668" y="188" font-family="'JetBrains Mono',monospace" font-size="11" fill="#e3b98f">NEXT STATE</text>
  <text x="668" y="212" font-family="'Inter Tight',sans-serif" font-size="14" font-weight="500" fill="#fbf8f2">Accurate on new cmds</text>
"""
    return _frame(
        "Physical Mechanism · Separating Natural Drift From External Push",
        caption or "Mixing your own control push into natural motion ruins forecasts whenever you turn the knob in a new way.",
        body,
    )


def svg_gpu_roofline_tiling(caption: str = "") -> str:
    body = """
  <!-- Left: Roofline chart -->
  <rect x="24" y="70" width="420" height="256" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  <text x="40" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#54493f">CHIP SPEED WALL · MEMORY WIRES VS. MATH CEILING</text>
  <line x1="60" y1="274" x2="416" y2="274" stroke="#211a16" stroke-width="1.5"/>
  <line x1="60" y1="112" x2="60" y2="274" stroke="#211a16" stroke-width="1.5"/>
  <!-- Roofline knee -->
  <polyline points="60,274 220,132 410,132" fill="none" stroke="#211a16" stroke-width="2.6"/>
  <line x1="220" y1="132" x2="220" y2="274" stroke="#8f7d69" stroke-dasharray="4 4"/>
  <!-- Naive dot (stuck on memory slope) -->
  <circle cx="112" cy="228" r="6" fill="#8f7d69" stroke="#211a16" stroke-width="1.5"/>
  <text x="124" y="232" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#54493f">Naive: waiting on wires</text>
  <!-- Fused/tiled dot (near math ceiling) -->
  <circle cx="316" cy="132" r="6.5" fill="#9b4019" stroke="#fbf8f2" stroke-width="1.5"/>
  <text x="236" y="122" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#9b4019">Block-tiled: hits math ceiling</text>
  <text x="60" y="298" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#54493f">Math steps done per byte moved from main memory →</text>

  <!-- Right: Fast on-chip vs slow main memory -->
  <rect x="464" y="70" width="392" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <text x="480" y="94" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">KEEP SMALL BLOCKS NEXT TO THE MATH UNITS</text>
  <rect x="492" y="118" width="144" height="148" rx="6" fill="#ece4d5" stroke="#211a16" stroke-width="1.4"/>
  <text x="510" y="144" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">MAIN MEMORY</text>
  <text x="510" y="166" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Large · ~500 cycles</text>
  <text x="510" y="186" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Narrow wire</text>
  <line x1="636" y1="192" x2="684" y2="192" stroke="#9b4019" stroke-width="2.2"/>
  <polygon points="690,192 680,187 680,197" fill="#9b4019"/>
  <rect x="692" y="118" width="140" height="148" rx="6" fill="#3a2e26" stroke="#211a16" stroke-width="1.5"/>
  <text x="708" y="144" font-family="'JetBrains Mono',monospace" font-size="11" fill="#e3b98f">ON-CHIP FAST</text>
  <text x="708" y="166" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#fbf8f2">Tiny · ~5 cycles</text>
  <text x="708" y="186" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#fbf8f2">Reuse blocks here</text>
  <text x="492" y="298" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#211a16">Repeating math on-chip beats slow main-memory round trips</text>
"""
    return _frame(
        "Physical Mechanism · Waiting on Memory Wires vs. On-Chip Block Reuse",
        caption or "AI chips compute far faster than memory wires feed them; keeping small blocks on-chip removes the memory wall.",
        body,
    )


def svg_network_aimd_queue(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <line x1="72" y1="278" x2="824" y2="278" stroke="#211a16" stroke-width="1.5"/>
  <line x1="72" y1="104" x2="72" y2="278" stroke="#211a16" stroke-width="1.5"/>
  <!-- Fair share line -->
  <line x1="72" y1="186" x2="824" y2="186" stroke="#8f7d69" stroke-dasharray="5 4"/>
  <text x="720" y="178" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#54493f">Fair wire share</text>
  <!-- Sender A sawtooth (starts high, drops by half, climbs +1) -->
  <polyline points="84,124 220,108 220,192 380,152 380,214 540,174 540,224 700,180 700,226 810,186" fill="none" stroke="#9b4019" stroke-width="2.4"/>
  <!-- Sender B sawtooth (starts low, climbs +1, converges) -->
  <polyline points="84,264 220,240 220,258 380,218 380,248 540,206 540,238 700,194 700,232 810,190" fill="none" stroke="#211a16" stroke-width="2.2"/>
  <text x="104" y="114" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">Busy sender (halves on drop)</text>
  <text x="104" y="252" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">New sender (+1 steady climb)</text>
  <text x="72" y="304" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Round trips → Both senders converge to equal share without a central boss</text>
"""
    return _frame(
        "Physical Mechanism · Equal Step-Up, Half Cut-Down Sharing",
        caption or "Adding equal small steps and cutting by half on congestion drives independent senders to an equal share.",
        body,
    )


def svg_rl_credit_delay(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <!-- Timeline steps -->
  <line x1="88" y1="196" x2="788" y2="196" stroke="#211a16" stroke-width="1.8"/>
  <circle cx="120" cy="196" r="14" fill="#fbf8f2" stroke="#211a16" stroke-width="1.8"/>
  <circle cx="290" cy="196" r="14" fill="#fbf8f2" stroke="#211a16" stroke-width="1.8"/>
  <circle cx="460" cy="196" r="14" fill="#fbf8f2" stroke="#211a16" stroke-width="1.8"/>
  <circle cx="630" cy="196" r="14" fill="#fbf8f2" stroke="#211a16" stroke-width="1.8"/>
  <circle cx="776" cy="196" r="16" fill="#9b4019" stroke="#211a16" stroke-width="1.8"/>
  <text x="92" y="232" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Choice 1</text>
  <text x="262" y="232" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Choice 2</text>
  <text x="432" y="232" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Choice 3</text>
  <text x="602" y="232" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Choice 4</text>
  <text x="728" y="232" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">Late Outcome</text>
  <!-- Backward credit propagation arcs -->
  <path d="M768 176 Q702 126 638 176" fill="none" stroke="#9b4019" stroke-width="2" stroke-dasharray="5 3"/>
  <path d="M622 176 Q540 126 468 176" fill="none" stroke="#9b4019" stroke-width="2" stroke-dasharray="5 3"/>
  <path d="M452 176 Q370 126 298 176" fill="none" stroke="#9b4019" stroke-width="2" stroke-dasharray="5 3"/>
  <path d="M282 176 Q200 126 128 176" fill="none" stroke="#9b4019" stroke-width="2" stroke-dasharray="5 3"/>
  <text x="276" y="118" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">← Step-by-step value updates carry late credit backward</text>
  <text x="88" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Waiting for the final score blurs which early choice helped; local step updates pass credit back cleanly</text>
"""
    return _frame(
        "Physical Mechanism · Delayed Feedback & Backward Credit",
        caption or "When rewards arrive many steps late, updating each step from the next step's estimate keeps credit sharp.",
        body,
    )


def svg_graph_symmetry_equivariance(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <!-- Left shape (upright triangle) -->
  <rect x="52" y="106" width="190" height="184" rx="6" fill="#fbf8f2" stroke="#dccfba" stroke-width="1.3"/>
  <polygon points="147,138 96,240 198,240" fill="rgba(58,46,38,0.08)" stroke="#211a16" stroke-width="2"/>
  <circle cx="147" cy="138" r="6" fill="#9b4019"/>
  <circle cx="96" cy="240" r="5" fill="#211a16"/>
  <circle cx="198" cy="240" r="5" fill="#211a16"/>
  <text x="80" y="274" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Original shape</text>

  <!-- Arrow: Rotate -->
  <line x1="254" y1="198" x2="322" y2="198" stroke="#9b4019" stroke-width="2"/>
  <polygon points="328,198 318,193 318,203" fill="#9b4019"/>
  <text x="262" y="186" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#9b4019">Rotate</text>

  <!-- Middle shape (rotated 90 deg) -->
  <rect x="336" y="106" width="190" height="184" rx="6" fill="#fbf8f2" stroke="#dccfba" stroke-width="1.3"/>
  <polygon points="484,196 382,145 382,247" fill="rgba(58,46,38,0.08)" stroke="#211a16" stroke-width="2"/>
  <circle cx="484" cy="196" r="6" fill="#9b4019"/>
  <circle cx="382" cy="145" r="5" fill="#211a16"/>
  <circle cx="382" cy="247" r="5" fill="#211a16"/>
  <text x="366" y="274" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Rotated input</text>

  <!-- Arrow: Symmetry-preserving rule -->
  <line x1="538" y1="198" x2="606" y2="198" stroke="#211a16" stroke-width="2"/>
  <polygon points="612,198 602,193 602,203" fill="#211a16"/>
  <text x="544" y="186" font-family="'JetBrains Mono',monospace" font-size="10.5" fill="#211a16">Same rule</text>

  <!-- Right: Identical rotated answer -->
  <rect x="620" y="106" width="208" height="184" rx="6" fill="#3a2e26" stroke="#211a16" stroke-width="1.5"/>
  <text x="642" y="148" font-family="'JetBrains Mono',monospace" font-size="11" fill="#e3b98f">BUILT-IN SYMMETRY</text>
  <text x="642" y="182" font-family="'Inter Tight',sans-serif" font-size="14" fill="#fbf8f2">Answer rotates cleanly</text>
  <text x="642" y="206" font-family="'Inter Tight',sans-serif" font-size="13" fill="#dccfba">No wasted data re-learning</text>
  <text x="642" y="228" font-family="'Inter Tight',sans-serif" font-size="13" fill="#dccfba">every possible orientation</text>
"""
    return _frame(
        "Physical Mechanism · Built-In Symmetry Preserves Structure",
        caption or "Building symmetry directly into the math lets one learned rule work at every angle or ordering without re-training.",
        body,
    )


def svg_circuit_intervention(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <!-- Input -->
  <rect x="54" y="160" width="132" height="68" rx="6" fill="#fbf8f2" stroke="#211a16" stroke-width="1.5"/>
  <text x="74" y="199" font-family="'Inter Tight',sans-serif" font-size="13.5" font-weight="500" fill="#211a16">Input Prompt</text>

  <!-- Top path: True causal pathway -->
  <line x1="186" y1="178" x2="296" y2="136" stroke="#9b4019" stroke-width="2.4"/>
  <rect x="300" y="106" width="248" height="64" rx="6" fill="rgba(155,64,25,0.12)" stroke="#9b4019" stroke-width="1.8"/>
  <text x="318" y="132" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">CAUSAL PATHWAY</text>
  <text x="318" y="154" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#211a16">Swapping this flips the output</text>
  <line x1="548" y1="138" x2="664" y2="178" stroke="#9b4019" stroke-width="2.4"/>

  <!-- Bottom path: Shortcut / bystander -->
  <line x1="186" y1="210" x2="296" y2="252" stroke="#8f7d69" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="300" y="220" width="248" height="64" rx="6" fill="#ece4d5" stroke="#8f7d69" stroke-width="1.4" stroke-dasharray="5 4"/>
  <text x="318" y="246" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">BYSTANDER CORRELATION</text>
  <text x="318" y="268" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Looks active · zero real effect</text>
  <line x1="548" y1="252" x2="664" y2="210" stroke="#8f7d69" stroke-width="1.6" stroke-dasharray="5 4"/>

  <!-- Output -->
  <rect x="668" y="160" width="156" height="68" rx="6" fill="#3a2e26" stroke="#211a16" stroke-width="1.5"/>
  <text x="688" y="199" font-family="'Inter Tight',sans-serif" font-size="13.5" font-weight="500" fill="#fbf8f2">Verified Output</text>
"""
    return _frame(
        "Physical Mechanism · Causal Intervention vs. Bystander Correlation",
        caption or "Only changing an internal step and measuring whether the answer flips separates real causes from coincidence.",
        body,
    )


def svg_market_incentive_equilibrium(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <line x1="76" y1="278" x2="816" y2="278" stroke="#211a16" stroke-width="1.5"/>
  <line x1="76" y1="106" x2="76" y2="278" stroke="#211a16" stroke-width="1.5"/>
  <!-- Proxy score keeps climbing -->
  <path d="M90 264 C240 220 460 156 796 112" fill="none" stroke="#8f7d69" stroke-width="2.2" stroke-dasharray="6 4"/>
  <!-- Real goal climbs then collapses when proxy is gamed -->
  <path d="M90 264 C220 218 350 154 450 152 C560 150 670 206 796 262" fill="none" stroke="#9b4019" stroke-width="2.8"/>
  <line x1="450" y1="112" x2="450" y2="278" stroke="#211a16" stroke-dasharray="4 4"/>
  <circle cx="450" cy="152" r="5.5" fill="#9b4019"/>
  <text x="464" y="132" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">Proxy-gap break point</text>
  <text x="580" y="122" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Short-cut score keeps rising</text>
  <text x="572" y="236" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">Real outcome drops under gaming</text>
  <text x="76" y="304" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Optimization pressure on a stand-in score →</text>
"""
    return _frame(
        "Physical Mechanism · When a Stand-In Score Splits From the Real Goal",
        caption or "Pushing hard on a rough stand-in score works at first, then turns against the real outcome once actors game the gap.",
        body,
    )


def svg_frontier_six_laws_matrix(caption: str = "") -> str:
    boxes = [
        ("Ride With the Wave", "Moving coordinates"),
        ("Average Static Away", "Smooth bump curves"),
        ("Ignore Broken Spikes", "Plain distance fit"),
        ("Pin Physical Walls", "Zero whole-bar shift"),
        ("Brake Before Limits", "Hard safety margin"),
        ("Keep Trackers Honest", "Live doubt self-check"),
    ]
    rects = []
    for idx, (t, sub) in enumerate(boxes):
        col = idx % 3
        row = idx // 3
        x = 40 + col * 272
        y = 82 + row * 116
        is_focus = idx == 3
        fill = "#3a2e26" if is_focus else "#fbf8f2"
        stroke = "#9b4019" if is_focus else "#211a16"
        tcol = "#fbf8f2" if is_focus else "#211a16"
        scol = "#e3b98f" if is_focus else "#54493f"
        rects.append(
            f'<rect x="{x}" y="{y}" width="256" height="96" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
            f'<text x="{x+18}" y="{y+38}" font-family="\'Fraunces\',Georgia,serif" font-size="17" fill="{tcol}">{_esc(t)}</text>'
            f'<text x="{x+18}" y="{y+64}" font-family="\'JetBrains Mono\',monospace" font-size="11.5" fill="{scol}">{_esc(sub)}</text>'
        )
    body = f"""
  <rect x="24" y="68" width="832" height="262" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  {''.join(rects)}
"""
    return _frame(
        "Six Physical Laws · From Sensor Stream to Hard Hardware Safety",
        caption or "Every real-world failure across physics, control, sensing, and AI chips maps back to six hard physical laws.",
        body,
    )


def svg_platform_five_layer_architecture(caption: str = "") -> str:
    layers = [
        ("LAYER 5 · FIVE SHARED PRODUCT SURFACES & HUMAN SIGN-OFF", "Field Map · Problem Advisor · Live Demos · White Papers & Decks · Human Review Gate", "#3a2e26", "#211a16", "#fbf8f2", "#e3b98f"),
        ("LAYER 4 · LIVE BREAK-TEST SANDBOX", "Repeatable Python checks & interactive browser sliders that show the exact failure live", "#fbf8f2", "#211a16", "#211a16", "#54493f"),
        ("LAYER 3 · SIX REUSABLE MODULAR BUILDING BLOCKS", "Moving-Frame · Smooth-Window · Plain-Distance · Hard-Wall · Safety Brake · Doubt Audit", "rgba(155,64,25,0.12)", "#9b4019", "#9b4019", "#211a16"),
        ("LAYER 2 · CANONICAL PLAIN-LANGUAGE MARKDOWN CORPUS", "Standalone conceptual headings · Deep Why? puzzles · Explicit break conditions · Zero jargon", "#fbf8f2", "#211a16", "#211a16", "#54493f"),
        ("LAYER 1 · PINNED EVIDENCE VAULT", "Exact primary source files · Permanent fingerprint hashes · Honest reading scope", "#ece4d5", "#211a16", "#211a16", "#54493f"),
    ]
    rows = []
    for idx, (head, sub, bg, stroke, hcol, scol) in enumerate(layers):
        y = 74 + idx * 52
        rows.append(
            f'<rect x="36" y="{y}" width="808" height="42" rx="6" fill="{bg}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<text x="54" y="{y+17}" font-family="\'JetBrains Mono\',monospace" font-size="10.5" font-weight="500" fill="{hcol}" letter-spacing="0.06em">{_esc(head)}</text>'
            f'<text x="54" y="{y+33}" font-family="\'Inter Tight\',sans-serif" font-size="12.5" fill="{scol}">{_esc(sub)}</text>'
        )
        if idx < len(layers) - 1:
            ay = y + 42
            rows.append(f'<line x1="440" y1="{ay}" x2="440" y2="{ay+10}" stroke="#9b4019" stroke-width="1.8"/>')
    body = f"""
  <rect x="24" y="66" width="832" height="268" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  {''.join(rows)}
"""
    return _frame(
        "Platform System Design · Five-Layer Architecture From Evidence to Safe Hardware",
        caption or "One canonical Markdown core and six reusable physical building blocks power every white paper, deck, and live sandbox.",
        body,
    )


def svg_modular_building_blocks_bus(caption: str = "") -> str:
    blocks = [
        ("Moving", "Frame", "Center waves"),
        ("Smooth", "Window", "Cancel static"),
        ("Plain", "Distance", "Ignore spikes"),
        ("Hard-Wall", "Wrapper", "Pin edges"),
        ("Safety", "Brake", "Trim push"),
        ("Doubt", "Audit", "Keep GPS lock"),
    ]
    b_svg = []
    for i, (t1, t2, s) in enumerate(blocks):
        x = 148 + i * 96
        is_focus = i in (3, 4)
        fill = "#3a2e26" if is_focus else "#fbf8f2"
        stroke = "#9b4019" if is_focus else "#211a16"
        tc = "#e3b98f" if is_focus else "#211a16"
        sc = "#fbf8f2" if is_focus else "#54493f"
        b_svg.append(
            f'<rect x="{x}" y="124" width="88" height="128" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<text x="{x+10}" y="152" font-family="\'JetBrains Mono\',monospace" font-size="10.5" font-weight="500" fill="{tc}">{_esc(t1)}</text>'
            f'<text x="{x+10}" y="167" font-family="\'JetBrains Mono\',monospace" font-size="10.5" font-weight="500" fill="{tc}">{_esc(t2)}</text>'
            f'<text x="{x+10}" y="196" font-family="\'Inter Tight\',sans-serif" font-size="11.5" fill="{sc}">{_esc(s)}</text>'
            f'<circle cx="{x+44}" cy="234" r="4" fill="#9b4019"/>'
        )
        if i < len(blocks) - 1:
            b_svg.append(f'<line x1="{x+88}" y1="188" x2="{x+96}" y2="188" stroke="#9b4019" stroke-width="2"/>')
    body = f"""
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <!-- Left input box -->
  <rect x="38" y="138" width="96" height="102" rx="6" fill="#ece4d5" stroke="#211a16" stroke-width="1.4"/>
  <text x="48" y="168" font-family="'JetBrains Mono',monospace" font-size="10" fill="#54493f">RAW STREAM</text>
  <text x="48" y="188" font-family="'Inter Tight',sans-serif" font-size="12" fill="#211a16">Cooling · Grid</text>
  <text x="48" y="206" font-family="'Inter Tight',sans-serif" font-size="12" fill="#211a16">Drone · Chip</text>
  <line x1="134" y1="188" x2="148" y2="188" stroke="#9b4019" stroke-width="2"/>
  {''.join(b_svg)}
  <line x1="716" y1="188" x2="734" y2="188" stroke="#9b4019" stroke-width="2"/>
  <!-- Right output box -->
  <rect x="734" y="138" width="108" height="102" rx="6" fill="#9b4019" stroke="#211a16" stroke-width="1.5"/>
  <text x="744" y="168" font-family="'JetBrains Mono',monospace" font-size="10" fill="#e3b98f">SAFE OUTPUT</text>
  <text x="744" y="190" font-family="'Inter Tight',sans-serif" font-size="12.5" font-weight="500" fill="#fbf8f2">Wall-locked</text>
  <text x="744" y="208" font-family="'Inter Tight',sans-serif" font-size="12.5" font-weight="500" fill="#fbf8f2">command</text>
  <text x="148" y="294" font-family="'Inter Tight',sans-serif" font-size="12.5" fill="#54493f">Swap any learned model underneath without losing physical wall locks, spike defense, or live doubt checks</text>
"""
    return _frame(
        "Reusable Modular Building Blocks · Composable Physical Safety Bus",
        caption or "Six independent building blocks snap around any learned model so teams never rebuild physical safety from scratch.",
        body,
    )


def svg_field_sota_trajectory_chart(caption: str = "") -> str:
    body = """
  <rect x="24" y="70" width="832" height="256" rx="6" fill="#f4ede1" stroke="#211a16" stroke-width="1.5"/>
  <line x1="76" y1="274" x2="824" y2="274" stroke="#211a16" stroke-width="1.5"/>
  <line x1="76" y1="102" x2="76" y2="274" stroke="#211a16" stroke-width="1.5"/>
  <line x1="76" y1="158" x2="824" y2="158" stroke="#dccfba" stroke-dasharray="3 4"/>
  <line x1="76" y1="216" x2="824" y2="216" stroke="#dccfba" stroke-dasharray="3 4"/>
  <!-- Soft-score curve plateauing -->
  <path d="M90 258 C220 228 360 198 520 194 C640 192 730 194 810 196" fill="none" stroke="#8f7d69" stroke-width="2.2" stroke-dasharray="7 5"/>
  <!-- Hard physical guarantee curve rising steeply -->
  <path d="M90 264 C230 252 380 218 520 156 C640 122 730 116 810 112" fill="none" stroke="#9b4019" stroke-width="3"/>
  <!-- Milestone dots -->
  <circle cx="190" cy="252" r="5" fill="#211a16"/>
  <circle cx="410" cy="200" r="5.5" fill="#9b4019"/>
  <circle cx="620" cy="130" r="6" fill="#9b4019" stroke="#fbf8f2" stroke-width="1.5"/>
  <circle cx="790" cy="113" r="6" fill="#3a2e26" stroke="#9b4019" stroke-width="2"/>
  <text x="150" y="294" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">2020 · Soft scores</text>
  <text x="352" y="294" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">2023 · Fast maps</text>
  <text x="556" y="294" font-family="'JetBrains Mono',monospace" font-size="11" fill="#9b4019">2026 · Hard walls</text>
  <text x="720" y="294" font-family="'JetBrains Mono',monospace" font-size="11" fill="#211a16">2028 · Verified fleet</text>
  <text x="480" y="182" font-family="'JetBrains Mono',monospace" font-size="11" fill="#54493f">Soft-score shortcuts plateau on real hardware</text>
  <text x="410" y="98" font-family="'JetBrains Mono',monospace" font-size="11" font-weight="500" fill="#9b4019">Hard walls + safety brakes + memory-aware chips</text>
"""
    return _frame(
        "State of the Field · 2020–2028 Trajectory Into Physical-World AI",
        caption or "Soft training scores plateau on real hardware; the next wave wins with hard walls, fast maps, and live self-checks.",
        body,
    )


def svg_trends_subtrends_map(caption: str = "") -> str:
    cols = [
        ("1. Hard Walls", ["Built-in edge rules", "Live error bounds", "Millisecond brakes"]),
        ("2. Fast Maps", ["One-pass physics", "8 anchor spots", "Moving-wave frames"]),
        ("3. Clean Sensing", ["Smooth bump wear", "Plain-distance fit", "Live doubt alarm"]),
        ("4. Chip Memory", ["On-chip block reuse", "Split read / write", "Small verified AI"]),
        ("5. Honest Proof", ["Causal path swaps", "Live break tests", "Human sign-off"]),
    ]
    parts = []
    for i, (head, subs) in enumerate(cols):
        x = 34 + i * 164
        parts.append(
            f'<rect x="{x}" y="80" width="154" height="36" rx="6" fill="#3a2e26" stroke="#211a16" stroke-width="1.4"/>'
            f'<text x="{x+10}" y="103" font-family="\'JetBrains Mono\',monospace" font-size="11" font-weight="500" fill="#e3b98f">{_esc(head)}</text>'
        )
        for j, sub in enumerate(subs):
            y = 128 + j * 62
            is_hi = i == 0 and j == 0
            bg = "rgba(155,64,25,0.12)" if is_hi else "#fbf8f2"
            st = "#9b4019" if is_hi else "#211a16"
            parts.append(
                f'<rect x="{x}" y="{y}" width="154" height="50" rx="6" fill="{bg}" stroke="{st}" stroke-width="1.3"/>'
                f'<text x="{x+10}" y="{y+30}" font-family="\'Inter Tight\',sans-serif" font-size="12.5" font-weight="500" fill="#211a16">{_esc(sub)}</text>'
            )
    body = f"""
  <rect x="24" y="68" width="832" height="262" rx="6" fill="#f4ede1" stroke="#dccfba" stroke-width="1.2"/>
  {''.join(parts)}
"""
    return _frame(
        "Conference Landscape · Five Macro Trends and Fifteen Concrete Subtrends",
        caption or "Every major movement in real-world AI maps cleanly onto five macro trends and fifteen verifiable subtrends.",
        body,
    )


DIAGRAM_REGISTRY = {
    "heat_bar_boundary": svg_heat_bar_boundary,
    "moving_wave_frame": svg_moving_wave_frame,
    "smooth_bump_noise": svg_smooth_bump_noise,
    "l1_vs_l2_spikes": svg_l1_vs_l2_spikes,
    "waterbed_brake": svg_waterbed_brake,
    "kalman_doubt_audit": svg_kalman_doubt_audit,
    "deim_anchor_spots": svg_deim_anchor_spots,
    "time_freq_window": svg_time_freq_window,
    "drift_vs_push": svg_drift_vs_push,
    "gpu_roofline_tiling": svg_gpu_roofline_tiling,
    "network_aimd_queue": svg_network_aimd_queue,
    "rl_credit_delay": svg_rl_credit_delay,
    "graph_symmetry_equivariance": svg_graph_symmetry_equivariance,
    "circuit_intervention": svg_circuit_intervention,
    "market_incentive_equilibrium": svg_market_incentive_equilibrium,
    "frontier_six_laws_matrix": svg_frontier_six_laws_matrix,
    "platform_five_layer_architecture": svg_platform_five_layer_architecture,
    "modular_building_blocks_bus": svg_modular_building_blocks_bus,
    "field_sota_trajectory_chart": svg_field_sota_trajectory_chart,
    "trends_subtrends_map": svg_trends_subtrends_map,
}


def pick_diagram_key(rel_path: str, title: str, text: str) -> str:
    """Deterministically match each canonical .md file to its best explanatory SVG diagram."""
    s = f"{rel_path} {title}".lower()
    if "platform-system-design" in s or "modular-blocks" in s:
        return "platform_five_layer_architecture"
    if "field-sota-trends" in s or "subtrends" in s:
        return "field_sota_trajectory_chart"
    if "weighted-residuals" in s or "pinn" in s or "ip-01" in s or "boundary" in s or "heat" in s:
        return "heat_bar_boundary"
    if "svd" in s or "moving wave" in s or "low-rank" in s or "coordinate" in s:
        return "moving_wave_frame"
    if "sindy" in s or "ip-04" in s or "smooth" in s and "noise" in s:
        return "smooth_bump_noise"
    if "sparsity" in s or "compressed-sensing" in s or "spike" in s or "outlier" in s:
        return "l1_vs_l2_spikes"
    if "waterbed" in s or "feedback" in s or "ip-02" in s or "safety" in s and "control" in s or "apmonitor" in s or "pid" in s or "mpc" in s:
        return "waterbed_brake"
    if "kalman" in s or "observability" in s or "ip-03" in s or "tracker" in s or "gps" in s:
        return "kalman_doubt_audit"
    if "reduced-order" in s or "anchor" in s or "fluid" in s or "deim" in s:
        return "deim_anchor_spots"
    if "fourier" in s or "wavelet" in s or "pitch" in s or "multiscale" in s:
        return "time_freq_window"
    if "dmd" in s or "koopman" in s or "drift" in s:
        return "drift_vs_push"
    if any(k in s for k in ("gpu", "flash", "roofline", "kv-cache", "vllm", "paged", "jax", "tpu", "cuda", "mlsys", "dynamo", "moe", "speculative", "disaggregation", "batching", "slm", "quant", "kernel", "memory", "chip", "cmu-11868", "stanford-cs336", "ai-systems", "umar-jamil")):
        return "gpu_roofline_tiling"
    if any(k in s for k in ("cs144", "network", "tcp", "congestion", "router", "packet", "queue", "link", "internet")):
        return "network_aimd_queue"
    if any(k in s for k in ("rl", "reinforcement", "powell", "sequential", "mdp", "bellman", "reward", "bandit", "grpo", "ppo", "dpo", "self-improving", "cs329a", "deepmind", "berkeley-cs285", "aa203")):
        return "rl_credit_delay"
    if any(k in s for k in ("geometric", "ammi", "topology", "symmetry", "manifold", "gravity", "lmu", "physics", "equivarian", "graph")):
        return "graph_symmetry_equivariance"
    if any(k in s for k in ("mechanistic", "interpretability", "circuit", "sae", "probe", "steering", "unlearning", "induction", "grokking", "patching")):
        return "circuit_intervention"
    if any(k in s for k in ("game-theory", "finance", "market", "auction", "incentive", "mechanism-design", "pricing", "hedge", "portfolio")):
        return "market_incentive_equilibrium"
    return "frontier_six_laws_matrix"


def render_diagram_for_md(rel_path: str, title: str, text: str, caption: str = "") -> str:
    key = pick_diagram_key(rel_path, title, text)
    return DIAGRAM_REGISTRY[key](caption=caption)
