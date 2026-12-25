"""Universal read-only multi-course & research catalog scanner across sibling repositories."""
from __future__ import annotations

import json
import os
import re
from collections import Counter
from pathlib import Path
from typing import Any

# Default: the folder that holds this repository and its sibling checkouts.
WORKSPACE_ROOT = Path(os.environ.get("SIGNAL_OS_WORKSPACE_ROOT", str(Path(__file__).resolve().parents[4])))

SKIP_REPOS = {
    "first-principles-signal-os",
    "agent-os-platform",
    # Extra sibling checkouts to skip (for example the design kit), comma-separated.
    *(n.strip() for n in os.environ.get("SIGNAL_OS_SKIP_REPOS", "").split(",") if n.strip()),
}

DOMAIN_RULES: list[tuple[str, str]] = [
    ("control", "Control & Dynamical Systems"),
    ("eigensteve", "Control & Dynamical Systems"),
    ("aa203", "Control & Dynamical Systems"),
    ("apmonitor", "Control & Dynamical Systems"),
    ("robotics", "Robotics & Physical AI"),
    ("manipulation", "Robotics & Physical AI"),
    ("world-model", "Robotics & Physical AI"),
    ("rl", "Reinforcement Learning & Agents"),
    ("agent", "Reinforcement Learning & Agents"),
    ("cs329", "Reinforcement Learning & Agents"),
    ("game-theory", "Game Theory & Incentives"),
    ("scaling", "AI Systems & Scaling"),
    ("mlsys", "AI Systems & Scaling"),
    ("efficient-ai", "AI Systems & Scaling"),
    ("parallel", "AI Systems & Scaling"),
    ("distributed", "AI Systems & Scaling"),
    ("10714", "AI Systems & Scaling"),
    ("ee290", "AI Systems & Scaling"),
    ("mlip", "AI Systems & Scaling"),
    ("cs146", "AI Systems & Scaling"),
    ("gpu-compute", "AI Systems & Scaling"),
    ("d2l", "Deep Learning & Generative Models"),
    ("diffusion", "Deep Learning & Generative Models"),
    ("geometric", "Deep Learning & Generative Models"),
    ("mmai", "Deep Learning & Generative Models"),
    ("interp", "Safety & Statistical Reasoning"),
    ("rethinking", "Safety & Statistical Reasoning"),
    ("physics", "Physics, Geometry & Information"),
    ("gravity", "Physics, Geometry & Information"),
    ("topology", "Physics, Geometry & Information"),
    ("information", "Physics, Geometry & Information"),
    ("salp", "Markets & Capital Allocation"),
]


def _infer_domain(repo_name: str) -> str:
    low = repo_name.lower()
    for needle, domain in DOMAIN_RULES:
        if needle in low:
            return domain
    return "Research & First Principles"


def _pretty_title(repo_name: str) -> str:
    cleaned = re.sub(r"-concepts-research$", "", repo_name)
    tokens = cleaned.split("-")
    upper_tokens = {"mit", "cmu", "lmu", "rl", "ai", "ml", "gpu", "jax", "ammi", "d2l", "mlsys", "salp", "ee290", "cs146s", "cs149", "cs329a", "cs329h", "aa203", "mlip", "mmai", "nvidia", "nvlabs"}
    out = []
    for t in tokens:
        if t.lower() in upper_tokens or re.match(r"^[a-z]{2,4}\d+[a-z]?$", t.lower()):
            out.append(t.upper())
        else:
            out.append(t.capitalize())
    return " ".join(out)


def _find_mml_files(repo_dir: Path) -> list[Path]:
    files: list[Path] = []
    for sub in ("mml", "analysis/why-ladder"):
        d = repo_dir / sub
        if d.is_dir():
            for f in sorted(d.glob("*.json")):
                if f.name.startswith("_") or f.name in ("index.json", "audit.json"):
                    continue
                files.append(f)
    return files


