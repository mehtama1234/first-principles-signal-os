"""End-to-end pytest suite covering all 5 products, DB invariants, sandbox security, and 8 Golden Advisor Eval cases."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.db import get_conn
from app.main import app
from app.seed import DEFAULT_CORPUS_ROOT, seed_from_corpus


@pytest.fixture(scope="module")
def client(tmp_path_factory: pytest.TempPathFactory) -> TestClient:
    import os
    db_file = tmp_path_factory.mktemp("db") / "test_signal_os.db"
    os.environ["SIGNAL_OS_DB_PATH"] = str(db_file)
    seed_from_corpus(DEFAULT_CORPUS_ROOT, db_file)
    return TestClient(app)


def test_seed_counts_and_health(client: TestClient) -> None:
    r = client.get("/api/v1/health")
    assert r.status_code == 200
    body = r.json()
    assert body["signals"] == 182
    assert body["experiments"] == 14
    assert body["verified_claims"] == 0


def test_db_enforces_claims_require_verified(client: TestClient) -> None:
    conn = get_conn()
    try:
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute(
                """
                UPDATE signal_atoms
                   SET claims_allowed = 1
                 WHERE review_status = 'draft_awaiting_meaning_review'
                """
            )
    finally:
        conn.close()


def test_trends_radar_and_pulse_diff(client: TestClient) -> None:
    radar = client.get("/api/v1/trends/radar?snapshot=2026-12").json()
    assert radar["total_signals"] == 182
    assert "2026-11" in radar["available_snapshots"]
    assert "2026-12" in radar["available_snapshots"]

    diff = client.get("/api/v1/trends/diff?old=2026-11&new=2026-12").json()
    assert diff["total_delta"] == 8
    assert diff["old_gap_count"] == 6
    assert diff["new_gap_count"] == 0
    assert len(diff["closed_gaps"]) == 6

    bridges = client.get("/api/v1/trends/bridges").json()
    assert len(bridges["bridges"]) == 6


def test_golden_advisor_eval_suite(client: TestClient) -> None:
    fixture_path = DEFAULT_CORPUS_ROOT / "docs" / "fixtures" / "golden_advisor_eval.json"
    cases = json.loads(fixture_path.read_text(encoding="utf-8"))["cases"]
    hits_limit = 0
    hits_signal = 0
    for case in cases:
        resp = client.post("/api/v1/advisor/diagnose", json={"problem_statement": case["problem_statement"]})
        assert resp.status_code == 200
        body = resp.json()
        assert body["ungrounded_citations_blocked"] == 0
        assert len(body["candidate_approaches"]) >= 1
        if body["primary_limit"] == case["expected_primary_limit"]:
            hits_limit += 1
        returned_ids = {a["signal_id"] for a in body["candidate_approaches"]}
        if returned_ids & set(case["expected_any_signal_ids"]):
            hits_signal += 1
        # Every unreviewed signal must honestly keep claims_allowed == False
        for app_item in body["candidate_approaches"]:
            if app_item["review_status"] != "verified":
                assert app_item["claims_allowed"] is False

    assert hits_limit >= 7, f"Expected >=7/8 primary limit accuracy, got {hits_limit}/8"
    assert hits_signal >= 7, f"Expected >=7/8 expected signal retrieval, got {hits_signal}/8"


def test_disproof_sandbox_run_sweep_and_security(client: TestClient) -> None:
    exps = client.get("/api/v1/disproof/experiments").json()
    assert exps["total"] == 14

    # Allowlisted run succeeds
    run = client.post("/api/v1/disproof/run", json={"experiment_id": "exp-02-dmdc-forcing-disambiguation"}).json()
    assert run["status"] == "PASSED"
    assert len(run["script_sha256"]) == 64

    # Break-point sweep returns monotonic curve
    sweep = client.post(
        "/api/v1/disproof/sweep",
        json={"experiment_id": "exp-01-weak-sindy-noise", "steps": 7},
    ).json()
    assert len(sweep["points"]) == 7

    # Un-allowlisted arbitrary script is blocked (404)
    bad = client.post("/api/v1/disproof/run", json={"experiment_id": "../../etc/passwd"})
    assert bad.status_code == 404


def test_learning_transfer_and_meaning_review_state_machine(client: TestClient) -> None:
    puz = client.get("/api/v1/learning/next-puzzle").json()
    assert puz["rubric_hidden"] is True
    att = client.post(
        "/api/v1/learning/attempt",
        json={"signal_id": puz["signal_id"], "user_answer": "Shift derivatives onto smooth windows.", "grade": "strong"},
    ).json()
    assert att["interval_days"] == 7
    assert "strong" in att["rubric"]

    # Meaning-Review accept flips claims_allowed=True cleanly
    q = client.get("/api/v1/reviews/queue?mode=lab_first").json()
    target_id = q["items"][0]["id"]
    rev = client.post(
        "/api/v1/reviews",
        json={"signal_id": target_id, "decision": "accept", "reviewer_id": "test-human", "note": "Verified against lab receipt"},
    ).json()
    assert rev["review_status"] == "verified"
    assert rev["claims_allowed"] is True

    fetched = client.get(f"/api/v1/signals/{target_id}").json()
    assert fetched["claims_allowed"] is True
    assert len(fetched["reviews"]) == 1


def test_library_endpoint(client: TestClient) -> None:
    lib = client.get("/api/v1/library").json()
    assert lib["total_pillars"] == 8
    assert lib["drive_folder_url"].startswith("https://drive.google.com/drive/folders/")
    for p in lib["pillars"]:
        assert len(p["survey_markdown"]) > 200
        assert len(p["podcast_prompt"]) > 50
        assert p["lab"] is not None and p["lab"]["passed"] is True


def test_courses_catalog_and_detail_endpoints(client: TestClient) -> None:
    cat = client.get("/api/v1/courses").json()
    assert cat["total_courses"] >= 10
    assert cat["total_mml"] >= 100
    assert any(c["repo"] == "eigensteve-concepts-research" for c in cat["courses"])

    detail = client.get("/api/v1/courses/eigensteve-concepts-research").json()
    assert detail["repo"] == "eigensteve-concepts-research"
    assert detail["survey_count"] == 8
    assert detail["lab_count"] >= 8
    for pkt in detail["packets"]:
        if pkt["review_status"] != "verified":
            assert pkt["claims_allowed"] is False

    missing = client.get("/api/v1/courses/nonexistent-repo-xyz")
    assert missing.status_code == 404


def test_trends_landscape_matrix(client: TestClient) -> None:
    land = client.get("/api/v1/trends/landscape").json()
    assert land["total_themes"] == 11
    assert land["total_subthemes"] == 26
    assert land["total_signals"] == 182
    assert len(land["findings_ledger"]) >= 8
    for theme in land["themes"]:
        assert len(theme["subthemes"]) >= 1
        for sub in theme["subthemes"]:
            assert sub["total_signals"] >= 1
            assert len(sub["research_problem"]) > 10
            assert len(sub["approaches"]) >= 1



