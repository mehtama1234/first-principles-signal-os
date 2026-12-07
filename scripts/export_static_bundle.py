#!/usr/bin/env python3
"""Export a static JSON snapshot bundle into apps/web/public/static-bundle.json for zero-backend GitHub Pages mode."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "services" / "api"))

from app.main import (  # noqa: E402
    get_library,
    health,
    list_experiments,
    list_signals,
    trends_bridges,
    trends_diff,
    trends_radar,
)
from app.seed import seed_from_corpus  # noqa: E402


def main() -> None:
    seed_from_corpus()
    bundle = {
        "health": health(),
        "library": get_library(),
        "radar": trends_radar("2026-12"),
        "diff": trends_diff("2026-11", "2026-12"),
        "bridges": trends_bridges(),
        "signals": list_signals(page=1, page_size=250),
        "experiments": list_experiments(),
    }
    out = ROOT / "apps" / "web" / "public" / "static-bundle.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
