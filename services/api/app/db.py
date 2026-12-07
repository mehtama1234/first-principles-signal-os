"""SQLite (Tier 1 local) / PostgreSQL-compatible canonical database layer for First-Principles Signal OS."""
from __future__ import annotations

import json
import os
import sqlite3
from pathlib import Path
from typing import Any

DEFAULT_DB_PATH = Path(__file__).resolve().parents[1] / "data" / "signal_os.db"

SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS workspaces (
  id            TEXT PRIMARY KEY,
  slug          TEXT UNIQUE NOT NULL,
  tier          TEXT NOT NULL CHECK (tier IN ('personal', 'team', 'public')),
  name          TEXT NOT NULL,
  git_repos     TEXT NOT NULL DEFAULT '[]',
  drive_root_id TEXT,
  created_at    TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS taxonomy_themes (
  id           TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id),
  label        TEXT NOT NULL,
  description  TEXT NOT NULL,
  sort_order   INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS taxonomy_subthemes (
  id           TEXT PRIMARY KEY,
  theme_id     TEXT NOT NULL REFERENCES taxonomy_themes(id),
  slug         TEXT NOT NULL,
  description  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS signal_atoms (
  id                TEXT PRIMARY KEY,
  workspace_id      TEXT NOT NULL REFERENCES workspaces(id),
  repo_name         TEXT NOT NULL,
  file_path         TEXT NOT NULL,
  kind              TEXT NOT NULL,
  title             TEXT NOT NULL,
  arena             TEXT NOT NULL CHECK (arena IN ('course', 'academia', 'industrial_lab', 'industry')),
  org               TEXT NOT NULL,
  signal_date       TEXT NOT NULL,
  theme_id          TEXT NOT NULL REFERENCES taxonomy_themes(id),
  subtheme_id       TEXT NOT NULL REFERENCES taxonomy_subthemes(id),
  fundamental_limit TEXT NOT NULL CHECK (fundamental_limit IN (
                      'information', 'waiting_or_movement', 'feedback_or_delay',
                      'sample_support', 'boundary_constraint', 'incentive_or_proxy_gap'
                    )),
  source_uri        TEXT NOT NULL,
  source_sha256     TEXT NOT NULL,
  inspection_scope  TEXT NOT NULL DEFAULT 'selected_sections_read',
  verify_script     TEXT,
  why_ladder        TEXT NOT NULL,
  mml_layers        TEXT NOT NULL,
  review_status     TEXT NOT NULL DEFAULT 'draft_awaiting_meaning_review'
                    CHECK (review_status IN ('draft_awaiting_meaning_review', 'needs_revision', 'verified', 'rejected')),
  claims_allowed    INTEGER NOT NULL DEFAULT 0 CHECK (claims_allowed IN (0, 1)),
  updated_at        TEXT NOT NULL DEFAULT (datetime('now')),
  CONSTRAINT claims_require_verified CHECK (claims_allowed = 0 OR review_status = 'verified')
);

CREATE INDEX IF NOT EXISTS idx_signals_filter
  ON signal_atoms (workspace_id, arena, fundamental_limit, theme_id, subtheme_id);

CREATE TABLE IF NOT EXISTS disproof_experiments (
  id                 TEXT PRIMARY KEY,
  workspace_id       TEXT NOT NULL REFERENCES workspaces(id),
  title              TEXT NOT NULL,
  script_path        TEXT NOT NULL,
  script_sha256      TEXT NOT NULL,
  runtime_tier       TEXT NOT NULL CHECK (runtime_tier IN ('pyodide_stdlib', 'sandbox_scipy', 'sandbox_gpu')),
  fundamental_limit  TEXT NOT NULL,
  theme_id           TEXT NOT NULL,
  subtheme_id        TEXT NOT NULL,
  seed               INTEGER NOT NULL DEFAULT 42,
  status             TEXT NOT NULL,
  plain_verdict      TEXT NOT NULL,
  disproof_condition TEXT NOT NULL,
  metrics            TEXT NOT NULL,
  sliders            TEXT NOT NULL DEFAULT '[]',
  expected_behavior  TEXT NOT NULL DEFAULT '',
  linked_signal_ids  TEXT NOT NULL DEFAULT '[]'
);

CREATE TABLE IF NOT EXISTS disproof_runs (
  id            TEXT PRIMARY KEY,
  experiment_id TEXT NOT NULL REFERENCES disproof_experiments(id),
  triggered_by  TEXT NOT NULL,
  params        TEXT NOT NULL,
  seed          INTEGER NOT NULL DEFAULT 42,
  status        TEXT NOT NULL CHECK (status IN ('PASSED', 'FALSIFIED', 'ERROR', 'TIMEOUT')),
  plain_verdict TEXT NOT NULL,
  metrics       TEXT NOT NULL,
  plot_series   TEXT,
  runtime_ms    INTEGER NOT NULL,
  created_at    TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS meaning_reviews (
  id              TEXT PRIMARY KEY,
  signal_id       TEXT NOT NULL REFERENCES signal_atoms(id),
  reviewer_id     TEXT NOT NULL,
  decision        TEXT NOT NULL CHECK (decision IN ('accept', 'revise', 'reject')),
  note            TEXT NOT NULL,
  disproof_run_id TEXT,
  created_at      TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS trend_snapshots (
  id            TEXT PRIMARY KEY,
  workspace_id  TEXT NOT NULL REFERENCES workspaces(id),
  total_signals INTEGER NOT NULL,
  arena_counts  TEXT NOT NULL,
  limit_counts  TEXT NOT NULL,
  payload_json  TEXT NOT NULL,
  created_at    TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS transfer_attempts (
  id          TEXT PRIMARY KEY,
  user_id     TEXT NOT NULL,
  signal_id   TEXT NOT NULL REFERENCES signal_atoms(id),
  user_answer TEXT NOT NULL,
  grade       TEXT NOT NULL CHECK (grade IN ('strong', 'partial', 'misconception')),
  interval_d  INTEGER NOT NULL DEFAULT 1,
  next_review TEXT NOT NULL,
  created_at  TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS advisor_sessions (
  id                 TEXT PRIMARY KEY,
  workspace_id       TEXT NOT NULL REFERENCES workspaces(id),
  user_id            TEXT NOT NULL,
  problem_statement  TEXT NOT NULL,
  primary_limit      TEXT NOT NULL,
  secondary_limits   TEXT NOT NULL,
  cited_signal_ids   TEXT NOT NULL,
  response_json      TEXT NOT NULL,
  created_at         TEXT NOT NULL DEFAULT (datetime('now'))
);
"""


def get_db_path() -> Path:
    env_p = os.environ.get("SIGNAL_OS_DB_PATH")
    return Path(env_p) if env_p else DEFAULT_DB_PATH


def get_conn(db_path: Path | None = None) -> sqlite3.Connection:
    path = db_path or get_db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db(db_path: Path | None = None) -> None:
    conn = get_conn(db_path)
    try:
        conn.executescript(SCHEMA_SQL)
        conn.execute(
            """
            INSERT OR IGNORE INTO workspaces (id, slug, tier, name, git_repos)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                "ws-default",
                "personal",
                "personal",
                "First-Principles Signal OS (10-Repo Corpus)",
                json.dumps(["mehtama1234/eigensteve-concepts-research"]),
            ),
        )
        conn.commit()
    finally:
        conn.close()
