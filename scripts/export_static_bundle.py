#!/usr/bin/env python3
"""Export static JSON snapshot bundle + lazy per-course JSON files for zero-backend GitHub Pages mode."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "services" / "api"))

from app.catalog import WORKSPACE_ROOT, get_course_detail, list_courses  # noqa: E402
from app.main import (  # noqa: E402
    get_library,
    health,
    list_experiments,
    list_signals,
    trends_bridges,
    trends_diff,
    trends_landscape,
    trends_radar,
)
from app.seed import seed_from_corpus  # noqa: E402

_ABS_PREFIX_RE = re.compile(r"(?:/home|/Users)/[^/\s\"']+/[^/\s\"']+/")


def _scrub_paths(obj: Any) -> Any:
    """Strip local machine home/workspace prefixes so public JSON stays portable and private."""
    ws_prefix = str(WORKSPACE_ROOT.resolve()).rstrip("/") + "/"
    if isinstance(obj, str):
        s = obj.replace(ws_prefix, "")
        return _ABS_PREFIX_RE.sub("", s)
    if isinstance(obj, list):
        return [_scrub_paths(item) for item in obj]
    if isinstance(obj, dict):
        return {k: _scrub_paths(v) for k, v in obj.items()}
    return obj


def main() -> None:
    seed_from_corpus()
    courses_index = list_courses()
    bundle = _scrub_paths(
        {
            "health": health(),
            "courses": courses_index,
            "library": get_library(),
            "radar": trends_radar("2026-12"),
            "diff": trends_diff("2026-11", "2026-12"),
            "bridges": trends_bridges(),
            "landscape": trends_landscape(),
            "signals": list_signals(page=1, page_size=250),
            "experiments": list_experiments(),
        }
    )
    public_dir = ROOT / "apps" / "web" / "public"
    public_dir.mkdir(parents=True, exist_ok=True)
    out = public_dir / "static-bundle.json"
    out.write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")

    # Export lazy per-course detail files so initial load stays compact
    courses_dir = public_dir / "courses"
    courses_dir.mkdir(parents=True, exist_ok=True)
    n_courses = 0
    for c in courses_index.get("courses", []):
        detail = get_course_detail(c["repo"])
        if detail:
            (courses_dir / f"{c['repo']}.json").write_text(
                json.dumps(_scrub_paths(detail), ensure_ascii=False), encoding="utf-8"
            )
            n_courses += 1

    print(f"wrote {out} ({out.stat().st_size:,} bytes) + {n_courses} lazy course files in {courses_dir}")


if __name__ == "__main__":
    main()
