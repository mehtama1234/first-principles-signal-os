# First-Principles Signal OS

One verifiable knowledge graph powering **5 focused products** built on [`@mehtama1234/signal-desk-ui`](https://github.com/mehtama1234/signal-desk-ui) (v0.4.0) and seeded directly from the 10-repository corpus (`182` validated signals, `26/26` subthemes, `14` deterministic Disproof Lab benchmarks):

1. **Frontier Signal Radar** — Bottleneck Heatmap (Arena × Fundamental Limit), `2026-11 → 2026-12` Pulse Diffs (`6` gaps closed → `0` remaining), and RFC-001 Cross-Domain Limit Bridges.
2. **Bottleneck & Architecture Advisor** — 4-stage grounded diagnostic engine (Limit Classifier + Cross-Domain Retriever + Coupled-Limit Tradeoff Detector + Zero-Hallucination DB Citation Verifier, verified against 8 Golden Eval cases).
3. **Executable Disproof Lab** — SHA-256-allowlisted isolated runner + RFC-001 interactive Break-Point Sweep curves.
4. **First-Principles Learning & Transfer Academy** — 3-Layer Signal Explorer (Everyday Words First → 5-Rung Why-Ladder → Analogy & Break-Point → Precise Terms) + Recall-First SM-2 Transfer Gym.
5. **Meaning-Review & Publishing OS** — Prioritized human review queue (`Disproof-Lab Verified First`) enforcing the hard database invariant `CHECK (claims_allowed = 0 OR review_status = 'verified')`.

## Quick Start

```bash
# 1. Seed SQLite from eigensteve-concepts-research (182 signals + 14 Disproof Lab benchmarks)
make seed

# 2. Run full backend + frontend verification (pytest + tsc + vite build)
make check

# 3. Start API (port 8000) and Web UI (port 5173)
make api
make web
```