def _find_survey_files(repo_dir: Path) -> list[Path]:
    d = repo_dir / "research" / "deep-surveys"
    if not d.is_dir():
        return []
    return sorted(f for f in d.glob("*.md") if f.name.lower() != "readme.md")


def _find_lab_files(repo_dir: Path) -> list[Path]:
    d = repo_dir / "labs"
    if not d.is_dir():
        return []
    return sorted(f for f in d.glob("lab*.py"))


def _safe_load_json(path: Path) -> dict[str, Any] | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def _normalize_packet(raw: dict[str, Any], path: Path, repo_name: str) -> dict[str, Any]:
    wl = raw.get("why_ladder") or {}
    mml = raw.get("mml") or {}
    boundary = raw.get("boundary") or {}
    evidence = raw.get("evidence") or {}
    review_status = str(raw.get("review_status") or "draft_awaiting_meaning_review")
    claims_allowed = bool(raw.get("claims_allowed")) if review_status == "verified" else False
    limit = str(wl.get("fundamental_limit") or raw.get("fundamental_limit") or "information")
    return {
        "id": str(raw.get("id") or f"{repo_name}:{path.stem}"),
        "slug": path.stem,
        "title": str(raw.get("title") or path.stem.replace("-", " ").title()),
        "fundamental_limit": limit,
        "review_status": review_status,
        "claims_allowed": claims_allowed,
        "source": str(raw.get("source") or evidence.get("source") or ""),
        "sha256": str(raw.get("sha256") or evidence.get("sha256") or ""),
        "inspection_scope": str(raw.get("inspection_scope") or evidence.get("inspection_scope") or "selected_sections_read"),
        "why_ladder": {
            "what_changed": str(wl.get("what_changed") or ""),
            "why_it_helps": str(wl.get("why_it_helps") or ""),
            "why_that_matters": str(wl.get("why_that_matters") or ""),
            "fundamental_limit": limit,
            "simple_picture": str(wl.get("simple_picture") or ""),
            "disproof_test": str(wl.get("disproof_test") or ""),
        },
        "mml": {
            "question_and_purpose": str(mml.get("question_and_purpose") or raw.get("question_and_purpose") or ""),
            "everyday_words": list(mml.get("everyday_words") or raw.get("everyday_words") or []),
            "layer_1_plain_answer": str(mml.get("layer_1_plain_answer") or raw.get("layer_1_plain_answer") or ""),
            "answer_changing_condition": str(
                mml.get("answer_changing_condition")
                or raw.get("answer_changing_condition")
                or (boundary.get("answer_changing_condition") if isinstance(boundary, dict) else "")
                or ""
            ),
            "familiar_situation": str(mml.get("familiar_situation") or raw.get("familiar_situation") or ""),
            "what_analogy_does_not_preserve": str(
                mml.get("what_analogy_does_not_preserve") or raw.get("what_analogy_does_not_preserve") or ""
            ),
        },
        "precise_terms": list(raw.get("precise_terms") or mml.get("precise_terms") or []),
    }


