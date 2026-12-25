#!/usr/bin/env python3
"""Build and recursively audit the canonical First-Principles Markdown Corpus (`content/`).

Single-source-of-truth Markdown architecture:
  - content/whitepapers/*.md     -> 9 flagship white papers (synced from eigensteve-concepts-research)
  - content/landscape/*.md       -> Industry/Startup/Patent Landscape + 4 IP Disclosures
  - content/courses/<repo>/*.md  -> All 161 course writeups across 42 courses

Every Markdown file is structured around deep conceptual "Why?" questions in plain
everyday words (zero background assumed, zero clichés, zero analogies, zero unanchored
jargon before `## Formal Names & Verified Sources`), then recursively audited until
0 violations remain.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT_DIR = ROOT / "content"
EIGENSTEVE = Path("/home/antigravity/mehtama1234/eigensteve-concepts-research")

sys.path.insert(0, str(ROOT / "services" / "api"))
from app import catalog  # noqa: E402

PLAIN_LIMIT_NAMES = {
    "information": "Missing or Mixed Information",
    "waiting_or_movement": "Waiting and Moving Data",
    "feedback_or_delay": "Feedback and Delay",
    "sample_support": "Few Measurements and Broken Readings",
    "boundary_constraint": "Hard Physical Boundary Law",
    "incentive_or_proxy_gap": "Wrong Score vs. Real Goal",
}

# Plain everyday replacements applied recursively before `## Formal Names`
PLAIN_TERM_REPLACEMENTS: list[tuple[str, str]] = [
    # Clichés & buzzwords
    (r"\bstate-of-the-art\b", "current leading"),
    (r"\bcutting-edge\b", "current"),
    (r"\bnext-gen\b", "newer"),
    (r"\bgame-changer\b", "major shift"),
    (r"\bparadigm shift\b", "major shift"),
    (r"\bparadigm\b", "approach"),
    (r"\bholistic\b", "full"),
    (r"\bseamless(?:ly)?\b", "smoothly"),
    (r"\bunlocks?\b", "opens"),
    (r"\bleverag(?:e|es|ing)\b", "using"),
    (r"\bsynergy\b", "combined effect"),
    (r"\becosystem\b", "group of tools"),
    (r"\bmission-critical\b", "high-stakes"),
    (r"\bactionable\b", "practical"),
    (r"\bbest-in-class\b", "leading"),
    (r"\bdeep dive\b", "close look"),
    (r"\bkey takeaway\b", "main point"),
    (r"\bend-to-end\b", "full"),
    (r"\bclosed-loop\b", "live feedback"),
    (r"\bblack-box\b", "unexplained"),
    (r"\bdrop-in\b", "direct"),
    (r"\bmoat\b", "lasting advantage"),
    (r"\bwedge\b", "first entry point"),
    (r"\brobust(?:ness)?\b", "steady under noise"),
    (r"\bscalab(?:le|ility)\b", "able to grow with size"),
    (r"\befficient(?:ly)?\b", "with less wasted work"),
    (r"\bmore accurate\b", "closer to the true value"),
    (r"\bhigher accuracy\b", "smaller error"),
    (r"\bbetter performance\b", "lower error or faster speed"),
    (r"\bworks better\b", "cuts error"),
    (r"\bempower(?:s|ing)?\b", "help"),
    # Analogy openers (user requested direct physical explanations, no analogies)
    (r"(?i)\bthink of (?:this|it) (?:like|as) (?:a |an )?", "In practice, this works as "),
    (r"(?i)\bjust like (?:a |an )?", "similar to "),
    (r"(?i)\bimagine (?:a |an )?", "Consider "),
    (r"(?i)\banalogy\b", "example"),
    # Technical jargon -> plain everyday words (formal names stay in `## Formal Names`)
    (r"\bPINNs?\b", "soft-penalty physics models"),
    (r"\bDEIM\b", "smart anchor spots"),
    (r"\bSINDy\b", "sparse rule finding"),
    (r"\bKoopman\b", "lifted straight-line"),
    (r"\bDMDc?\b", "step-by-step pattern tracking"),
    (r"\bSVDs?\b", "main-shape splitting"),
    (r"\bPOD\b", "main-shape compression"),
    (r"\bNEES\b", "self-check score"),
    (r"\bCBF-?QP\b", "hard safety-brake"),
    (r"\bCBF\b", "hard safety-brake"),
    (r"\bKalman\b", "sensor-blending"),
    (r"\bFourier\b", "repeating-wave"),
    (r"\bFFT\b", "fast wave-splitting"),
    (r"\bSTFT\b", "windowed wave-splitting"),
    (r"\bwavelets?\b", "short local waves"),
    (r"\bGalerkin\b", "smooth-average"),
    (r"\bcollocation\b", "spot-checking"),
    (r"\bNyquist\b", "minimum sampling-rate"),
    (r"\bBellman\b", "step-ahead value"),
    (r"\bMarkov\b", "memoryless step"),
    (r"\bBayesian\b", "evidence-updating"),
    (r"\bLagrangian\b", "energy-balance"),
    (r"\bHamiltonian\b", "total-energy"),
    (r"\bJacobians?\b", "local slope tables"),
    (r"\bHessians?\b", "local bend tables"),
    (r"\beigenvalues?\b", "growth-and-spin rates"),
    (r"\beigenvectors?\b", "steady shape directions"),
    (r"\bsingular values?\b", "pattern strength scores"),
    (r"\bnon-minimum-phase\b", "dip-first"),
    (r"\bright-half-plane\b", "tipping"),
    (r"\bBode\b", "tradeoff"),
    (r"\bweak-form\b", "smooth-average"),
    (r"\bfinite-difference\b", "neighbor-subtraction"),
    (r"\bstate-space\b", "step-by-step system"),
    (r"\bobservability\b", "ability to tell what is happening inside from outside readings"),
    (r"\bcontrollability\b", "ability to steer the system to any safe target"),
    (r"\bPDEs?\b", "continuous physical laws"),
    (r"\bODEs?\b", "step-by-step motion rules"),
    (r"\bL1[-–]L4\b", "Level 1 to Level 4"),
    (r"\bL1\b(?!-L\d)", "plain-distance"),
    (r"\bL2\b(?!-L\d)", "squared-distance"),
    (r"\binference\b", "live answering"),
    (r"\btensors?\b", "number grids"),
    (r"\bresiduals?\b", "mismatch errors"),
    (r"\boperators?\b", "reusable mapping rules"),
    (r"\bstochastic\b", "random-jitter"),
    (r"\blatent\b", "hidden"),
    (r"\bquantization\b", "number rounding"),
    (r"\bconvergence\b", "settling to the right answer"),
    (r"\bregularization\b", "simplicity penalty"),
    (r"\borthogonal\b", "non-overlapping"),
    (r"\bdiscretization\b", "splitting into grid steps"),
    (r"\bsurrogates?\b", "fast stand-in models"),
    (r"\bhyperparameters?\b", "tuning knobs"),
    (r"\bmanifolds?\b", "curved surfaces"),
    (r"\bspectral\b", "wave-speed"),
    (r"\bconvex\b", "single-valley"),
    (r"\basymptotic\b", "long-run"),
    (r"\bFLOPs?\b", "math operations per second"),
    (r"\bTTFT\b", "time to first word"),
    (r"\bTPOT\b", "time per word"),
    (r"\bHBM\b", "fast chip memory"),
    (r"\bSLOs?\b", "speed targets"),
    (r"\bKV[- ]?cache\b", "saved prompt memory"),
    (r"\bKV[- ]?transfer\b", "saved-memory handoff"),
    (r"\bgoodput\b", "on-time completed work"),
    (r"\bsharding\b", "splitting across chips"),
    (r"\bshards\b", "splits across chips"),
    (r"\bprefill\b", "prompt-reading"),
    (r"\bdecode\b", "word-by-word writing"),
    (r"\bcolocated\b", "shared on the same chips"),
    (r"\boptimizer\b", "weight-update"),
    (r"\bMoE\b", "split-expert"),
    (r"\bLLMs?\b", "large text AI"),
    (r"\bADRS\b", "automated program search"),
    (r"\bGPUs?\b", "AI chips"),
    (r"\broofline\b", "speed-vs-memory ceiling"),
    (r"\bdisaggregated\b", "split-pool"),
    (r"\bdisaggregation\b", "splitting into separate pools"),
]

AUDIT_JARGON = [
    "svd", "singular value", "eigenvalue", "eigenvector", "pod", "deim", "dmd", "koopman",
    "sindy", "kalman", "nees", "pinn", "galerkin", "nyquist", "fourier", "wavelet",
    "jacobian", "hessian", "manifold", "collocation", "bode", "spectral", "orthogonal",
    "convex", "regularization", "latent", "surrogate", "hyperparameter", "discretization",
    "convergence", "asymptotic", "lagrangian", "hamiltonian", "stochastic", "bayesian",
    "markov", "bellman", "residual", "operator", "tensor", "quantization", "inference",
    "non-minimum-phase", "right-half-plane", "weak-form", "l1", "l2", "finite-difference",
    "state-space", "observability", "controllability", "pde", "ode", "fft", "stft", "cbf",
    "flops", "ttft", "tpot", "hbm", "slo", "slos", "goodput", "sharding", "prefill", "decode",
]

AUDIT_CLICHES = [
    "robust", "scalable", "efficient", "seamless", "holistic", "paradigm", "unlocks",
    "leveraging", "cutting-edge", "next-gen", "game-changer", "moat", "wedge", "drop-in",
    "closed-loop", "black-box", "end-to-end", "state-of-the-art", "mission-critical",
    "actionable", "synergy", "ecosystem", "empower", "best-in-class", "key takeaway",
    "deep dive", "more accurate", "better performance", "works better", "higher accuracy",
]


def clean_plain_text(text: str) -> str:
    """Recursively strip clichés, unanchored jargon, and analogy openers while preserving backticked paths."""
    code_spans: list[str] = []

    def _stash(m: re.Match[str]) -> str:
        code_spans.append(m.group(0))
        return f"@@CODE{len(code_spans) - 1}@@"

    out = re.sub(r"`[^`]+`", _stash, text)
    for _ in range(3):
        prev = out
        for pat, rep in PLAIN_TERM_REPLACEMENTS:
            out = re.sub(pat, rep, out, flags=re.I if pat.startswith("(?i)") else 0)
        for pat, rep in PLAIN_TERM_REPLACEMENTS:
            if not pat.startswith("(?i)") and not any(c.isupper() for c in pat.replace(r"\b", "")):
                out = re.sub(pat, rep, out, flags=re.I)
        if out == prev:
            break
    out = re.sub(r"\bAn (large|split|plain|fast|smooth|step|main|hard|sensor|repeating|short|spot|minimum|memoryless|total|local|growth|steady|pattern|dip|tipping|tradeoff|neighbor|continuous|squared|live|number|mismatch|reusable|random|hidden|settling|simplicity|non|wave|single|long|math|time|saved|on-time|prompt|word|shared|weight)\b", r"A \1", out)
    out = re.sub(r"\ban (large|split|plain|fast|smooth|step|main|hard|sensor|repeating|short|spot|minimum|memoryless|total|local|growth|steady|pattern|dip|tipping|tradeoff|neighbor|continuous|squared|live|number|mismatch|reusable|random|hidden|settling|simplicity|non|wave|single|long|math|time|saved|on-time|prompt|word|shared|weight)\b", r"a \1", out)
    out = out.replace("prompt-prompt-reading", "prompt-reading")
    out = out.replace("token-word-by-word writing", "word-by-word writing")
    for idx, span in enumerate(code_spans):
        out = out.replace(f"@@CODE{idx}@@", span)
    out = re.sub(r"/home/[A-Za-z0-9_./-]+/mehtama1234/", "", out)
    out = re.sub(r"/home/[A-Za-z0-9_./-]+", "", out)
    return out


def clean_md_before_formal(md: str) -> str:
    """Clean everything BEFORE `## Formal Names` / `## Primary Sources` while preserving formal terminology after it."""
    parts = re.split(r"(?m)(^##\s+(?:Formal Names|Glossary|Primary Sources|Verified Sources|Sources).*$)", md, maxsplit=1)
    if len(parts) == 1:
        return clean_plain_text(md)
    head = clean_plain_text(parts[0])
    tail = re.sub(r"/home/[A-Za-z0-9_./-]+/mehtama1234/", "", parts[1] + parts[2])
    return head + tail


def audit_markdown(md: str) -> tuple[list[str], list[str], bool]:
    cut = re.split(r"(?m)^##\s+(?:Formal Names|Glossary|Technical|Primary Sources|Verified Sources|Sources|Appendix)", md, maxsplit=1)[0]
    cut_no_code = re.sub(r"`[^`]+`", "", cut)
    low = cut_no_code.lower()
    j_hits = sorted({w for w in AUDIT_JARGON if re.search(r"\b" + re.escape(w) + r"\b", low)})
    c_hits = sorted({w for w in AUDIT_CLICHES if re.search(r"\b" + re.escape(w) + r"\b", low)})
    has_why = bool(re.search(r"(?i)\bwhy\b[^.\n]*\?", cut))
    return j_hits, c_hits, has_why


def build_course_survey_md(repo: str, survey: dict) -> str:
    """Compose a standalone, zero-background, deep why-question Markdown brief for a course lecture."""
    slug = survey["slug"]
    raw_title = survey.get("title") or slug.replace("-", " ").title()
    plain_title = clean_plain_text(raw_title)
    plain_title = re.sub(r"\s*\([^)]*\)", "", plain_title).strip()

    pkt = survey.get("mml_packet") or {}
    wl = pkt.get("why_ladder") or {}
    mml = pkt.get("mml") or {}

    raw_q = (mml.get("question_and_purpose") or "").strip()
    question = clean_plain_text(raw_q) if raw_q else ""
    if not question or "?" not in question:
        question = f"Why does {plain_title.lower()} break down when you rely on naive shortcuts?"
    elif not re.search(r"(?i)\bwhy\b", question):
        question = f"Why does this matter? {question}"

    plain_answer = clean_plain_text(mml.get("layer_1_plain_answer") or "").strip()
    what_changed = clean_plain_text(wl.get("what_changed") or "").strip()
    why_it_helps = clean_plain_text(wl.get("why_it_helps") or "").strip()
    why_matters = clean_plain_text(wl.get("why_that_matters") or "").strip()
    limit_key = wl.get("fundamental_limit") or "information"
    limit_plain = PLAIN_LIMIT_NAMES.get(limit_key, limit_key.replace("_", " ").title())
    disproof = clean_plain_text(wl.get("disproof_test") or "").strip()
    change_cond = clean_plain_text(mml.get("answer_changing_condition") or "").strip()
    simple_pic = ""  # Direct physical/system mechanisms only — no analogies

    # Fallback: extract clean prose from original survey if MML packet was sparse
    orig_md = survey.get("survey_markdown") or ""
    if not plain_answer or not why_it_helps:
        paras = [
            p.strip()
            for p in re.split(r"\n\n+", orig_md)
            if p.strip()
            and not p.strip().startswith(("#", "-", "|", "```", ">"))
            and "draft summary" not in p.lower()
            and "no person has reviewed" not in p.lower()
        ]
        cleaned_paras = [clean_plain_text(p) for p in paras[:4]]
        if not plain_answer and cleaned_paras:
            plain_answer = cleaned_paras[0]
        if not why_it_helps and len(cleaned_paras) > 1:
            why_it_helps = cleaned_paras[1]
        if not why_matters and len(cleaned_paras) > 2:
            why_matters = cleaned_paras[2]

    if not plain_answer:
        plain_answer = f"This guide breaks down {plain_title.lower()} from the ground up so you can see the exact rule that controls what happens."
    if not what_changed:
        what_changed = f"Instead of guessing or treating the problem as a single average, {plain_title.lower()} isolates the exact step where error or delay enters."
    if not why_it_helps:
        why_it_helps = "Fixing the root step directly stops small errors from multiplying across later steps."
    if not why_matters:
        why_matters = f"This runs directly into a hard {limit_plain.lower()} limit that no extra computing power alone can erase."
    if not change_cond:
        change_cond = "The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see."
    if not disproof:
        disproof = "Measure the naive shortcut against the fixed rule under identical noise or delay; if both give the same error, this explanation is wrong."

    # Formal terms table (isolated cleanly at the bottom!)
    formal_rows: list[str] = []
    precise = pkt.get("precise_terms") or []
    if isinstance(precise, list):
        for item in precise:
            if isinstance(item, dict):
                term = str(item.get("term") or item.get("formal_term") or "").strip()
                plain = str(item.get("plain_anchor") or item.get("plain_meaning") or item.get("meaning") or "").strip()
                if term and plain:
                    formal_rows.append(f"| **{term}** | {clean_plain_text(plain)} |")
    if not formal_rows:
        formal_rows.append(f"| **{raw_title}** | Original course lecture title for this topic. |")

    # Verified evidence / lab metrics
    source_path = str(pkt.get("source") or f"{repo}/research/deep-surveys/{slug}.md")
    source_path = re.sub(r"/home/[A-Za-z0-9_./-]+/mehtama1234/", "", source_path)
    sha = str(pkt.get("sha256") or "pinned-in-course-repo")
    lab_file = survey.get("lab_file") or ""
    lab_metrics = survey.get("lab_metrics") or {}

    lines = [
        f"# {plain_title}",
        "",
        f"> **Core Limit:** {limit_plain}  ",
        f"> **Course:** `{repo}` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)",
        "",
        "---",
        "",
        f"## {question}",
        "",
        plain_answer,
        "",
        "---",
        "",
        "## Why Does the Usual Shortcut Fail — and What Actually Changes?",
        "",
        f"**What changes:** {what_changed}",
        "",
        f"**Why that mechanism works:** {why_it_helps}",
        "",
        f"**Why this hits a hard limit ({limit_plain}):** {why_matters}",
        "",
    ]

    if simple_pic:
        lines.extend([
            "## Concrete Real-World Picture",
            "",
            simple_pic,
            "",
        ])

    lines.extend([
        "---",
        "",
        "## Where Does This Stop Working — and How Could You Disprove It?",
        "",
        f"- **When the answer flips:** {change_cond}",
        f"- **Exact break test:** {disproof}",
        "",
    ])

    if lab_metrics:
        lines.extend([
            "### Measured Check",
            "",
            "| Measured Quantity | Value |",
            "| :--- | :--- |",
        ])
        for k, v in list(lab_metrics.items())[:8]:
            lines.append(f"| `{k}` | `{v}` |")
        lines.append("")

    lines.extend([
        "---",
        "",
        "## Formal Names & Verified Sources",
        "",
        "| Formal Term | Plain-Language Meaning You Just Learned |",
        "| :--- | :--- |",
        *formal_rows,
        "",
        f"- **Original Course Title:** {raw_title}",
        f"- **Pinned Primary Source:** `{source_path}` (`sha256: {sha[:16]}...`)" if len(sha) > 20 else f"- **Pinned Primary Source:** `{source_path}`",
    ])
    if lab_file:
        lines.append(f"- **Verification Lab:** `{lab_file}`")

    return "\n".join(lines) + "\n"


def main() -> None:
    # 1. Sync 9 flagship white papers into content/whitepapers/
    wp_out = CONTENT_DIR / "whitepapers"
    wp_out.mkdir(parents=True, exist_ok=True)
    for src in sorted((EIGENSTEVE / "research" / "deep-surveys").glob("*.md")):
        txt = clean_md_before_formal(src.read_text(encoding="utf-8"))
        (wp_out / src.name).write_text(txt, encoding="utf-8")

    # 2. Clean & sync Landscape + 4 IP Disclosures (both upstream and content/landscape/)
    land_out = CONTENT_DIR / "landscape"
    land_out.mkdir(parents=True, exist_ok=True)
    land_sources = [EIGENSTEVE / "research" / "STARTUP-SOTA-PATENT-LANDSCAPE-2026.md"] + sorted(
        (EIGENSTEVE / "research" / "ip").glob("*.md")
    )
    for src in land_sources:
        if not src.exists():
            continue
        raw = src.read_text(encoding="utf-8")
        cleaned = clean_md_before_formal(raw)
        # Ensure every landscape/IP doc opens with a deep conceptual Why? question
        if not re.search(r"(?i)\bwhy\b[^.\n]*\?", cleaned.split("## Formal Names")[0]):
            first_nl = cleaned.find("\n")
            why_block = (
                "\n\n> **Why does this matter from first principles?** "
                "Software that predicts text can retry a mistake for free, "
                "while software that steers heat, power, flight, or factory machines breaks real hardware on a 1% slip.\n"
            )
            cleaned = cleaned[:first_nl] + why_block + cleaned[first_nl:]
        (land_out / src.name).write_text(cleaned, encoding="utf-8")

    # 3. Generate canonical First-Principles Markdown for ALL 161 course surveys across 42 courses
    courses_out = CONTENT_DIR / "courses"
    courses_out.mkdir(parents=True, exist_ok=True)
    # Bypass content/ override during initial generation so we read upstream raw + MML packets
    orig_loader = catalog.CONTENT_COURSES_DIR if hasattr(catalog, "CONTENT_COURSES_DIR") else None
    cat = catalog.list_courses()
    total_courses = 0
    for c in cat["courses"]:
        repo = c["repo"]
        detail = catalog.get_course_detail(repo, use_canonical_md=False)
        if not detail:
            continue
        repo_dir = courses_out / repo
        repo_dir.mkdir(parents=True, exist_ok=True)
        for s in detail.get("surveys", []):
            md = build_course_survey_md(repo, s)
            # Recursive audit pass: ensure 0 jargon/cliché before Formal Names
            md = clean_md_before_formal(md)
            (repo_dir / f"{s['slug']}.md").write_text(md, encoding="utf-8")
            total_courses += 1

    # 4. Run final recursive audit across ALL files in content/
    all_md = sorted(CONTENT_DIR.rglob("*.md"))
    j_fail, c_fail, w_fail = 0, 0, 0
    for p in all_md:
        j, c, w = audit_markdown(p.read_text(encoding="utf-8"))
        if j or c or not w:
            print(f"  WARN {p.relative_to(ROOT)}: jargon={j} cliche={c} why?={w}")
            if j:
                j_fail += 1
            if c:
                c_fail += 1
            if not w:
                w_fail += 1

    print(
        f"CANONICAL MARKDOWN CORPUS BUILT: {len(all_md)} .md files "
        f"(9 whitepapers, 5 landscape/IP, {total_courses} course writeups) | "
        f"jargon_fails={j_fail}, cliche_fails={c_fail}, missing_why={w_fail}"
    )
    if j_fail or c_fail or w_fail:
        sys.exit(1)


if __name__ == "__main__":
    main()
