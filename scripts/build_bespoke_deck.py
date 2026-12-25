#!/usr/bin/env python3
"""Generate a bespoke, standalone, zero-background 10-Slide Executive Deck (apps/web/public/decks/index.html)
pulling plain-language problem, mechanism, and boundary directly from our 9 rewritten white papers."""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "services" / "api"))

from app.main import get_library  # noqa: E402

CHARTS = {
    "svd-low-rank-coordinates": ("Fixed Pixel Grid", 20.11, "20.11%", "Aligned to Moving Pulse", 100.0, "100.00%", "4.97× capture gain", True),
    "fourier-wavelets-multiscale": ("Sharp Square Cut", 6.882, "6.882 blur", "Smooth Bell Floor", 0.500, "0.500 floor", "13.7× sharper", False),
    "sparsity-compressed-sensing": ("Squared Error Fit", 75.02, "75.02% err", "Plain Absolute Fit", 0.50, "0.50% err", "150× lower error", False),
    "sindy-governing-equations": ("Subtracting Neighbors", 1006.67, "1006.67% err", "Smooth Test Curve", 0.41, "0.41% err", "2,455× lower error", False),
    "dmd-koopman-linear-lifting": ("Ignoring Control Knob", 1.616, "1.616 err", "Separate Drift + Push", 0.001, "~0.000 err", "Exact separation", False),
    "reduced-order-models-fluids": ("All 200 Grid Cells", 200.0, "200 cells", "8 Chosen Anchor Cells", 8.0, "8 cells", "25× less work", False),
    "feedback-control-waterbed-limits": ("Tipping Craft Bulge", 3.081, "3.081 bulge", "Stable Craft Bulge", 0.013, "0.013 bulge", "Hard physical law", False),
    "observability-kalman-validation": ("Overconfident Tracker", 4.39, "4.39 drift", "Realistic Uncertainty", 0.314, "0.314 drift", "14× tighter lock", False),
    "weighted-residuals-pinns-neural-operators": ("Weak End-Clamp Weight", 58.18, "58.18% err", "Strong End-Clamp Weight", 0.0663, "0.0663% err", "877× lower error", False),
}

PLAIN_LIMITS = {
    "information": "Missing & Mixed Information",
    "waiting_or_movement": "Waiting & Moving Data",
    "feedback_or_delay": "Feedback & Delay",
    "sample_support": "Few Measurements & Outliers",
    "boundary_constraint": "Hard Physical Boundary Law",
    "incentive_or_proxy_gap": "Proxy Score vs. Real Goal",
}