def list_courses(workspace_root: Path | None = None) -> dict[str, Any]:
    root = (workspace_root or WORKSPACE_ROOT).resolve()
    courses: list[dict[str, Any]] = []
    if not root.is_dir():
        return {"total_courses": 0, "total_mml": 0, "total_surveys": 0, "total_labs": 0, "courses": []}

    for d in sorted(root.iterdir()):
        if not d.is_dir() or d.name.startswith(".") or d.name in SKIP_REPOS:
            continue
        mml_files = _find_mml_files(d)
        survey_files = _find_survey_files(d)
        lab_files = _find_lab_files(d)
        site_dir = d / "site"
        site_pages = len(list(site_dir.glob("*.html"))) if site_dir.is_dir() else 0

        if not (mml_files or survey_files or lab_files):
            continue

        limit_counts: Counter[str] = Counter()
        for mf in mml_files:
            raw = _safe_load_json(mf)
            if raw:
                wl = raw.get("why_ladder") or {}
                lim = str(wl.get("fundamental_limit") or raw.get("fundamental_limit") or "information")
                limit_counts[lim] += 1

        courses.append(
            {
                "repo": d.name,
                "title": _pretty_title(d.name),
                "domain": _infer_domain(d.name),
                "mml_count": len(mml_files),
                "survey_count": len(survey_files),
                "lab_count": len(lab_files),
                "site_pages": site_pages,
                "github_url": f"https://github.com/mehtama1234/{d.name}",
                "limit_counts": dict(limit_counts),
                "has_notebooklm": (d / "data" / "exports" / "notebooklm").is_dir(),
            }
        )

    # Sort richest courses first (surveys + labs + mml)
    courses.sort(key=lambda c: (c["survey_count"] > 0, c["mml_count"] + c["survey_count"] * 3 + c["lab_count"] * 2), reverse=True)
    return {
        "total_courses": len(courses),
        "total_mml": sum(c["mml_count"] for c in courses),
        "total_surveys": sum(c["survey_count"] for c in courses),
        "total_labs": sum(c["lab_count"] for c in courses),
        "courses": courses,
    }


_CLICHE_SWAPS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bstate-of-the-art\b", re.I), "current leading"),
    (re.compile(r"\bSOTA\b"), "current leading"),
    (re.compile(r"\bunlocks\b", re.I), "enables"),
    (re.compile(r"\bunlock\b", re.I), "enable"),
    (re.compile(r"\bseamlessly\b", re.I), "smoothly"),
    (re.compile(r"\bseamless\b", re.I), "smooth"),
    (re.compile(r"\bholistic\b", re.I), "complete"),
    (re.compile(r"\brevolutionary\b", re.I), "major"),
    (re.compile(r"\bparadigm shift\b", re.I), "major change"),
    (re.compile(r"\bgame-changer\b", re.I), "major shift"),
    (re.compile(r"\bcutting-edge\b", re.I), "latest"),
    (re.compile(r"\bworld-class\b", re.I), "top-tier"),
    (re.compile(r"\bnext-gen\b", re.I), "newer"),
    (re.compile(r"\btransformative\b", re.I), "major"),
    (re.compile(r"\bsynergy\b", re.I), "combined effect"),
    (re.compile(r"\bfrom ground zero\b", re.I), "from scratch"),
    (re.compile(r"\bno hand-waving\b", re.I), "concrete proof"),
    (re.compile(r"\bdrop-in\b", re.I), "direct-replacement"),
    (re.compile(r"\blow-friction\b", re.I), "easy-to-adopt"),
    (re.compile(r"\baudit-ready\b", re.I), "clearly documented"),
    (re.compile(r"\bmodel-agnostic\b", re.I), "works with any model"),
    (re.compile(r"\bpatent moat\b", re.I), "patent protection"),
]

_HEADING_PREFIX_RE = re.compile(r"^(#{2,3})\s+\d+(?:\.\d+)?\.?\s+", re.M)
_INTERNAL_HDR_SWAPS: list[tuple[str, str]] = [
    ("## First-Principles Mechanism: ", "## "),
    ("## First-Principles Derivation: ", "## "),
    ("## First-Principles Hardware Asymmetry: ", "## "),
    ("## The First-Principles Bottleneck: ", "## "),
    ("## Core Concept: ", "## "),
    ("## Plain-Language Problem & First-Principles Cause-and-Effect", "## Why This Problem Happens"),
    ("## Three-Lens Frontier Triangulation (2025–2026)", "## How Academia, Labs, and Industry Compare"),
    ("## Three-Lens Triangulation", "## How Academia, Labs, and Industry Compare"),
    ("## Core Engineering Question", "## The Problem to Solve"),
    ("## Pinned Local Evidence Anchors", "## Source Files"),
]


def _polish_text(text: str) -> str:
    out = text
    for pat, repl in _CLICHE_SWAPS:
        out = pat.sub(repl, out)
    return out


