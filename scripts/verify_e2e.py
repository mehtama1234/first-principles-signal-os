#!/usr/bin/env python3
"""Deterministic E2E smoke verifier for First-Principles Signal OS v2.0 (API + Static Bundle + Built Web Dist)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "services" / "api"))

from fastapi.testclient import TestClient  # noqa: E402
from app.main import app  # noqa: E402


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

    # 3. Built production dist verification (code-split chunks + index.html)
    dist = ROOT / "apps" / "web" / "dist"
    index_html = (dist / "index.html").read_text(encoding="utf-8")
    assert "./assets/" in index_html, "Expected relative ./assets/ paths for GitHub Pages"
    js_chunks = list((dist / "assets").glob("*.js"))
    assert len(js_chunks) >= 6, f"Expected code-split chunks (>=6), got {len(js_chunks)}"
    max_entry = max((p.stat().st_size for p in js_chunks if p.name.startswith("index-")), default=0)
    assert max_entry < 500_000, f"Entry JS chunk too large: {max_entry} bytes"

    print(
        f"E2E PASS: {courses['total_courses']} courses ({courses['total_mml']} MML, "
        f"{courses['total_surveys']} surveys, {courses['total_labs']} labs), "
        f"{len(js_chunks)} code-split JS chunks, entry={max_entry:,} bytes"
    )


if __name__ == "__main__":
    main()
