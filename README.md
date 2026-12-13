# First-Principles Signal OS (v2.0)

One verifiable knowledge graph powering **6 flagship surfaces** built on [`@mehtama1234/signal-desk-ui`](https://github.com/mehtama1234/signal-desk-ui) (v0.4.0 — `/core`, `/charts`, `/editor`, `/flow`, `/agent`, `fonts.css`) unifying **35+ course & research repositories** (`411` MML packets, `92` deep surveys, `100+` pure-Python Zero-GPU labs, `182` cross-repo signals, `14` deterministic Disproof Lab benchmarks, and `24` synced NotebookLM Drive files):

0. **Universal Course Atlas & Split-Pane Reading Studio** — Browse all 35+ course repos with `SplitPane` side-by-side layout (`MarkdownNote` deep survey left | 5-Rung Why-Ladder, SHA-256 provenance, Zero-GPU lab metrics & NotebookLM prompt right).
1. **Frontier Signal Radar** — `HeatGrid` (Arena × Fundamental Limit), interactive `KnowledgeRings` cross-domain bridge graph with shortest-path finder, and `DiffViewer` visual Pulse Diff (`2026-11 → 2026-12`).
2. **Bottleneck & Architecture Advisor** — 4-stage grounded diagnostic engine rendered with `TaskProgress` + `MessageBubble` sentence-level DB-verified citation receipts, visual `BlueprintFlowDiagram`, and 1-click Print/PDF Architecture Brief.
3. **Executable Disproof Lab** — SHA-256-allowlisted isolated runner, interactive `lab_sliders.json` range controls, and `LineChart` Break-Point Sweep curves.
4. **First-Principles Learning & Transfer Academy** — 3-Layer Signal Explorer (Everyday Words First → 5-Rung Why-Ladder → Analogy & Break-Point → Precise Terms) + Recall-First Transfer Gym (fixed 7/2/1-day review intervals).
5. **Meaning-Review & Publishing OS** — Keyboard-driven human review queue (`A` Accept / `V` Revise / `X` Reject, `Disproof-Lab Verified First`) enforcing the hard database invariant `CHECK (claims_allowed = 0 OR review_status = 'verified')`.

### Global UX & Deployment
- **`Cmd+K` / `Ctrl+K` Command Palette** — Instant jump across all 35+ course repos, 6 surfaces, deep surveys, 182+ signals, and 14 Disproof Lab experiments.
- **Editorial Paper / Deep Charcoal Theme Toggle** — Light and dark reading modes with full `@media print` brief layout.
- **Route-Level Code-Splitting & GitHub Pages CI/CD** — `React.lazy` + `manualChunks` production bundle with automatic static fallback (`static-bundle.json` + lazy `courses/<repo>.json`) deployed via `.github/workflows/ci-pages.yml`.

## Quick Start

```bash
# 1. Seed SQLite from eigensteve-concepts-research (182 signals + 14 Disproof Lab benchmarks)
make seed

# 2. Export static JSON bundle for zero-backend GitHub Pages fallback
make bundle

# 3. Run full backend + frontend verification (pytest + tsc + vite build)
make check

# 4. Start API (port 8000) and Web UI (port 5173)
make api
make web
```