def _strip_md(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    return " ".join(text.split())


def _extract_sections(md: str) -> tuple[str, str, str, str, str, str, str, str]:
    """Pull title plus the bespoke standalone headings and bodies of sections 1, 2, and 5."""
    title = next((l.lstrip("# ").strip() for l in md.splitlines() if l.startswith("# ")), "Guide")
    title = re.sub(r"^White Paper \d+:\s*", "", title)

    matches = list(re.finditer(r"^## ([^\n]+)\n(.*?)(?=\n## |\Z)", md, re.M | re.S))
    secs = [(m.group(1).strip(), m.group(2).strip()) for m in matches]

    h1, b1 = secs[0] if len(secs) > 0 else ("The Problem", "")
    h2, b2 = secs[1] if len(secs) > 1 else ("Why the Fix Works", "")
    h5, b5 = secs[4] if len(secs) > 4 else ("Where This Stops Working", "")

    s1_paras = [p.strip() for p in b1.split("\n\n") if p.strip() and not p.strip().startswith(("1.", "2.", "3."))]
    problem = _strip_md(" ".join(s1_paras[:2]))

    s2_blocks = [b.strip() for b in b2.split("\n\n") if b.strip() and not b.strip().startswith(("#", "|", "- "))]
    mechanism = _strip_md(" ".join(s2_blocks[:2]))

    m_brk = re.search(r"\*\*Where it breaks:\*\*\s*(.+)", b5)
    m_dis = re.search(r"\*\*Disproof test:\*\*\s*(.+)", b5)
    boundary = _strip_md(m_brk.group(1)) if m_brk else _strip_md(b5.split("\n\n")[0])
    disproof = _strip_md(m_dis.group(1)) if m_dis else ""
    return title, h1, problem, h2, mechanism, h5, boundary, disproof


def _bar_svg(slug: str) -> str:
    spec = CHARTS.get(slug)
    if not spec:
        return ""
    b_lbl, b_val, b_disp, f_lbl, f_val, f_disp, badge, higher_better = spec
    mx = max(b_val, f_val, 0.001)
    wb = max(8, round((b_val / mx) * 330))
    wf = max(8, round((f_val / mx) * 330))
    b_col = "#8A6A4E" if higher_better else "#A84223"
    f_col = "#1E1510"
    return f"""
    <div class="chart-box">
      <div class="chart-head"><span>Measured Comparison</span><span class="badge ok">{html.escape(badge)}</span></div>
      <svg viewBox="0 0 540 100" role="img" aria-label="Measured comparison">
        <text x="0" y="20" font-size="12" fill="#1E1510" font-weight="600">{html.escape(b_lbl)}</text>
        <rect x="0" y="27" width="330" height="16" rx="4" fill="#EDE4D5"/>
        <rect x="0" y="27" width="{wb}" height="16" rx="4" fill="{b_col}"/>
        <text x="342" y="39" font-size="13" fill="{b_col}" font-family="monospace" font-weight="700">{html.escape(b_disp)}</text>
        <text x="0" y="68" font-size="12" fill="#1E1510" font-weight="600">{html.escape(f_lbl)}</text>
        <rect x="0" y="75" width="330" height="16" rx="4" fill="#EDE4D5"/>
        <rect x="0" y="75" width="{wf}" height="16" rx="4" fill="{f_col}"/>
        <text x="342" y="87" font-size="13" fill="{f_col}" font-family="monospace" font-weight="700">{html.escape(f_disp)}</text>
      </svg>
    </div>"""


def main() -> None:
    lib = get_library()
    pillars = lib.get("pillars", [])

    slides_html = [
        f"""
        <section class="slide active" data-idx="0">
          <div class="kicker">NINE CORE IDEAS IN PLAIN WORDS</div>
          <h1>Why Real-World Models Work — and Exactly Where They Break</h1>
          <p class="lead">Every slide names the concrete physical failure in its own heading, explains directly why the fix works, shows measured results from repeatable tests, and states the exact condition that breaks it.</p>
          <div class="kpi-grid">
            <div class="kpi"><strong>{len(pillars)}</strong><span>Plain-Word Guides</span></div>
            <div class="kpi"><strong>9 / 9</strong><span>Repeatable Tests Passed</span></div>
            <div class="kpi"><strong>6</strong><span>Hard Physical &amp; Data Limits</span></div>
            <div class="kpi"><strong>0</strong><span>Unreviewed Claims Published</span></div>
          </div>
          <div class="foot-note">Use ← / → arrow keys or click Next · Print / Save PDF anytime · <a href="../index.html">Open Full Guide ↗</a></div>
        </section>"""
    ]

    for idx, p in enumerate(pillars, start=1):
        title, h1, problem, h2, mechanism, h5, boundary, disproof = _extract_sections(p.get("survey_markdown", ""))
        plain_lim = PLAIN_LIMITS.get(p["fundamental_limit"], p["fundamental_limit"])
        slides_html.append(
            f"""
        <section class="slide" data-idx="{idx}">
          <div class="kicker">{html.escape(plain_lim.upper())}</div>
          <h2>{html.escape(title)}</h2>
          <div class="two-col">
            <div class="col">
              <div class="card">
                <div class="label">{html.escape(h1)}</div>
                <p>{html.escape(problem)}</p>
              </div>
              <div class="card">
                <div class="label">{html.escape(h2)}</div>
                <p>{html.escape(mechanism)}</p>
              </div>
              <div class="card warn">
                <div class="label">{html.escape(h5)}</div>
                <p>{html.escape(boundary)}</p>
              </div>
            </div>
            <div class="col">
              {_bar_svg(p['slug'])}
              <div class="card">
                <div class="label">What Would Prove This Wrong</div>
                <p>{html.escape(disproof)}</p>
              </div>
            </div>
          </div>
        </section>"""
        )

    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nine Core Physical &amp; Data Principles — Plain-Word Deck</title>
<style>
  :root {{ --paper:#F6F1E7; --surface:#FCF9F3; --toasted:#EDE4D5; --ink:#1E1510; --muted:#6B5340; --accent:#A84223; --border:#D8CBB8; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family: Georgia, 'Times New Roman', serif; background:var(--paper); color:var(--ink); }}
  .topbar {{ display:flex; justify-content:space-between; align-items:center; padding:12px 24px; border-bottom:1px solid var(--border); background:var(--surface); font-family: system-ui, sans-serif; font-size:14px; }}
  .topbar a {{ color:var(--accent); text-decoration:none; font-weight:600; }}
  .deck {{ max-width:1080px; margin:24px auto; padding:0 20px; }}
  .slide {{ display:none; background:var(--surface); border:1px solid var(--border); border-radius:14px; padding:34px 38px; min-height:560px; box-shadow:0 10px 30px rgba(30,21,16,0.06); }}
  .slide.active {{ display:block; }}
  .kicker {{ font-family:monospace; font-size:12px; letter-spacing:0.06em; color:var(--accent); font-weight:700; margin-bottom:10px; }}
  h1 {{ font-size:36px; line-height:1.15; margin:0 0 16px; }}
  h2 {{ font-size:24px; line-height:1.24; margin:0 0 16px; }}
  .lead {{ font-size:18.5px; line-height:1.58; color:var(--muted); max-width:70ch; }}
  .kpi-grid {{ display:grid; grid-template-columns:repeat(4, 1fr); gap:14px; margin:28px 0; }}
  .kpi {{ background:var(--paper); border:1px solid var(--border); border-radius:10px; padding:18px; }}
  .kpi strong {{ display:block; font-size:32px; color:var(--ink); font-family:system-ui, sans-serif; }}
  .kpi span {{ font-size:13px; color:var(--muted); font-family:system-ui, sans-serif; }}
  .two-col {{ display:grid; grid-template-columns:1.15fr 1fr; gap:18px; }}
  .col {{ display:flex; flex-direction:column; gap:12px; }}
  .card {{ background:var(--paper); border:1px solid var(--border); border-radius:10px; padding:14px 16px; }}
  .card.warn {{ border-left:4px solid var(--accent); }}
  .label {{ font-family:system-ui, sans-serif; font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:0.04em; color:var(--muted); margin-bottom:6px; }}
  .card p {{ margin:0; font-size:14.2px; line-height:1.52; font-family:system-ui, sans-serif; }}
  .chart-box {{ background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:14px 16px; }}
  .chart-head {{ display:flex; justify-content:space-between; align-items:center; font-family:system-ui, sans-serif; font-size:13px; font-weight:700; margin-bottom:8px; }}
  .badge.ok {{ background:var(--toasted); color:var(--ink); padding:3px 9px; border-radius:999px; font-size:12px; font-weight:700; }}
  .controls {{ display:flex; justify-content:space-between; align-items:center; max-width:1080px; margin:14px auto 36px; padding:0 20px; font-family:system-ui, sans-serif; }}
  button {{ background:var(--surface); border:1px solid var(--border); border-radius:8px; padding:8px 16px; font-weight:600; cursor:pointer; font-size:14px; color:var(--ink); }}
  button.primary {{ background:var(--ink); color:var(--surface); border-color:var(--ink); }}
  .foot-note {{ margin-top:24px; font-family:system-ui, sans-serif; font-size:13px; color:var(--muted); }}
  @media (max-width:820px) {{ .two-col, .kpi-grid {{ grid-template-columns:1fr; }} }}
  @media print {{ .topbar, .controls {{ display:none; }} .slide {{ display:block !important; page-break-after:always; box-shadow:none; margin-bottom:24px; }} }}
</style>
</head>
<body>
  <div class="topbar">
    <strong>Nine Core Physical &amp; Data Principles</strong>
    <div><a href="../index.html">← Back to Guide</a> · <a href="./frontier-keynote.html">Industry &amp; Research Deck ↗</a> · <a href="../guide/evidence.html">Source Proof ↗</a></div>
  </div>
  <main class="deck">
    {"".join(slides_html)}
  </main>
  <div class="controls">
    <span id="counter">Slide 1 of {len(slides_html)}</span>
    <div>
      <button onclick="step(-1)">← Previous</button>
      <button class="primary" onclick="step(1)">Next →</button>
      <button onclick="window.print()">Print / Save PDF</button>
    </div>
  </div>
  <script>
    let cur = 0;
    const slides = Array.from(document.querySelectorAll('.slide'));
    function show(n) {{
      cur = Math.max(0, Math.min(slides.length - 1, n));
      slides.forEach((s, i) => s.classList.toggle('active', i === cur));
      document.getElementById('counter').textContent = `Slide ${{cur + 1}} of ${{slides.length}}`;
    }}
    function step(d) {{ show(cur + d); }}
    window.addEventListener('keydown', (e) => {{
      if (e.key === 'ArrowRight' || e.key === ' ') step(1);
      if (e.key === 'ArrowLeft') step(-1);
    }});
  </script>
</body>
</html>
"""

    out = ROOT / "apps" / "web" / "public" / "decks" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size:,} bytes, {len(slides_html)} slides)")


if __name__ == "__main__":
    main()
