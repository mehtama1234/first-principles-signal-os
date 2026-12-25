"""First-Principles Signal OS — Unified FastAPI Backend covering all 5 Products."""
from __future__ import annotations

import json
import uuid
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .advisor import diagnose_problem
from .catalog import get_course_detail, list_courses
from .db import get_conn, init_db
from .sandbox import run_allowlisted_experiment, run_breakpoint_sweep
from .seed import seed_from_corpus

app = FastAPI(
    title="First-Principles Signal OS API",
    version="1.0.0",
    description="Unified REST API powering Frontier Signal Radar, Bottleneck Advisor, Executable Disproof Lab, Learning Academy, and Meaning-Review OS.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    init_db()
    conn = get_conn()
    try:
        cnt = conn.execute("SELECT COUNT(*) FROM signal_atoms").fetchone()[0]
    finally:
        conn.close()
    if cnt == 0:
        seed_from_corpus()


def _row_to_signal(r: Any, lab_map: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    d = {
        "id": r["id"],
        "repo": r["repo_name"],
        "path": r["file_path"],
        "kind": r["kind"],
        "title": r["title"],
        "arena": r["arena"],
        "org": r["org"],
        "date": r["signal_date"],
        "theme": r["theme_id"],
        "subtheme": r["subtheme_id"].split("/", 1)[-1],
        "subtheme_key": r["subtheme_id"],
        "fundamental_limit": r["fundamental_limit"],
        "source": r["source_uri"],
        "verify_script": r["verify_script"],
        "review_status": r["review_status"],
        "claims_allowed": bool(r["claims_allowed"]),
        "why_ladder": json.loads(r["why_ladder"]),
        "mml": json.loads(r["mml_layers"]),
    }
    if lab_map is not None:
        d["disproof_receipt"] = lab_map.get(r["id"])
    return d


def _load_lab_map(conn: Any) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for ex in conn.execute("SELECT * FROM disproof_experiments").fetchall():
        summary = {
            "experiment_id": ex["id"],
            "title": ex["title"],
            "status": ex["status"],
            "script": ex["script_path"],
            "script_sha256": ex["script_sha256"],
            "plain_verdict": ex["plain_verdict"],
            "metrics": json.loads(ex["metrics"]),
        }
        for pid in json.loads(ex["linked_signal_ids"]):
            out[pid] = summary
    return out


# ---------------- Health & Seed ----------------
@app.get("/api/v1/health")
def health() -> dict[str, Any]:
    conn = get_conn()
    try:
        n_sigs = conn.execute("SELECT COUNT(*) FROM signal_atoms").fetchone()[0]
        n_exps = conn.execute("SELECT COUNT(*) FROM disproof_experiments").fetchone()[0]
        n_ver = conn.execute("SELECT COUNT(*) FROM signal_atoms WHERE claims_allowed = 1").fetchone()[0]
        return {
            "status": "ok",
            "signals": n_sigs,
            "experiments": n_exps,
            "verified_claims": n_ver,
        }
    finally:
        conn.close()


# ---------------- Observatory: Deep Surveys, Pillar MMLs & Podcast Kits ----------------
@app.get("/api/v1/library")
def get_library() -> dict[str, Any]:
    from pathlib import Path
    from .seed import DEFAULT_CORPUS_ROOT
    root = DEFAULT_CORPUS_ROOT.resolve()
    canonical_wp = Path(__file__).resolve().parents[3] / "content" / "whitepapers"
    surveys_dir = canonical_wp if canonical_wp.is_dir() and any(canonical_wp.glob("*.md")) else (root / "research" / "deep-surveys")
    mml_dir = root / "mml"
    nb_dir = root / "data" / "exports" / "notebooklm"
    labs_file = root / "data" / "exports" / "lab-verification-results.json"
    drive_file = root / "data" / "state" / "gdrive_sync_state.json"

    lab_by_topic: dict[str, Any] = {}
    if labs_file.is_file():
        for lab in json.loads(labs_file.read_text(encoding="utf-8")).get("labs", []):
            key = lab.get("topic") or lab.get("slug") or lab.get("lab_id")
            if key:
                lab_by_topic[key] = lab

    drive_url = ""
    if drive_file.is_file():
        drive_url = json.loads(drive_file.read_text(encoding="utf-8")).get("subfolder_url", "")

    pillars = []
    if surveys_dir.exists():
        for md_path in sorted(surveys_dir.glob("*.md")):
            slug = md_path.stem
            mml_path = mml_dir / f"{slug}.json"
            prompt_path = nb_dir / f"{slug}-podcast-prompt.txt"
            mml_obj = json.loads(mml_path.read_text(encoding="utf-8")) if mml_path.is_file() else {}
            pillars.append({
                "slug": slug,
                "title": mml_obj.get("title", slug),
                "fundamental_limit": (mml_obj.get("why_ladder") or {}).get("fundamental_limit", "information"),
                "everyday_words": mml_obj.get("everyday_words", []),
                "question_and_purpose": mml_obj.get("question_and_purpose", ""),
                "layer_1_plain_answer": mml_obj.get("layer_1_plain_answer", ""),
                "why_ladder": mml_obj.get("why_ladder", {}),
                "familiar_situation": mml_obj.get("familiar_situation", {}),
                "boundary": mml_obj.get("boundary", ""),
                "survey_markdown": md_path.read_text(encoding="utf-8"),
                "podcast_prompt": prompt_path.read_text(encoding="utf-8").strip() if prompt_path.is_file() else "",
                "lab": lab_by_topic.get(slug),
                "review_status": (mml_obj.get("revision_data") or {}).get("review_status", "draft_awaiting_meaning_review"),
                "claims_allowed": bool((mml_obj.get("revision_data") or {}).get("claims_allowed", False)),
            })

    return {
        "total_pillars": len(pillars),
        "drive_folder_url": drive_url,
        "pillars": pillars,
    }


# ---------------- Product 1: Signals & Frontier Signal Radar ----------------
@app.get("/api/v1/signals")
def list_signals(
    q: str = "",
    arena: str = "",
    theme: str = "",
    subtheme: str = "",
    limit: str = "",
    repo: str = "",
    lab_verified_only: bool = False,
    review_status: str = "",
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=250),
) -> dict[str, Any]:
    conn = get_conn()
    try:
        sql = "SELECT * FROM signal_atoms WHERE workspace_id = 'ws-default'"
        params: list[Any] = []
        if arena:
            sql += " AND arena = ?"
            params.append(arena)
        if theme:
            sql += " AND theme_id = ?"
            params.append(theme)
        if subtheme:
            sql += " AND (subtheme_id = ? OR subtheme_id LIKE ?)"
            params.extend([subtheme, f"%/{subtheme}"])
        if limit:
            sql += " AND fundamental_limit = ?"
            params.append(limit)
        if repo:
            sql += " AND repo_name = ?"
            params.append(repo)
        if review_status:
            sql += " AND review_status = ?"
            params.append(review_status)
        sql += " ORDER BY CASE arena WHEN 'course' THEN 0 WHEN 'academia' THEN 1 WHEN 'industrial_lab' THEN 2 ELSE 3 END, title ASC"

        rows = conn.execute(sql, params).fetchall()
        lab_map = _load_lab_map(conn)
        items = [_row_to_signal(r, lab_map) for r in rows]

        if lab_verified_only:
            items = [i for i in items if i["disproof_receipt"] is not None]
        if q.strip():
            ql = q.strip().lower()
            items = [
                i for i in items
                if ql in (
                    f"{i['title']} {i['org']} {i['subtheme']} {i['why_ladder']['what_changed']} "
                    f"{i['why_ladder']['disproof_test']} {' '.join(i['mml']['layer_1']['everyday_words'])}"
                ).lower()
            ]

        total = len(items)
        start = (page - 1) * page_size
        return {
            "total": total,
            "page": page,
            "page_size": page_size,
            "items": items[start : start + page_size],
        }
    finally:
        conn.close()


@app.get("/api/v1/signals/{signal_id:path}")
def get_signal(signal_id: str) -> dict[str, Any]:
    conn = get_conn()
    try:
        row = conn.execute("SELECT * FROM signal_atoms WHERE id = ?", (signal_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail=f"Signal {signal_id!r} not found")
        lab_map = _load_lab_map(conn)
        reviews = [
            dict(rv)
            for rv in conn.execute(
                "SELECT * FROM meaning_reviews WHERE signal_id = ? ORDER BY created_at DESC",
                (signal_id,),
            ).fetchall()
        ]
        out = _row_to_signal(row, lab_map)
        out["reviews"] = reviews
        return out
    finally:
        conn.close()


@app.get("/api/v1/trends/radar")
def trends_radar(snapshot: str = "") -> dict[str, Any]:
    conn = get_conn()
    try:
        if snapshot:
            row = conn.execute("SELECT * FROM trend_snapshots WHERE id = ?", (snapshot,)).fetchone()
        else:
            row = conn.execute("SELECT * FROM trend_snapshots ORDER BY id DESC LIMIT 1").fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="No trend snapshot found")
        snaps = [r["id"] for r in conn.execute("SELECT id FROM trend_snapshots ORDER BY id ASC").fetchall()]
        themes = [
            dict(t)
            for t in conn.execute("SELECT id, label, description FROM taxonomy_themes ORDER BY sort_order ASC").fetchall()
        ]
        payload = json.loads(row["payload_json"])
        return {
            "snapshot_date": row["id"],
            "available_snapshots": snaps,
            "total_signals": payload["total_signals"],
            "arena_counts": payload["arena_counts"],
            "limit_counts": payload["limit_counts"],
            "arena_limit_matrix": payload["arena_limit_matrix"],
            "cross_repo_bridges": payload["cross_repo_bridges"],
            "themes": themes,
            "subthemes": payload["subthemes"],
        }
    finally:
        conn.close()


@app.get("/api/v1/trends/diff")
def trends_diff(old: str = "2026-11", new: str = "2026-12") -> dict[str, Any]:
    conn = get_conn()
    try:
        r_old = conn.execute("SELECT payload_json FROM trend_snapshots WHERE id = ?", (old,)).fetchone()
        r_new = conn.execute("SELECT payload_json FROM trend_snapshots WHERE id = ?", (new,)).fetchone()
        if not r_old or not r_new:
            raise HTTPException(status_code=404, detail="Requested snapshot not found")
        o = json.loads(r_old["payload_json"])
        n = json.loads(r_new["payload_json"])

        old_gaps = sorted(k for k, v in o["subthemes"].items() if v["arenas"] == ["course"] or not v["arenas"])
        new_gaps = sorted(k for k, v in n["subthemes"].items() if v["arenas"] == ["course"] or not v["arenas"])
        closed_gaps = sorted(set(old_gaps) - set(new_gaps))

        migrations = []
        for k, ninfo in sorted(n["subthemes"].items()):
            oinfo = o["subthemes"].get(k, {"arenas": []})
            added = [a for a in ninfo["arenas"] if a not in oinfo["arenas"]]
            if added:
                migrations.append({"subtheme": k, "previous_arenas": oinfo["arenas"], "added_arenas": added})

        arenas = ("course", "academia", "industrial_lab", "industry")
        limits = ("information", "waiting_or_movement", "feedback_or_delay", "sample_support", "boundary_constraint", "incentive_or_proxy_gap")
        return {
            "old_snapshot": old,
            "new_snapshot": new,
            "total_delta": n["total_signals"] - o["total_signals"],
            "arena_deltas": {a: n["arena_counts"].get(a, 0) - o["arena_counts"].get(a, 0) for a in arenas},
            "limit_deltas": {l: n["limit_counts"].get(l, 0) - o["limit_counts"].get(l, 0) for l in limits},
            "old_gap_count": len(old_gaps),
            "new_gap_count": len(new_gaps),
            "closed_gaps": closed_gaps,
            "remaining_gaps": new_gaps,
            "migrations": migrations,
        }
    finally:
        conn.close()


@app.get("/api/v1/trends/bridges")
def trends_bridges() -> dict[str, Any]:
    """RFC-001 Extension A: Cross-Domain Bipartite Limit Bridge Graph (6 Limits -> 11 Themes -> 10 Repos)."""
    conn = get_conn()
    try:
        rows = conn.execute("SELECT fundamental_limit, theme_id, repo_name, arena, id, title FROM signal_atoms").fetchall()
        by_limit: dict[str, dict[str, Any]] = {}
        for r in rows:
            lim = r["fundamental_limit"]
            node = by_limit.setdefault(
                lim,
                {"limit": lim, "total": 0, "themes": Counter(), "repos": Counter(), "arenas": Counter(), "examples": []},
            )
            node["total"] += 1
            node["themes"][r["theme_id"]] += 1
            node["repos"][r["repo_name"]] += 1
            node["arenas"][r["arena"]] += 1
            if r["arena"] != "course" and len(node["examples"]) < 4:
                node["examples"].append({"id": r["id"], "title": r["title"], "arena": r["arena"]})
        bridges = [
            {
                "limit": v["limit"],
                "total": v["total"],
                "themes": dict(v["themes"].most_common()),
                "repos": dict(v["repos"].most_common()),
                "arenas": dict(v["arenas"]),
                "examples": v["examples"],
            }
            for v in by_limit.values()
        ]
        bridges.sort(key=lambda x: -x["total"])
        return {"bridges": bridges}
    finally:
        conn.close()


# ---------------- Product 2: Bottleneck & Architecture Advisor ----------------
class AdvisorRequest(BaseModel):
    problem_statement: str = Field(..., min_length=15)
    domain_context: str = ""
    constraints: list[str] = Field(default_factory=list)
    verified_only: bool = False


@app.post("/api/v1/advisor/diagnose")
def advisor_diagnose(req: AdvisorRequest) -> dict[str, Any]:
    conn = get_conn()
    try:
        return diagnose_problem(
            conn,
            problem_statement=req.problem_statement,
            domain_context=req.domain_context,
            constraints=req.constraints,
            verified_only=req.verified_only,
        )
    finally:
        conn.close()


# ---------------- Product 3: Executable Disproof Lab ----------------
@app.get("/api/v1/disproof/experiments")
def list_experiments(limit: str = "") -> dict[str, Any]:
    conn = get_conn()
    try:
        sql = "SELECT * FROM disproof_experiments WHERE workspace_id = 'ws-default'"
        params: list[Any] = []
        if limit:
            sql += " AND fundamental_limit = ?"
            params.append(limit)
        sql += " ORDER BY id ASC"
        rows = conn.execute(sql, params).fetchall()
        exps = [
            {
                "id": r["id"],
                "title": r["title"],
                "script": r["script_path"],
                "script_sha256": r["script_sha256"],
                "runtime_tier": r["runtime_tier"],
                "fundamental_limit": r["fundamental_limit"],
                "theme": r["theme_id"],
                "subtheme": r["subtheme_id"],
                "seed": r["seed"],
                "status": r["status"],
                "plain_verdict": r["plain_verdict"],
                "disproof_condition": r["disproof_condition"],
                "metrics": json.loads(r["metrics"]),
                "sliders": json.loads(r["sliders"]),
                "expected_behavior": r["expected_behavior"],
                "linked_signal_ids": json.loads(r["linked_signal_ids"]),
            }
            for r in rows
        ]
        return {"total": len(exps), "experiments": exps}
    finally:
        conn.close()


class DisproofRunRequest(BaseModel):
    experiment_id: str
    params: dict[str, Any] = Field(default_factory=dict)
    seed: int = 42


@app.post("/api/v1/disproof/run")
def run_disproof(req: DisproofRunRequest) -> dict[str, Any]:
    conn = get_conn()
    try:
        return run_allowlisted_experiment(conn, experiment_id=req.experiment_id, params=req.params, seed=req.seed)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    finally:
        conn.close()


class DisproofSweepRequest(BaseModel):
    experiment_id: str
    param_name: str | None = None
    steps: int = Field(9, ge=3, le=25)


@app.post("/api/v1/disproof/sweep")
def sweep_disproof(req: DisproofSweepRequest) -> dict[str, Any]:
    conn = get_conn()
    try:
        return run_breakpoint_sweep(conn, experiment_id=req.experiment_id, param_name=req.param_name, steps=req.steps)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    finally:
        conn.close()


# ---------------- Product 4: Learning & Transfer Academy ----------------
@app.get("/api/v1/learning/next-puzzle")
def next_puzzle(limit: str = "", arena: str = "", user_id: str = "local-user") -> dict[str, Any]:
    conn = get_conn()
    try:
        sql = "SELECT * FROM signal_atoms WHERE workspace_id = 'ws-default'"
        params: list[Any] = []
        if limit:
            sql += " AND fundamental_limit = ?"
            params.append(limit)
        if arena:
            sql += " AND arena = ?"
            params.append(arena)
        rows = conn.execute(sql, params).fetchall()
        if not rows:
            raise HTTPException(status_code=404, detail="No puzzles match filter")

        attempted = {
            r["signal_id"]: r["grade"]
            for r in conn.execute(
                "SELECT signal_id, grade FROM transfer_attempts WHERE user_id = ? ORDER BY created_at ASC",
                (user_id,),
            ).fetchall()
        }
        # Prioritize unseen puzzles, then misconception/partial, then strong
        rows_sorted = sorted(
            rows,
            key=lambda r: (
                0 if r["id"] not in attempted else (1 if attempted[r["id"]] != "strong" else 2),
                0 if r["arena"] != "course" else 1,
                r["id"],
            ),
        )
        pick = rows_sorted[0]
        mml = json.loads(pick["mml_layers"])
        return {
            "signal_id": pick["id"],
            "title": pick["title"],
            "arena": pick["arena"],
            "fundamental_limit": pick["fundamental_limit"],
            "theme": pick["theme_id"],
            "subtheme": pick["subtheme_id"],
            "review_status": pick["review_status"],
            "claims_allowed": bool(pick["claims_allowed"]),
            "puzzle": mml["layer_2"]["transfer"]["puzzle"],
            "rubric_hidden": True,
            "mastery_summary": dict(Counter(attempted.values())),
        }
    finally:
        conn.close()


class TransferAttemptRequest(BaseModel):
    signal_id: str
    user_answer: str = Field(..., min_length=3)
    grade: str = Field(..., pattern="^(strong|partial|misconception)$")
    user_id: str = "local-user"


@app.post("/api/v1/learning/attempt")
def record_attempt(req: TransferAttemptRequest) -> dict[str, Any]:
    conn = get_conn()
    try:
        row = conn.execute("SELECT mml_layers FROM signal_atoms WHERE id = ?", (req.signal_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Signal not found")
        interval_days = {"strong": 7, "partial": 2, "misconception": 1}[req.grade]
        next_rev = (datetime.now(timezone.utc) + timedelta(days=interval_days)).isoformat()
        att_id = str(uuid.uuid4())
        conn.execute(
            """
            INSERT INTO transfer_attempts (id, user_id, signal_id, user_answer, grade, interval_d, next_review)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (att_id, req.user_id, req.signal_id, req.user_answer, req.grade, interval_days, next_rev),
        )
        conn.commit()
        mml = json.loads(row["mml_layers"])
        return {
            "attempt_id": att_id,
            "grade": req.grade,
            "interval_days": interval_days,
            "next_review": next_rev,
            "rubric": mml["layer_2"]["transfer"]["rubric"],
        }
    finally:
        conn.close()


# ---------------- Product 5: Meaning-Review & Publishing OS ----------------
@app.get("/api/v1/reviews/queue")
def review_queue(mode: str = "lab_first", page_size: int = Query(30, ge=1, le=100)) -> dict[str, Any]:
    conn = get_conn()
    try:
        rows = conn.execute(
            "SELECT * FROM signal_atoms WHERE review_status != 'verified' ORDER BY id ASC"
        ).fetchall()
        lab_map = _load_lab_map(conn)
        items = [_row_to_signal(r, lab_map) for r in rows]
        if mode == "lab_only":
            items = [i for i in items if i["disproof_receipt"] is not None]
        elif mode == "external_only":
            items = [i for i in items if i["arena"] != "course"]

        items.sort(
            key=lambda i: (
                0 if (mode == "lab_first" and i["disproof_receipt"] is not None) else 1,
                0 if i["arena"] != "course" else 1,
                i["title"],
            )
        )
        return {"total_pending": len(items), "items": items[:page_size]}
    finally:
        conn.close()


class MeaningReviewRequest(BaseModel):
    signal_id: str
    decision: str = Field(..., pattern="^(accept|revise|reject)$")
    reviewer_id: str = "human-reviewer"
    note: str = Field(..., min_length=3)
    disproof_run_id: str | None = None


@app.post("/api/v1/reviews")
def submit_review(req: MeaningReviewRequest) -> dict[str, Any]:
    conn = get_conn()
    try:
        row = conn.execute("SELECT id FROM signal_atoms WHERE id = ?", (req.signal_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Signal not found")
        new_status = {"accept": "verified", "revise": "needs_revision", "reject": "rejected"}[req.decision]
        claims_allowed = 1 if req.decision == "accept" else 0
        rev_id = str(uuid.uuid4())
        conn.execute(
            """
            UPDATE signal_atoms
               SET review_status = ?, claims_allowed = ?, updated_at = datetime('now')
             WHERE id = ?
            """,
            (new_status, claims_allowed, req.signal_id),
        )
        conn.execute(
            """
            INSERT INTO meaning_reviews (id, signal_id, reviewer_id, decision, note, disproof_run_id)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (rev_id, req.signal_id, req.reviewer_id, req.decision, req.note, req.disproof_run_id),
        )
        conn.commit()
        return {
            "review_id": rev_id,
            "signal_id": req.signal_id,
            "review_status": new_status,
            "claims_allowed": bool(claims_allowed),
        }
    finally:
        conn.close()


# ---------------- Universal Multi-Course Catalog (v2.0) ----------------
@app.get("/api/v1/courses")
def courses_index() -> dict[str, Any]:
    return list_courses()


@app.get("/api/v1/courses/{repo_name}")
def course_detail(repo_name: str) -> dict[str, Any]:
    detail = get_course_detail(repo_name)
    if not detail:
        raise HTTPException(status_code=404, detail=f"Course repository '{repo_name}' not found")
    return detail


@app.get("/api/v1/trends/landscape")
def trends_landscape() -> dict[str, Any]:
    """Structured Topic -> Subtopic -> Research Problem -> Solution Approaches atlas + Measured Findings Ledger."""
    conn = get_conn()
    try:
        themes_rows = conn.execute(
            "SELECT id, label, description FROM taxonomy_themes ORDER BY sort_order ASC"
        ).fetchall()
        sub_rows = conn.execute(
            "SELECT id, theme_id, slug, description FROM taxonomy_subthemes ORDER BY id ASC"
        ).fetchall()
        sig_rows = conn.execute(
            """
            SELECT * FROM signal_atoms
             WHERE workspace_id = 'ws-default'
             ORDER BY CASE arena WHEN 'industry' THEN 0 WHEN 'industrial_lab' THEN 1 WHEN 'academia' THEN 2 ELSE 3 END, title ASC
            """
        ).fetchall()
        lab_map = _load_lab_map(conn)

        by_sub: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for r in sig_rows:
            s = _row_to_signal(r, lab_map)
            by_sub[s["subtheme_key"]].append(s)

        subs_by_theme: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for sr in sub_rows:
            sigs = by_sub.get(sr["id"], [])
            arena_counts = Counter(s["arena"] for s in sigs)
            limit_counts = Counter(s["fundamental_limit"] for s in sigs)
            primary_limit = limit_counts.most_common(1)[0][0] if limit_counts else "information"
            # Pick clearest research problem statement from subtopic signals
            research_problem = next(
                (s["mml"]["layer_1"]["question_and_purpose"] for s in sigs if s["mml"]["layer_1"].get("question_and_purpose")),
                sr["description"],
            )
            approaches = [
                {
                    "id": s["id"],
                    "title": s["title"],
                    "arena": s["arena"],
                    "org": s["org"],
                    "date": s["date"],
                    "fundamental_limit": s["fundamental_limit"],
                    "what_changed": s["why_ladder"]["what_changed"],
                    "why_it_helps": s["why_ladder"]["why_it_helps"],
                    "disproof_test": s["why_ladder"]["disproof_test"],
                    "claims_allowed": s["claims_allowed"],
                    "disproof_receipt": s.get("disproof_receipt"),
                }
                for s in sigs
            ]
            subs_by_theme[sr["theme_id"]].append(
                {
                    "id": sr["id"],
                    "slug": sr["slug"],
                    "description": sr["description"],
                    "total_signals": len(sigs),
                    "primary_limit": primary_limit,
                    "limit_counts": dict(limit_counts),
                    "arena_counts": dict(arena_counts),
                    "research_problem": research_problem,
                    "approaches": approaches,
                }
            )

        themes_out: list[dict[str, Any]] = []
        for tr in themes_rows:
            subs = subs_by_theme.get(tr["id"], [])
            total_sigs = sum(x["total_signals"] for x in subs)
            arenas_present = sorted({a for x in subs for a in x["arena_counts"].keys()})
            themes_out.append(
                {
                    "id": tr["id"],
                    "label": tr["label"],
                    "description": tr["description"],
                    "total_signals": total_sigs,
                    "subtheme_count": len(subs),
                    "arenas_present": arenas_present,
                    "subthemes": subs,
                }
            )

        # Load verified Findings Ledger from eigensteve-concepts-research if present
        from .seed import DEFAULT_CORPUS_ROOT

        ledger_path = DEFAULT_CORPUS_ROOT / "papers" / "findings-ledger.json"
        findings_ledger: list[dict[str, Any]] = []
        if ledger_path.is_file():
            raw_ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
            findings_ledger = list(raw_ledger.get("papers", []))

        return {
            "total_themes": len(themes_out),
            "total_subthemes": sum(t["subtheme_count"] for t in themes_out),
            "total_signals": sum(t["total_signals"] for t in themes_out),
            "themes": themes_out,
            "findings_ledger": findings_ledger,
        }
    finally:
        conn.close()


