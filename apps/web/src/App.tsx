import React, { useEffect, useState } from 'react';
import '@mehtama1234/signal-desk-ui/fonts.css';
import {
  BandFigure,
  BoundaryNote,
  Button,
  OpeningBand,
  StatusTag,
  UnitSquares,
} from '@mehtama1234/signal-desk-ui';
import { api, AdvisorResponse, ExperimentItem, SignalAtom } from './api';

type ProductTab = 'radar' | 'advisor' | 'lab' | 'learn' | 'review';

const LIMITS = [
  'information',
  'waiting_or_movement',
  'feedback_or_delay',
  'sample_support',
  'boundary_constraint',
  'incentive_or_proxy_gap',
];

const ARENAS = ['course', 'academia', 'industrial_lab', 'industry'] as const;
const ARENA_LABELS: Record<string, string> = {
  course: 'Course Foundation',
  academia: 'Academia',
  industrial_lab: 'Industrial Lab',
  industry: 'Industry Production',
};

const ADVISOR_PRESETS = [
  'We compressed our 400,000-cell fluid combustion solver down to 15 POD modes, yet every timestep is still almost as slow as the full CFD solver because we have to reconstruct the full mesh to evaluate nonlinear reaction terms.',
  'When we tighten our drone attitude feedback loop to reject slow wind gusts, mid-frequency gyro vibrations suddenly amplify violently and the loop becomes fragile.',
  'Our navigation filter reports 1-meter certainty while the vehicle has drifted 50 meters off course under small unmodeled wind forces, because we assumed our Newton physics model was exact with Q=0.',
  'Our offline RL policy looks amazing in our learned reward model during training, but collapses in real deployment because it exploits out-of-distribution actions that hack the proxy reward.',
];

function EpistemicPill({ claimsAllowed, status }: { claimsAllowed: boolean; status: string }) {
  return claimsAllowed ? (
    <span className="sos-pill sos-pill-verified">Verified Claim</span>
  ) : (
    <span className="sos-pill sos-pill-draft">Draft · {status.replace(/_/g, ' ')}</span>
  );
}

function SweepSvg({ points, label }: { points: { x: number; baseline: number; method: number }[]; label: string }) {
  if (!points.length) return null;
  const w = 420;
  const h = 140;
  const pad = 24;
  const maxY = Math.max(...points.flatMap((p) => [p.baseline, p.method]), 1e-6);
  const minX = points[0].x;
  const maxX = points[points.length - 1].x || 1;
  const sx = (x: number) => pad + ((x - minX) / Math.max(maxX - minX, 1e-6)) * (w - 2 * pad);
  const sy = (y: number) => h - pad - (y / maxY) * (h - 2 * pad);
  const baseLine = points.map((p) => `${sx(p.x)},${sy(p.baseline)}`).join(' ');
  const methLine = points.map((p) => `${sx(p.x)},${sy(p.method)}`).join(' ');
  return (
    <div style={{ marginTop: '0.6rem' }}>
      <div className="sos-mono" style={{ marginBottom: '0.25rem', color: '#5c534a' }}>
        Break-Point Sweep — {label} (dashed = baseline, terracotta = SOTA method)
      </div>
      <svg viewBox={`0 0 ${w} ${h}`} style={{ width: '100%', maxWidth: 460, height: 140, background: '#faf8f4', borderRadius: 6, border: '1px solid #e2dbd0' }}>
        <polyline fill="none" stroke="#8a7f74" strokeWidth="2" strokeDasharray="4 3" points={baseLine} />
        <polyline fill="none" stroke="#9a4a22" strokeWidth="2.5" points={methLine} />
        {points.map((p, idx) => (
          <circle key={idx} cx={sx(p.x)} cy={sy(p.method)} r="3" fill="#9a4a22" />
        ))}
      </svg>
    </div>
  );
}

