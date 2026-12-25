"""Idempotent seeder importing the real 10-repo corpus from eigensteve-concepts-research."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from .db import get_conn, init_db

DEFAULT_CORPUS_ROOT = Path(
    os.environ.get(
        "SIGNAL_OS_CORPUS_ROOT",
        str(Path(__file__).resolve().parents[4] / "eigensteve-concepts-research"),
    )
)


def seed_from_corpus(corpus_root: Path | None = None, db_path: Path | None = None) -> dict[str, int]:
    root = (corpus_root or DEFAULT_CORPUS_ROOT).resolve()
    init_db(db_path)
    conn = get_conn(db_path)

    try:
        tax = json.loads((root / "analysis" / "trends" / "taxonomy.json").read_text(encoding="utf-8"))
        n_themes = 0
        n_subthemes = 0
        for order, (t_slug, t_meta) in enumerate(tax["themes"].items()):
            conn.execute(
                """
                INSERT OR REPLACE INTO taxonomy_themes (id, workspace_id, label, description, sort_order)
                VALUES (?, ?, ?, ?, ?)
                """,
                (t_slug, "ws-default", t_meta["label"], t_meta["description"], order),
            )
            n_themes += 1
            for s_slug, s_desc in t_meta["subthemes"].items():
                sub_id = f"{t_slug}/{s_slug}"
                conn.execute(
                    """
                    INSERT OR REPLACE INTO taxonomy_subthemes (id, theme_id, slug, description)
                    VALUES (?, ?, ?, ?)
                    """,
                    (sub_id, t_slug, s_slug, s_desc),
                )
                n_subthemes += 1

        # Load historical + current snapshots
        snap_files = sorted((root / "analysis" / "trends").glob("snapshot-*.json"))
        latest_snap: dict[str, Any] = {}
        n_snaps = 0
        for sf in snap_files:
            snap = json.loads(sf.read_text(encoding="utf-8"))
            snap_id = snap["snapshot_date"]
            conn.execute(
                """
                INSERT OR REPLACE INTO trend_snapshots
                  (id, workspace_id, total_signals, arena_counts, limit_counts, payload_json)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    snap_id,
                    "ws-default",
                    int(snap["total_signals"]),
                    json.dumps(snap["arena_counts"]),
                    json.dumps(snap["limit_counts"]),
                    json.dumps(snap),
                ),
            )
            latest_snap = snap
            n_snaps += 1

        # Seed all Signal Atoms from latest snapshot (preserving any existing human meaning reviews!)
        n_signals = 0
        for s in latest_snap.get("full_signals", []):
            sub_id = f"{s['theme']}/{s['subtheme']}"
            existing = conn.execute(
                "SELECT review_status, claims_allowed FROM signal_atoms WHERE id = ?",
                (s["id"],),
            ).fetchone()
            review_status = existing["review_status"] if existing else s.get("review_status", "draft_awaiting_meaning_review")
            claims_allowed = int(existing["claims_allowed"]) if existing else (1 if s.get("claims_allowed") else 0)
            if review_status != "verified":
                claims_allowed = 0

            kind = "course_lecture" if s["arena"] == "course" else (
                "research_paper" if s["arena"] == "academia" else (
                    "industrial_lab_report" if s["arena"] == "industrial_lab" else "industry_case_study"
                )
            )
            conn.execute(
                """
                INSERT OR REPLACE INTO signal_atoms (
                  id, workspace_id, repo_name, file_path, kind, title, arena, org, signal_date,
                  theme_id, subtheme_id, fundamental_limit, source_uri, source_sha256,
                  inspection_scope, verify_script, why_ladder, mml_layers, review_status, claims_allowed
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    s["id"],
                    "ws-default",
                    s.get("repo", "eigensteve-concepts-research"),
                    s.get("path", ""),
                    kind,
                    s["title"],
                    s["arena"],
                    s["org"],
                    s["date"],
                    s["theme"],
                    sub_id,
                    s["fundamental_limit"],
                    s.get("source", ""),
                    "pinned",
                    "selected_sections_read",
                    s.get("verify_script"),
                    json.dumps(s["why_ladder"]),
                    json.dumps(s["mml"]),
                    review_status,
                    claims_allowed,
                ),
            )
            n_signals += 1

        # Seed Disproof Lab experiments + slider contracts
        lab_res_path = root / "analysis" / "disproof-lab" / "results.json"
        sliders_path = root / "docs" / "contracts" / "lab_sliders.json"
        slider_map: dict[str, dict[str, Any]] = {}
        if sliders_path.is_file():
            sl_data = json.loads(sliders_path.read_text(encoding="utf-8"))
            for item in sl_data.get("experiments", []):
                slider_map[item["experiment_id"]] = item

        n_exps = 0
        if lab_res_path.is_file():
            lab_data = json.loads(lab_res_path.read_text(encoding="utf-8"))
            for ex in lab_data.get("experiments", []):
                sl = slider_map.get(ex["id"], {})
                conn.execute(
                    """
                    INSERT OR REPLACE INTO disproof_experiments (
                      id, workspace_id, title, script_path, script_sha256, runtime_tier,
                      fundamental_limit, theme_id, subtheme_id, seed, status, plain_verdict,
                      disproof_condition, metrics, sliders, expected_behavior, linked_signal_ids
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        ex["id"],
                        "ws-default",
                        ex["title"],
                        ex["script"],
                        ex["script_sha256"],
                        "sandbox_scipy",
                        ex["fundamental_limit"],
                        ex["theme"],
                        f"{ex['theme']}/{ex['subtheme']}",
                        int(ex.get("seed", 42)),
                        ex["status"],
                        ex["plain_verdict"],
                        ex["disproof_condition"],
                        json.dumps(ex["metrics"]),
                        json.dumps(sl.get("sliders", [])),
                        sl.get("expected_behavior", ""),
                        json.dumps(ex.get("packets", [])),
                    ),
                )
                n_exps += 1

        conn.commit()
        return {
            "themes": n_themes,
            "subthemes": n_subthemes,
            "snapshots": n_snaps,
            "signals": n_signals,
            "experiments": n_exps,
        }
    finally:
        conn.close()


if __name__ == "__main__":
    print(json.dumps(seed_from_corpus(), indent=2))
