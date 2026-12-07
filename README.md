# First-Principles Signal OS

One verifiable knowledge graph powering **6 flagship surfaces** built on [`@mehtama1234/signal-desk-ui`](https://github.com/mehtama1234/signal-desk-ui) (v0.4.0 — `/core`, `/charts`, `/editor`, `fonts.css`) and seeded directly from the 10-repository corpus (`182` validated signals, `26/26` subthemes, `8` deep surveys, `8` pure-Python Zero-GPU labs, `14` deterministic Disproof Lab benchmarks, and `24` synced NotebookLM Drive files):

0. **Observatory & Editorial Reading Room** — All 8 deep surveys rendered via `MarkdownNote`, Zero-GPU lab proofs, 1-click Copy NotebookLM Host Prompt, and direct Google Drive folder access.
1. **Frontier Signal Radar** — `HeatGrid` (Arena × Fundamental Limit), `2026-11 → 2026-12` Pulse Diffs (`6` gaps closed → `0` remaining), and RFC-001 Cross-Domain Limit Bridges.
2. **Bottleneck & Architecture Advisor** — 4-stage grounded diagnostic engine (Limit Classifier + Cross-Domain Retriever + Coupled-Limit Tradeoff Detector + Zero-Hallucination DB Citation Verifier, verified against 8 Golden Eval cases), visual `BlueprintFlowDiagram`, and 1-click Print/PDF Architecture Brief.
3. **Executable Disproof Lab** — SHA-256-allowlisted isolated runner, interactive `lab_sliders.json` range controls, and `LineChart` Break-Point Sweep curves.
4. **First-Principles Learning & Transfer Academy** — 3-Layer Signal Explorer (Everyday Words First → 5-Rung Why-Ladder → Analogy & Break-Point → Precise Terms) + Recall-First SM-2 Transfer Gym.
5. **Meaning-Review & Publishing OS** — Keyboard-driven human review queue (`A` Accept / `V` Revise / `X` Reject, `Disproof-Lab Verified First`) enforcing the hard database invariant `CHECK (claims_allowed = 0 OR review_status = 'verified')`.

### Global UX & Deployment
- **`Cmd+K` / `Ctrl+K` Command Palette** — Instant jump across all 6 surfaces, 8 deep surveys, 182 signals, and 14 Disproof Lab experiments.
- **Editorial Paper / Deep Charcoal Theme Toggle** — Light and dark reading modes with full `@media print` brief layout.
- **URL Hash Routing & Zero-Backend Fallback** — Deep-linkable routes (`#/library`, `#/radar`, `#/advisor`, `#/lab`, `#/learn`, `#/review`) with automatic fallback to `apps/web/public/static-bundle.json` for zero-backend GitHub Pages deployment.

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