export function App() {
  const [tab, setTab] = useState<ProductTab>('radar');
  const [health, setHealth] = useState<{ signals: number; experiments: number; verified_claims: number } | null>(null);

  // Product 1: Radar state
  const [radar, setRadar] = useState<any>(null);
  const [diff, setDiff] = useState<any>(null);
  const [bridges, setBridges] = useState<any[]>([]);

  // Product 2: Advisor state
  const [problem, setProblem] = useState(ADVISOR_PRESETS[0]);
  const [diagnosis, setDiagnosis] = useState<AdvisorResponse | null>(null);
  const [advisorBusy, setAdvisorBusy] = useState(false);

  // Product 3: Disproof Lab state
  const [exps, setExps] = useState<ExperimentItem[]>([]);
  const [labLimit, setLabLimit] = useState('');
  const [runResults, setRunResults] = useState<Record<string, any>>({});
  const [sweepResults, setSweepResults] = useState<Record<string, any>>({});

  // Product 4: Learning & Explorer state
  const [signals, setSignals] = useState<SignalAtom[]>([]);
  const [selectedSig, setSelectedSig] = useState<SignalAtom | null>(null);
  const [searchQ, setSearchQ] = useState('');
  const [filterArena, setFilterArena] = useState('');
  const [filterLimit, setFilterLimit] = useState('');
  const [labOnly, setLabOnly] = useState(false);
  const [puzzle, setPuzzle] = useState<any>(null);
  const [puzzleAns, setPuzzleAns] = useState('');
  const [puzzleRubric, setPuzzleRubric] = useState<any>(null);

  // Product 5: Meaning Review state
  const [queue, setQueue] = useState<SignalAtom[]>([]);
  const [queueMode, setQueueMode] = useState('lab_first');
  const [reviewer, setReviewer] = useState('human-reviewer');

  const refreshHealth = () => api.health().then(setHealth).catch(() => {});

  useEffect(() => {
    refreshHealth();
    api.radar('2026-12').then(setRadar).catch(() => {});
    api.diff('2026-11', '2026-12').then(setDiff).catch(() => {});
    api.bridges().then((r) => setBridges(r.bridges)).catch(() => {});
    api.experiments().then((r) => setExps(r.experiments)).catch(() => {});
    api.nextPuzzle().then(setPuzzle).catch(() => {});
  }, []);

  useEffect(() => {
    api
      .signals({
        q: searchQ,
        arena: filterArena,
        limit: filterLimit,
        lab_verified_only: labOnly ? 'true' : '',
        page_size: '200',
      })
      .then((res) => {
        setSignals(res.items);
        if (!selectedSig && res.items.length) setSelectedSig(res.items[0]);
      })
      .catch(() => {});
  }, [searchQ, filterArena, filterLimit, labOnly]);

  useEffect(() => {
    api.reviewQueue(queueMode).then((r) => setQueue(r.items)).catch(() => {});
  }, [queueMode]);

  const jumpToExplorer = (opts: { arena?: string; limit?: string; q?: string }) => {
    setFilterArena(opts.arena ?? '');
    setFilterLimit(opts.limit ?? '');
    setSearchQ(opts.q ?? '');
    setTab('learn');
  };

  const handleDiagnose = async () => {
    setAdvisorBusy(true);
    try {
      const res = await api.diagnose(problem);
      setDiagnosis(res);
    } finally {
      setAdvisorBusy(false);
    }
  };

  const handleRunExp = async (expId: string) => {
    const res = await api.runDisproof(expId);
    setRunResults((prev) => ({ ...prev, [expId]: res }));
  };

  const handleSweepExp = async (expId: string) => {
    const res = await api.sweepDisproof(expId);
    setSweepResults((prev) => ({ ...prev, [expId]: res }));
  };

  const handleGradePuzzle = async (grade: 'strong' | 'partial' | 'misconception') => {
    if (!puzzle) return;
    const res = await api.submitAttempt(puzzle.signal_id, puzzleAns || '(recalled mentally)', grade);
    setPuzzleRubric(res.rubric);
  };

  const handleNextPuzzle = async () => {
    setPuzzleAns('');
    setPuzzleRubric(null);
    const next = await api.nextPuzzle(filterLimit, filterArena);
    setPuzzle(next);
  };

  const handleReview = async (signalId: string, decision: 'accept' | 'revise' | 'reject') => {
    await api.submitReview(signalId, decision, reviewer, `${decision}ed in Signal OS Review Workbench`);
    refreshHealth();
    const updated = await api.reviewQueue(queueMode);
    setQueue(updated.items);
  };

  return (
    <div>
      <OpeningBand
        kicker="First-Principles Signal OS · Built on @mehtama1234/signal-desk-ui"
        title={
          <>
            One Verifiable Knowledge Graph, <em>Five Focused Products</em>
          </>
        }
        dek="182 cross-repo signals across 10 repositories, 26/26 subthemes covered, 14 deterministic Disproof Lab benchmarks, and hard human Meaning-Review governance."
        figure={
          <BandFigure
            value={String(health?.signals ?? 182)}
            picture={
              <UnitSquares
                onDark
                size="band"
                title="182 signals across 4 arenas"
                unit={['signal', 'signals']}
                groups={[
                  { label: 'Course', count: radar?.arena_counts?.course ?? 148 },
                  { label: 'External SOTA', count: (radar?.arena_counts?.academia ?? 16) + (radar?.arena_counts?.industrial_lab ?? 10) + (radar?.arena_counts?.industry ?? 8) },
                ]}
                legend={false}
              />
            }
          />
        }
      />

      <div className="sos-shell">
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem', alignItems: 'center', marginBottom: '0.75rem' }}>
          <StatusTag kind="reading" />
          <span className="sos-pill sos-pill-accent">{health?.signals ?? 182} signals</span>
          <span className="sos-pill sos-pill-accent">{health?.experiments ?? 14}/14 Disproof Lab</span>
          <span className="sos-pill sos-pill-verified">{health?.verified_claims ?? 0} verified claims</span>
          <span className="sos-pill">26/26 subthemes · 0 gaps</span>
        </div>

        <nav className="sos-nav" aria-label="Five Products">
          {(
            [
              ['radar', '1 · Frontier Signal Radar'],
              ['advisor', '2 · Bottleneck & Architecture Advisor'],
              ['lab', '3 · Executable Disproof Lab'],
              ['learn', '4 · Learning & Transfer Academy'],
              ['review', '5 · Meaning-Review OS'],
            ] as [ProductTab, string][]
          ).map(([key, label]) => (
            <button
              key={key}
              className="sos-nav-btn"
              aria-current={tab === key ? 'page' : undefined}
              onClick={() => setTab(key)}
            >
              {label}
            </button>
          ))}
        </nav>

        {/* PRODUCT 1: FRONTIER SIGNAL RADAR */}
        {tab === 'radar' && radar && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1.15rem' }}>
            {diff && (
              <BoundaryNote>
                <strong>Pulse Diff ({diff.old_snapshot} → {diff.new_snapshot}):</strong>{' '}
                +{diff.total_delta} new signals · Coverage gaps dropped from <strong>{diff.old_gap_count}</strong> to{' '}
                <strong>{diff.new_gap_count}</strong> (100% of 26 subthemes now have external arena coverage).
              </BoundaryNote>
            )}

            <div className="sos-card">
              <h2 style={{ marginTop: 0 }}>Bottleneck Heatmap (Arena × Fundamental Limit)</h2>
              <p className="sos-mono" style={{ color: '#5c534a' }}>Click any count to jump directly into those signals in Product 4.</p>
              <div style={{ overflowX: 'auto' }}>
                <table className="sos-table">
                  <thead>
                    <tr>
                      <th>Arena</th>
                      {LIMITS.map((l) => (
                        <th key={l} className="sos-mono">{l}</th>
                      ))}
                      <th>Total</th>
                    </tr>
                  </thead>
                  <tbody>
                    {ARENAS.map((a) => (
                      <tr key={a}>
                        <td><strong>{ARENA_LABELS[a]}</strong></td>
                        {LIMITS.map((l) => {
                          const cnt = radar.arena_limit_matrix?.[a]?.[l] ?? 0;
                          return (
                            <td key={l} className="sos-mono">
                              <button
                                style={{ background: 'none', border: 'none', cursor: 'pointer', textDecoration: cnt ? 'underline' : 'none', color: cnt ? '#9a4a22' : '#999', fontWeight: cnt ? 700 : 400 }}
                                onClick={() => jumpToExplorer({ arena: a, limit: l })}
                              >
                                {cnt}
                              </button>
                            </td>
                          );
                        })}
                        <td className="sos-mono"><strong>{radar.arena_counts?.[a] ?? 0}</strong></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            <div className="sos-card">
              <h2 style={{ marginTop: 0 }}>RFC-001 Cross-Domain Fundamental Limit Bridges (6 Limits ↔ 10 Repos)</h2>
              <div className="sos-grid-3">
                {bridges.map((b) => (
                  <div key={b.limit} className="sos-card" style={{ background: '#faf8f4' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <span className="sos-pill sos-pill-accent">{b.limit}</span>
                      <span className="sos-mono"><strong>{b.total}</strong> signals</span>
                    </div>
                    <div style={{ fontSize: '0.82rem', marginTop: '0.5rem', color: '#5c534a' }}>
                      Repos ({Object.keys(b.repos).length}): {Object.keys(b.repos).slice(0, 4).join(', ')}
                      {Object.keys(b.repos).length > 4 ? '…' : ''}
                    </div>
                    <ul style={{ fontSize: '0.8rem', paddingLeft: '1.1rem', margin: '0.5rem 0 0' }}>
                      {b.examples.map((ex: any) => (
                        <li key={ex.id}>
                          <span className="sos-mono">[{ex.arena}]</span> {ex.title}
                        </li>
                      ))}
                    </ul>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* PRODUCT 2: BOTTLENECK & ARCHITECTURE ADVISOR */}
        {tab === 'advisor' && (
          <div className="sos-split">
            <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
              <h2 style={{ margin: 0 }}>Diagnose an Engineering Bottleneck</h2>
              <p style={{ margin: 0, fontSize: '0.86rem', color: '#5c534a' }}>
                Describe your real system failure mode. The Advisor diagnoses the active Fundamental Limit, surfaces coupled tradeoff risks, and returns strictly DB-verified SOTA mechanisms + runnable Disproof Tests.
              </p>
              <textarea
                className="sos-textarea"
                value={problem}
                onChange={(e) => setProblem(e.target.value)}
                placeholder="Describe your failure mode..."
              />
              <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                <Button variant="primary" onClick={handleDiagnose} disabled={advisorBusy}>
                  {advisorBusy ? 'Diagnosing…' : 'Run First-Principles Diagnosis'}
                </Button>
              </div>
              <div style={{ fontSize: '0.8rem', color: '#5c534a' }}>Quick presets from Golden Eval Suite:</div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.35rem' }}>
                {ADVISOR_PRESETS.map((p, idx) => (
                  <button
                    key={idx}
                    className="sos-nav-btn"
                    style={{ textAlign: 'left', borderRadius: 8, fontSize: '0.78rem' }}
                    onClick={() => setProblem(p)}
                  >
                    {p.slice(0, 95)}…
                  </button>
                ))}
              </div>
            </div>

            <div className="sos-card">
              {!diagnosis ? (
                <p style={{ color: '#5c534a' }}>Click <strong>Run First-Principles Diagnosis</strong> to inspect the grounded Architecture Blueprint.</p>
              ) : (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
                  <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem', alignItems: 'center' }}>
                    <span className="sos-pill sos-pill-accent">Primary Limit: {diagnosis.primary_limit}</span>
                    {diagnosis.secondary_limits.map((s) => (
                      <span key={s} className="sos-pill">Tradeoff: {s}</span>
                    ))}
                    <span className="sos-pill sos-pill-verified">
                      Ungrounded citations blocked: {diagnosis.ungrounded_citations_blocked}
                    </span>
                  </div>
                  <p style={{ margin: 0, fontSize: '0.92rem' }}>{diagnosis.plain_diagnosis}</p>
                  <h3 style={{ margin: '0.4rem 0 0' }}>Grounded SOTA Candidate Approaches</h3>
                  {diagnosis.candidate_approaches.map((a) => (
                    <div key={a.signal_id} className="sos-card" style={{ background: '#faf8f4' }}>
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem', marginBottom: '0.35rem' }}>
                        <span className="sos-pill sos-pill-accent">{a.arena}</span>
                        <EpistemicPill claimsAllowed={a.claims_allowed} status={a.review_status} />
                      </div>
                      <strong>{a.title}</strong> <span className="sos-mono">({a.org})</span>
                      <p style={{ fontSize: '0.85rem', margin: '0.4rem 0' }}><strong>Why it helps:</strong> {a.why_it_helps}</p>
                      <BoundaryNote>
                        <strong>Where it breaks:</strong> {a.where_it_breaks}
                      </BoundaryNote>
                      <p style={{ fontSize: '0.82rem', margin: '0.4rem 0 0', color: '#5c534a' }}>
                        <strong>Disproof test:</strong> {a.disproof_test}
                      </p>
                    </div>
                  ))}
                  {diagnosis.recommended_disproof_experiments.length > 0 && (
                    <div>
                      <h3 style={{ margin: '0.3rem 0' }}>Runnable Disproof Tests</h3>
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
                        {diagnosis.recommended_disproof_experiments.map((ex) => (
                          <Button key={ex.experiment_id} onClick={() => { setLabLimit(''); setTab('lab'); handleSweepExp(ex.experiment_id); }}>
                            Open {ex.experiment_id} →
                          </Button>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        )}

        {/* PRODUCT 3: EXECUTABLE DISPROOF LAB */}
        {tab === 'lab' && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div style={{ display: 'flex', gap: '0.75rem', alignItems: 'center', flexWrap: 'wrap' }}>
              <select className="sos-select" value={labLimit} onChange={(e) => setLabLimit(e.target.value)}>
                <option value="">All 6 Fundamental Limits ({exps.length} experiments)</option>
                {LIMITS.map((l) => (
                  <option key={l} value={l}>{l}</option>
                ))}
              </select>
              <span className="sos-mono" style={{ color: '#5c534a' }}>
                SHA-256 allowlisted · isolated subprocess · seed=42
              </span>
            </div>

            <div className="sos-grid-2">
              {exps
                .filter((e) => !labLimit || e.fundamental_limit === labLimit)
                .map((ex) => {
                  const liveRun = runResults[ex.id];
                  const sweep = sweepResults[ex.id];
                  return (
                    <div key={ex.id} className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.55rem' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.4rem' }}>
                        <div style={{ display: 'flex', gap: '0.35rem', flexWrap: 'wrap' }}>
                          <span className="sos-pill sos-pill-verified">{liveRun?.status ?? ex.status}</span>
                          <span className="sos-pill sos-pill-accent">{ex.fundamental_limit}</span>
                        </div>
                        <span className="sos-mono" style={{ color: '#5c534a' }}>sha256:{ex.script_sha256.slice(0, 10)}</span>
                      </div>
                      <h3 style={{ margin: 0 }}>{ex.title}</h3>
                      <p style={{ margin: 0, fontSize: '0.86rem' }}>{liveRun?.plain_verdict ?? ex.plain_verdict}</p>
                      <table className="sos-table">
                        <thead>
                          <tr><th>Metric</th><th>Baseline</th><th>Method</th><th>Verdict</th></tr>
                        </thead>
                        <tbody>
                          {(liveRun?.metrics ?? ex.metrics).map((m: any, i: number) => (
                            <tr key={i}>
                              <td>{m.label}</td>
                              <td className="sos-mono">{String(m.baseline)}</td>
                              <td className="sos-mono" style={{ fontWeight: 700, color: '#9a4a22' }}>{String(m.method)}</td>
                              <td>{m.improvement}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                      <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginTop: '0.25rem' }}>
                        <Button variant="primary" onClick={() => handleRunExp(ex.id)}>
                          Re-Run in Sandbox {liveRun ? `(${liveRun.runtime_ms}ms)` : ''}
                        </Button>
                        {ex.sliders.length > 0 && (
                          <Button onClick={() => handleSweepExp(ex.id)}>
                            Sweep to Break-Point
                          </Button>
                        )}
                      </div>
                      {sweep && sweep.points.length > 0 && (
                        <SweepSvg points={sweep.points} label={`${sweep.param_label} (${sweep.points[0].metric_label})`} />
                      )}
                    </div>
                  );
                })}
            </div>
          </div>
        )}

        {/* PRODUCT 4: LEARNING & TRANSFER ACADEMY */}
        {tab === 'learn' && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
            {/* Recall-First Transfer Gym */}
            {puzzle && (
              <div className="sos-card" style={{ background: '#faf8f4' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.5rem' }}>
                  <div>
                    <span className="sos-pill sos-pill-accent">Recall-First Transfer Gym</span>{' '}
                    <span className="sos-pill">{puzzle.fundamental_limit}</span>{' '}
                    <EpistemicPill claimsAllowed={puzzle.claims_allowed} status={puzzle.review_status} />
                  </div>
                  <Button onClick={handleNextPuzzle}>Next Puzzle →</Button>
                </div>
                <h3 style={{ margin: '0.5rem 0 0.25rem' }}>{puzzle.title}</h3>
                <p style={{ margin: '0 0 0.5rem' }}>{puzzle.puzzle}</p>
                <textarea
                  className="sos-textarea"
                  value={puzzleAns}
                  onChange={(e) => setPuzzleAns(e.target.value)}
                  placeholder="Write your mechanism-first answer before revealing the 3-tier rubric..."
                />
                <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginTop: '0.5rem' }}>
                  <Button variant="primary" onClick={() => handleGradePuzzle('strong')}>Submit &amp; Grade Strong</Button>
                  <Button onClick={() => handleGradePuzzle('partial')}>Partial</Button>
                  <Button onClick={() => handleGradePuzzle('misconception')}>Needs Work</Button>
                </div>
                {puzzleRubric && (
                  <div style={{ marginTop: '0.75rem', display: 'flex', flexDirection: 'column', gap: '0.35rem', fontSize: '0.85rem' }}>
                    <div><strong>Strong:</strong> {puzzleRubric.strong}</div>
                    <div><strong>Partial:</strong> {puzzleRubric.partial}</div>
                    <div><strong>Misconception:</strong> {puzzleRubric.misconception}</div>
                  </div>
                )}
              </div>
            )}

            {/* 3-Layer Signal Explorer */}
            <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
              <input className="sos-input" style={{ flex: 1, minWidth: 200 }} value={searchQ} onChange={(e) => setSearchQ(e.target.value)} placeholder="Search 182 signals..." />
              <select className="sos-select" value={filterArena} onChange={(e) => setFilterArena(e.target.value)}>
                <option value="">All Arenas</option>
                {ARENAS.map((a) => <option key={a} value={a}>{ARENA_LABELS[a]}</option>)}
              </select>
              <select className="sos-select" value={filterLimit} onChange={(e) => setFilterLimit(e.target.value)}>
                <option value="">All Limits</option>
                {LIMITS.map((l) => <option key={l} value={l}>{l}</option>)}
              </select>
              <label className="sos-pill" style={{ cursor: 'pointer' }}>
                <input type="checkbox" checked={labOnly} onChange={(e) => setLabOnly(e.target.checked)} /> Lab-verified only
              </label>
            </div>

            <div className="sos-split">
              <div className="sos-card sos-scroll">
                <div className="sos-mono" style={{ color: '#5c534a' }}>Showing {signals.length} signals</div>
                {signals.map((s) => (
                  <button
                    key={s.id}
                    onClick={() => setSelectedSig(s)}
                    className="sos-card"
                    style={{
                      textAlign: 'left',
                      cursor: 'pointer',
                      borderColor: selectedSig?.id === s.id ? '#9a4a22' : undefined,
                      padding: '0.65rem 0.8rem',
                    }}
                  >
                    <div style={{ fontWeight: 600, fontSize: '0.86rem' }}>{s.title}</div>
                    <div className="sos-mono" style={{ color: '#5c534a', marginTop: '0.2rem' }}>
                      {s.arena} · {s.fundamental_limit} {s.disproof_receipt ? '· Lab PASSED' : ''}
                    </div>
                  </button>
                ))}
              </div>

              <div className="sos-card">
                {!selectedSig ? (
                  <p>Select a signal to read its 3-Layer MML brief.</p>
                ) : (
                  <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem' }}>
                      <span className="sos-pill sos-pill-accent">{ARENA_LABELS[selectedSig.arena]}</span>
                      <span className="sos-pill">{selectedSig.fundamental_limit}</span>
                      <EpistemicPill claimsAllowed={selectedSig.claims_allowed} status={selectedSig.review_status} />
                      {selectedSig.disproof_receipt && (
                        <span className="sos-pill sos-pill-verified">Disproof Lab: {selectedSig.disproof_receipt.status}</span>
                      )}
                    </div>
                    <h2 style={{ margin: 0 }}>{selectedSig.title}</h2>
                    <div className="sos-mono" style={{ color: '#5c534a' }}>{selectedSig.org} · {selectedSig.date} · {selectedSig.subtheme_key}</div>

                    <div>
                      <h3 style={{ margin: '0.2rem 0' }}>Layer 1 — Everyday Words First</h3>
                      <div style={{ display: 'flex', gap: '0.35rem', flexWrap: 'wrap', marginBottom: '0.4rem' }}>
                        {selectedSig.mml.layer_1.everyday_words.map((w) => <span key={w} className="sos-pill">{w}</span>)}
                      </div>
                      <p style={{ margin: '0.25rem 0' }}><strong>Puzzle:</strong> {selectedSig.mml.layer_1.question_and_purpose}</p>
                      <p style={{ margin: '0.25rem 0' }}>{selectedSig.mml.layer_1.layer_1_plain_answer}</p>
                      <BoundaryNote>
                        <strong>Answer-changing condition:</strong> {selectedSig.mml.layer_1.answer_changing_condition}
                      </BoundaryNote>
                    </div>

                    <div>
                      <h3 style={{ margin: '0.2rem 0' }}>5-Rung Why-Ladder</h3>
                      <ol style={{ margin: '0.25rem 0', paddingLeft: '1.25rem', fontSize: '0.88rem' }}>
                        <li><strong>What changed:</strong> {selectedSig.why_ladder.what_changed}</li>
                        <li><strong>Why it helps:</strong> {selectedSig.why_ladder.why_it_helps}</li>
                        <li><strong>Why that matters ({selectedSig.why_ladder.fundamental_limit}):</strong> {selectedSig.why_ladder.why_that_matters}</li>
                        <li><strong>Simple picture:</strong> {selectedSig.why_ladder.simple_picture}</li>
                        <li><strong>Disproof test:</strong> {selectedSig.why_ladder.disproof_test}</li>
                      </ol>
                    </div>

                    <div>
                      <h3 style={{ margin: '0.2rem 0' }}>Layer 2 — Analogy &amp; Break-Point</h3>
                      <p style={{ margin: '0.25rem 0' }}>{selectedSig.mml.layer_2.familiar_situation}</p>
                      <BoundaryNote>
                        <strong>What the analogy does NOT preserve:</strong> {selectedSig.mml.layer_2.what_analogy_does_not_preserve}
                      </BoundaryNote>
                    </div>

                    <div>
                      <h3 style={{ margin: '0.2rem 0' }}>Layer 3 — Precise Terms &amp; Provenance</h3>
                      <ul style={{ margin: '0.25rem 0', paddingLeft: '1.2rem', fontSize: '0.85rem' }}>
                        {selectedSig.mml.layer_3.precise_terms.map((pt, idx) => (
                          <li key={idx}><strong>{pt.term}:</strong> {pt.plain_meaning}</li>
                        ))}
                      </ul>
                      <div className="sos-mono" style={{ color: '#5c534a', marginTop: '0.35rem' }}>Source: {selectedSig.source}</div>
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* PRODUCT 5: MEANING-REVIEW & PUBLISHING OS */}
        {tab === 'review' && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div style={{ display: 'flex', gap: '0.6rem', flexWrap: 'wrap', alignItems: 'center' }}>
              <select className="sos-select" value={queueMode} onChange={(e) => setQueueMode(e.target.value)}>
                <option value="lab_first">Disproof-Lab Verified First</option>
                <option value="lab_only">Disproof-Lab Verified Only</option>
                <option value="external_only">External Signals Only</option>
              </select>
              <input className="sos-input" value={reviewer} onChange={(e) => setReviewer(e.target.value)} placeholder="Reviewer name" />
              <span className="sos-mono" style={{ color: '#5c534a' }}>
                Accepting flips claims_allowed=true in DB and records immutable audit row.
              </span>
            </div>

            <div className="sos-grid-2">
              {queue.slice(0, 16).map((s) => (
                <div key={s.id} className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', gap: '0.4rem', flexWrap: 'wrap' }}>
                    <span className="sos-pill sos-pill-accent">{s.arena} · {s.fundamental_limit}</span>
                    {s.disproof_receipt && <span className="sos-pill sos-pill-verified">Lab PASSED</span>}
                  </div>
                  <strong>{s.title}</strong>
                  <div style={{ fontSize: '0.83rem' }}><strong>Disproof test:</strong> {s.why_ladder.disproof_test}</div>
                  {s.disproof_receipt && (
                    <div style={{ fontSize: '0.82rem', color: '#166534' }}>
                      <strong>Lab receipt:</strong> {s.disproof_receipt.plain_verdict}
                    </div>
                  )}
                  <BoundaryNote>{s.mml.layer_3.evidence.evidence_boundaries}</BoundaryNote>
                  <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', marginTop: '0.25rem' }}>
                    <Button variant="primary" onClick={() => handleReview(s.id, 'accept')}>Accept (Verify Claim)</Button>
                    <Button onClick={() => handleReview(s.id, 'revise')}>Needs Revision</Button>
                    <Button onClick={() => handleReview(s.id, 'reject')}>Reject</Button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