def _polish_obj(obj: Any) -> Any:
    if isinstance(obj, str):
        return _polish_text(obj)
    if isinstance(obj, list):
        return [_polish_obj(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _polish_obj(v) for k, v in obj.items()}
    return obj


def _polish_course_markdown(md: str) -> str:
    out = _HEADING_PREFIX_RE.sub(r"\1 ", md)
    for old, new in _INTERNAL_HDR_SWAPS:
        out = out.replace(old, new)
    return _polish_text(out)


CONTENT_COURSES_DIR = Path(__file__).resolve().parents[3] / "content" / "courses"


def get_course_detail(
    repo_name: str,
    workspace_root: Path | None = None,
    use_canonical_md: bool = True,
) -> dict[str, Any] | None:
    if not re.match(r"^[a-zA-Z0-9._-]+$", repo_name) or repo_name in SKIP_REPOS:
        return None
    root = (workspace_root or WORKSPACE_ROOT).resolve()
    repo_dir = (root / repo_name).resolve()
    if not repo_dir.is_dir() or repo_dir.parent != root:
        return None

    mml_files = _find_mml_files(repo_dir)
    survey_files = _find_survey_files(repo_dir)
    lab_files = _find_lab_files(repo_dir)

    packets: list[dict[str, Any]] = []
    packet_by_slug: dict[str, dict[str, Any]] = {}
    for mf in mml_files:
        raw = _safe_load_json(mf)
        if raw:
            norm = _polish_obj(_normalize_packet(raw, mf, repo_name))
            packets.append(norm)
            packet_by_slug[mf.stem] = norm

    # Optional precomputed lab results
    lab_results: dict[str, Any] = {}
    res_file = repo_dir / "labs" / "lab_results.json"
    if res_file.is_file():
        loaded = _safe_load_json(res_file)
        if loaded:
            lab_results = loaded

    nlm_dir = repo_dir / "data" / "exports" / "notebooklm"
    prompt_by_slug: dict[str, str] = {}
    if nlm_dir.is_dir():
        for pf in nlm_dir.glob("*prompt*.md"):
            prompt_by_slug[pf.stem] = pf.read_text(encoding="utf-8", errors="ignore")

    surveys: list[dict[str, Any]] = []
    for sf in survey_files:
        slug = sf.stem
        canonical_md_path = CONTENT_COURSES_DIR / repo_name / f"{slug}.md"
        if use_canonical_md and canonical_md_path.is_file():
            md = canonical_md_path.read_text(encoding="utf-8", errors="ignore")
        else:
            md = _polish_course_markdown(sf.read_text(encoding="utf-8", errors="ignore"))
        first_h1 = next((line.lstrip("# ").strip() for line in md.splitlines() if line.startswith("# ")), slug.replace("-", " ").title())
        matched_pkt = packet_by_slug.get(slug)
        matched_lab = next((lf for lf in lab_files if slug.replace("-", "_") in lf.stem or lf.stem.endswith(slug.replace("-", "_"))), None)
        matched_prompt = next((txt for k, txt in prompt_by_slug.items() if slug in k), "")
        surveys.append(
            {
                "slug": slug,
                "title": first_h1,
                "survey_markdown": md,
                "mml_packet": matched_pkt,
                "lab_file": str(matched_lab.relative_to(repo_dir)) if matched_lab else None,
                "lab_metrics": lab_results.get(matched_lab.stem) if matched_lab else None,
                "notebooklm_prompt": matched_prompt,
            }
        )

    labs = [
        {
            "id": lf.stem,
            "path": str(lf.relative_to(repo_dir)),
            "metrics": lab_results.get(lf.stem),
        }
        for lf in lab_files
    ]

    return {
        "repo": repo_name,
        "title": _pretty_title(repo_name),
        "domain": _infer_domain(repo_name),
        "github_url": f"https://github.com/mehtama1234/{repo_name}",
        "mml_count": len(packets),
        "survey_count": len(surveys),
        "lab_count": len(labs),
        "surveys": surveys,
        "packets": packets[:60],
        "labs": labs,
    }
