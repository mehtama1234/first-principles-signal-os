#!/usr/bin/env python3
"""Deterministic E2E + Plain-Language Cliché Gate verifier for First-Principles Signal OS v2.0."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "services" / "api"))

from fastapi.testclient import TestClient  # noqa: E402
from app.main import app  # noqa: E402

BANNED_CLICHES = [
    r"\brevolutionary\b",
    r"\bparadigm shift\b",
    r"\bstate-of-the-art\b",
    r"\bSOTA\b",
    r"\bholistic\b",
    r"\bunlocks?\b",
    r"\bseamless\b",
    r"\bgame-changer\b",
    r"\bsynergy\b",
    r"\bcutting-edge\b",
    r"\bnext-gen\b",
    r"\bworld-class\b",
    r"\btransformative\b",
    r"\bpatent moat\b",
    r"\bwhite[- ]space wedge\b",
    r"\blow-friction\b",
    r"\baudit-ready\b",
    r"\bdrop-in\b",
    r"\bmodel-agnostic\b",
    r"\bcategory-defining\b",
    r"\bno hand-waving\b",
    r"\bfrom ground zero\b",
    r"\bkey read-out\b",
]


def main() -> None:
    client = TestClient(app)

    # 1. Core API endpoints
    for ep in [
        "/api/v1/health",
        "/api/v1/courses",
        "/api/v1/courses/eigensteve-concepts-research",
        "/api/v1/library",
        "/api/v1/trends/radar?snapshot=2026-12",
        "/api/v1/trends/diff?old=2026-11&new=2026-12",
        "/api/v1/trends/bridges",
        "/api/v1/trends/landscape",
        "/api/v1/disproof/experiments",
    ]:
        r = client.get(ep)
        assert r.status_code == 200, f"GET {ep} returned {r.status_code}"

    courses = client.get("/api/v1/courses").json()
    assert courses["total_courses"] >= 20, f"Expected >= 20 courses, got {courses['total_courses']}"

    # 2. Static fallback bundle + lazy per-course JSON files
    pub = ROOT / "apps" / "web" / "public"
    bundle = json.loads((pub / "static-bundle.json").read_text(encoding="utf-8"))
    assert bundle["courses"]["total_courses"] == courses["total_courses"]
    course_files = list((pub / "courses").glob("*.json"))
    assert len(course_files) == courses["total_courses"], "Lazy course JSON count mismatch"

    # 3. Built production dist verification (code-split chunks + index.html + guide landing pages)
    dist = ROOT / "apps" / "web" / "dist"
    index_html = (dist / "index.html").read_text(encoding="utf-8")
    assert "./assets/" in index_html, "Expected relative ./assets/ paths for GitHub Pages"
    assert (dist / "guide" / "index.html").is_file(), "Missing guide/index.html landing page in dist"
    assert (dist / "guide" / "evidence.html").is_file(), "Missing guide/evidence.html in dist"
    assert (dist / "decks" / "index.html").is_file(), "Missing bespoke Executive Deck dist/decks/index.html"
    assert (dist / "decks" / "frontier-keynote.html").is_file(), "Missing Frontier & Startup Keynote dist/decks/frontier-keynote.html"
    js_chunks = list((dist / "assets").glob("*.js"))
    assert len(js_chunks) >= 6, f"Expected code-split chunks (>=6), got {len(js_chunks)}"
    max_entry = max((p.stat().st_size for p in js_chunks if p.name.startswith("index-")), default=0)
    assert max_entry < 500_000, f"Entry JS chunk too large: {max_entry} bytes"

    # 4. Plain-language & zero-cliché gate across all React views, guide landing data, and Frontier Keynote
    pat = re.compile("|".join(BANNED_CLICHES), re.I)
    scan_files = list((ROOT / "apps" / "web" / "src").rglob("*.tsx")) + [
        pub / "guide" / "data.js",
        pub / "decks" / "frontier-keynote.html",
    ]
    violations: list[str] = []
    for f in scan_files:
        if not f.is_file():
            continue
        hits = sorted(set(m.group(0) for m in pat.finditer(f.read_text(encoding="utf-8", errors="ignore"))))
        if hits:
            violations.append(f"{f.relative_to(ROOT)}: {hits}")
    assert not violations, f"Plain-language cliché violations found: {violations}"

    # 5. Privacy regression gate: ensure no local machine home paths leak into public artifacts
    machine_path_re = re.compile(r"(?:/home/|/Users/)")
    privacy_targets = [
        pub / "static-bundle.json",
        pub / "decks" / "index.html",
        pub / "decks" / "frontier-keynote.html",
        *course_files,
    ]
    privacy_hits: list[str] = []
    for f in privacy_targets:
        if f.is_file() and machine_path_re.search(f.read_text(encoding="utf-8", errors="ignore")):
            privacy_hits.append(str(f.relative_to(ROOT)))
    assert not privacy_hits, f"Local machine paths leaked into public files: {privacy_hits}"

    # 6. Course content audit: 0 clichés and 0 numbered ## headings across all 42 course JSONs
    num_hdr_re = re.compile(r"^##\s+\d+\.\s+", re.M)
    course_cliche_hits: list[str] = []
    course_num_hdr_hits: list[str] = []
    for cf in course_files:
        cdata = json.loads(cf.read_text(encoding="utf-8"))
        for s in cdata.get("surveys", []):
            md = s.get("survey_markdown") or ""
            if pat.search(md):
                course_cliche_hits.append(f"{cf.stem}/{s.get('slug')}")
            if num_hdr_re.search(md):
                course_num_hdr_hits.append(f"{cf.stem}/{s.get('slug')}")
    assert not course_cliche_hits, f"Clichés found in course surveys: {course_cliche_hits[:10]}"
    assert not course_num_hdr_hits, f"Numbered ## headings found in course surveys: {course_num_hdr_hits[:10]}"

    # 7. Canonical Markdown corpus audit (`content/`): 0 jargon before Formal Names, 0 clichés, 100% why-questions
    sys.path.insert(0, str(ROOT / "scripts"))
    from audit_markdown_corpus import audit_markdown  # noqa: E402

    content_mds = sorted((ROOT / "content").rglob("*.md"))
    assert len(content_mds) >= 170, f"Expected >=170 canonical .md files in content/, got {len(content_mds)}"
    md_jargon_hits: list[str] = []
    md_cliche_hits: list[str] = []
    md_missing_why: list[str] = []
    md_generic_h: list[str] = []
    for mp in content_mds:
        j, c, w, g = audit_markdown(mp.read_text(encoding="utf-8"))
        if j:
            md_jargon_hits.append(f"{mp.relative_to(ROOT)}: {j[:4]}")
        if c:
            md_cliche_hits.append(f"{mp.relative_to(ROOT)}: {c[:4]}")
        if not w:
            md_missing_why.append(str(mp.relative_to(ROOT)))
        if g:
            md_generic_h.append(f"{mp.relative_to(ROOT)}: {g[:4]}")
    assert not md_jargon_hits, f"Unanchored jargon before Formal Names in content/: {md_jargon_hits[:8]}"
    assert not md_cliche_hits, f"Clichés found in content/: {md_cliche_hits[:8]}"
    assert not md_missing_why, f"Missing deep Why? question in content/: {md_missing_why[:8]}"
    assert not md_generic_h, f"Generic non-standalone headings found in content/: {md_generic_h[:8]}"

    # 8. Verify every canonical .md file has a Sense-to-Silicon White Paper + 16:9 Slide Deck in dist
    dist_papers = [p for p in (dist / "papers").glob("*.html") if p.name != "index.html"]
    dist_md_decks = list((dist / "decks" / "md").glob("*.html"))
    assert len(dist_papers) == len(content_mds), f"Expected {len(content_mds)} white papers in dist/papers, got {len(dist_papers)}"
    assert len(dist_md_decks) == len(content_mds), f"Expected {len(content_mds)} slide decks in dist/decks/md, got {len(dist_md_decks)}"
    assert (dist / "papers" / "index.html").exists(), "Missing dist/papers/index.html"

    print(
        f"E2E PASS: {courses['total_courses']} courses ({courses['total_mml']} MML, "
        f"{courses['total_surveys']} surveys, {courses['total_labs']} labs), "
        f"{len(content_mds)} canonical .md files -> {len(dist_papers)} White Papers + {len(dist_md_decks)} Slide Decks "
        f"(0 jargon, 0 clichés, 0 generic headings, 100% Why? questions), "
        f"{len(js_chunks)} code-split JS chunks, entry={max_entry:,} bytes, "
        f"guide + 16-slide Keynote bundled, 0 numbered headings, 0 private path leaks"
    )


if __name__ == "__main__":
    main()
