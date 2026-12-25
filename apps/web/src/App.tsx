import React, { Suspense, useEffect, useState } from 'react';
import '@house/design-kit/fonts.css';
import {
  BandFigure,
  BoundaryNote,
  Button,
  OpeningBand,
  StatusTag,
  UnitSquares,
} from '@house/design-kit';
import { PanelBoundary } from '@house/design-kit/editor';
import { api, AdvisorResponse, CourseCatalog, ExperimentItem, FrontierLandscapeData, LibraryPillar, SignalAtom } from './api';
import { CommandPalette, PaletteAction } from './components/CommandPalette';
import { DeepWhyLadder } from './components/DeepWhyLadder';
import { LimitIllustration } from './components/LimitIllustration';

const LibraryView = React.lazy(() => import('./views/LibraryView').then((m) => ({ default: m.LibraryView })));
const RadarView = React.lazy(() => import('./views/RadarView').then((m) => ({ default: m.RadarView })));
const AdvisorView = React.lazy(() => import('./views/AdvisorView').then((m) => ({ default: m.AdvisorView })));
const LabView = React.lazy(() => import('./views/LabView').then((m) => ({ default: m.LabView })));

type ProductTab = 'library' | 'radar' | 'advisor' | 'lab' | 'learn' | 'review';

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

function parseHashTab(): ProductTab {
  const h = window.location.hash.replace(/^#\/?/, '') as ProductTab;
  return (['library', 'radar', 'advisor', 'lab', 'learn', 'review'] as ProductTab[]).includes(h) ? h : 'library';
}

export function App() {
  const [tab, setTabState] = useState<ProductTab>(parseHashTab);
  const [themeMode, setThemeMode] = useState<'light' | 'dark'>('light');
  const [paletteOpen, setPaletteOpen] = useState(false);

  const [health, setHealth] = useState<{ signals: number; experiments: number; verified_claims: number } | null>(null);
  const [courses, setCourses] = useState<CourseCatalog | null>(null);
  const [selectedRepo, setSelectedRepo] = useState('eigensteve-concepts-research');
  const [pillars, setPillars] = useState<LibraryPillar[]>([]);
  const [driveUrl, setDriveUrl] = useState('');
  const [selectedSlug, setSelectedSlug] = useState('svd-low-rank-coordinates');

  // Product 1
  const [radar, setRadar] = useState<any>(null);
  const [diff, setDiff] = useState<any>(null);
  const [bridges, setBridges] = useState<any[]>([]);
  const [landscape, setLandscape] = useState<FrontierLandscapeData | null>(null);

  // Product 2
  const [problem, setProblem] = useState(
    'We compressed our 400,000-cell fluid combustion solver down to 15 POD modes, yet every timestep is still almost as slow as the full CFD solver because we have to reconstruct the full mesh to evaluate nonlinear reaction terms.'
  );
  const [diagnosis, setDiagnosis] = useState<AdvisorResponse | null>(null);
  const [advisorBusy, setAdvisorBusy] = useState(false);

  // Product 3
  const [exps, setExps] = useState<ExperimentItem[]>([]);
  const [labLimit, setLabLimit] = useState('');
  const [runResults, setRunResults] = useState<Record<string, any>>({});
  const [sweepResults, setSweepResults] = useState<Record<string, any>>({});

  // Product 4
  const [signals, setSignals] = useState<SignalAtom[]>([]);
  const [selectedSig, setSelectedSig] = useState<SignalAtom | null>(null);
  const [searchQ, setSearchQ] = useState('');
  const [filterArena, setFilterArena] = useState('');
  const [filterLimit, setFilterLimit] = useState('');
  const [labOnly, setLabOnly] = useState(false);
  const [puzzle, setPuzzle] = useState<any>(null);
  const [puzzleAns, setPuzzleAns] = useState('');
  const [puzzleRubric, setPuzzleRubric] = useState<any>(null);

  // Product 5
  const [queue, setQueue] = useState<SignalAtom[]>([]);
  const [queueMode, setQueueMode] = useState('lab_first');
  const [reviewer, setReviewer] = useState('human-reviewer');
  const [toast, setToast] = useState('');

  const setTab = (next: ProductTab) => {
    setTabState(next);
    window.location.hash = `#/${next}`;
  };

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', themeMode);
  }, [themeMode]);

  useEffect(() => {
    const onHash = () => setTabState(parseHashTab());
    const onKey = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setPaletteOpen((v) => !v);
      }
    };
    window.addEventListener('hashchange', onHash);
    window.addEventListener('keydown', onKey);
    return () => {
      window.removeEventListener('hashchange', onHash);
      window.removeEventListener('keydown', onKey);
    };
  }, []);

  const refreshHealth = () => api.health().then(setHealth).catch(() => {});

  useEffect(() => {
    refreshHealth();
    api.courses().then(setCourses).catch(() => {});
    api.library().then((lib) => {
      setPillars(lib.pillars);
      setDriveUrl(lib.drive_folder_url);
      if (lib.pillars.length) setSelectedSlug(lib.pillars[0].slug);
    }).catch(() => {});
    api.radar('2026-12').then(setRadar).catch(() => {});
    api.diff('2026-11', '2026-12').then(setDiff).catch(() => {});
    api.bridges().then((r) => setBridges(r.bridges)).catch(() => {});
    api.landscape().then(setLandscape).catch(() => {});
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
        page_size: '250',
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

  // Keyboard shortcuts (A / V / X) for top card in Product 5 Meaning-Review Queue
  useEffect(() => {
    if (tab !== 'review' || paletteOpen) return;
    const onKey = (e: KeyboardEvent) => {
      if (['INPUT', 'TEXTAREA', 'SELECT'].includes((e.target as HTMLElement)?.tagName)) return;
      const head = queue[0];
      if (!head) return;
      const k = e.key.toLowerCase();
      if (k === 'a') handleReview(head.id, 'accept');
      else if (k === 'v') handleReview(head.id, 'revise');
      else if (k === 'x') handleReview(head.id, 'reject');
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [tab, queue, paletteOpen, reviewer]);

  const showToast = (msg: string) => {
    setToast(msg);
    setTimeout(() => setToast(''), 2500);
  };

  const handleDiagnose = async () => {
    setAdvisorBusy(true);
    try {
      setDiagnosis(await api.diagnose(problem));
    } finally {
      setAdvisorBusy(false);
    }
  };

  const handleRunExp = async (expId: string) => {
    const res = await api.runDisproof(expId);
    setRunResults((prev) => ({ ...prev, [expId]: res }));
    showToast(`${expId}: ${res.status} (${res.runtime_ms}ms)`);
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
    setPuzzle(await api.nextPuzzle(filterLimit, filterArena));
  };

  const handleReview = async (signalId: string, decision: 'accept' | 'revise' | 'reject') => {
    await api.submitReview(signalId, decision, reviewer, `${decision}ed in Signal OS Review Workbench`);
    refreshHealth();
    const updated = await api.reviewQueue(queueMode);
    setQueue(updated.items);
    showToast(`Recorded ${decision} for ${signalId}`);
  };

  const handlePaletteSelect = (item: PaletteAction) => {
    if (item.kind === 'view') {
      setTab(item.id as ProductTab);
    } else if (item.kind === 'course') {
      setSelectedRepo(item.id);
      setTab('library');
    } else if (item.kind === 'pillar') {
      setSelectedRepo('eigensteve-concepts-research');
      setSelectedSlug(item.id);
      setTab('library');
    } else if (item.kind === 'lab') {
      setLabLimit('');
      setTab('lab');
      handleSweepExp(item.id);
    } else if (item.kind === 'signal') {
      const hit = signals.find((s) => s.id === item.id);
      if (hit) setSelectedSig(hit);
      setTab('learn');
    }
  };

  return (
    <div>
      <OpeningBand
        kicker="First-Principles Signal OS · Plain-Language Guide to Physics, Control & AI"
        title={
          <>
            Deep Principles in <em>Plain Everyday Words</em>
          </>
        }
        dek={`No advanced math required. Read ${pillars.length || 9} plain-language white papers and interactive slide decks, explore ${courses?.total_courses ?? 41} course guides, test ideas in live Python checks, and see why real engineering methods work—and exactly where they break.`}
        figure={
          <BandFigure
            value={String(health?.signals ?? 183)}
            picture={
              <UnitSquares
                onDark
                size="band"
                title="183 grounded ideas across courses and research"
                unit={['idea', 'ideas']}
                groups={[
                  { label: 'Course Guides', count: radar?.arena_counts?.course ?? 148 },
                  {
                    label: 'Research & Industry',
                    count:
                      (radar?.arena_counts?.academia ?? 17) +
                      (radar?.arena_counts?.industrial_lab ?? 10) +
                      (radar?.arena_counts?.industry ?? 8),
                  },
                ]}
                legend={false}
              />
            }
          />
        }
      />

      <div className="sos-shell">
        <div className="sos-topbar">
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.45rem', alignItems: 'center' }}>
            <StatusTag kind="reading" />
            <span className="sos-pill sos-pill-accent">{pillars.length} plain white papers</span>
            <span className="sos-pill sos-pill-accent">{courses?.total_courses ?? 41} course guides</span>
            <span className="sos-pill sos-pill-accent">{health?.signals ?? 183} tested ideas</span>
            <span className="sos-pill sos-pill-accent">{health?.experiments ?? 14} live lab tests</span>
            <span className="sos-pill sos-pill-verified">{health?.verified_claims ?? 0} human-approved</span>
          </div>
          <div style={{ display: 'flex', gap: '0.45rem', alignItems: 'center', flexWrap: 'wrap' }}>
            <a
              href="./decks/frontier-keynote.html"
              className="sos-nav-btn"
              style={{ textDecoration: 'none', background: 'var(--sos-accent)', color: '#fff', borderColor: 'var(--sos-accent)', fontWeight: 600 }}
            >
              Frontier &amp; Startup Keynote ↗
            </a>
            <a href="./decks/index.html" className="sos-nav-btn" style={{ textDecoration: 'none' }}>
              9-Pillar Deck ↗
            </a>
            <a href="./guide/index.html" className="sos-nav-btn" style={{ textDecoration: 'none' }}>
              Overview ↗
            </a>
            <a href="./guide/evidence.html" className="sos-nav-btn" style={{ textDecoration: 'none' }}>
              Source Proof ↗
            </a>
            <button className="sos-nav-btn" onClick={() => setPaletteOpen(true)}>
              Search <span className="sos-kbd">⌘K</span>
            </button>
            <button
              className="sos-nav-btn"
              onClick={() => setThemeMode((m) => (m === 'light' ? 'dark' : 'light'))}
            >
              {themeMode === 'light' ? 'Dark Mode' : 'Paper Mode'}
            </button>
          </div>
        </div>

        {toast && (
          <div className="sos-pill sos-pill-verified" style={{ marginBottom: '0.6rem' }}>
            {toast}
          </div>
        )}

        <nav className="sos-nav" aria-label="Platform Surfaces">
          {(
            [
              ['library', '0 · White Papers & Courses'],
              ['radar', '1 · Topics & Solution Map'],
              ['advisor', '2 · Problem Solver'],
              ['lab', '3 · Interactive Lab Checks'],
              ['learn', '4 · Practice & Explorer'],
              ['review', '5 · Human Review Gate'],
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

        <PanelBoundary title={tab}>
          <Suspense fallback={<div className="sos-card">Loading {tab} surface…</div>}>
            {tab === 'library' && (
              <LibraryView
                pillars={pillars}
                driveFolderUrl={driveUrl}
                selectedSlug={selectedSlug}
                onSelectSlug={setSelectedSlug}
                courses={courses}
                selectedRepo={selectedRepo}
                onSelectRepo={setSelectedRepo}
                onJumpToLab={(lim) => {
                  setLabLimit(lim);
                  setTab('lab');
                }}
              />
            )}

            {tab === 'radar' && (
              <RadarView
                radar={radar}
                diff={diff}
                bridges={bridges}
                landscape={landscape}
                onJumpToExplorer={(opts) => {
                  setFilterArena(opts.arena ?? '');
                  setFilterLimit(opts.limit ?? '');
                  setTab('learn');
                }}
                onSelectSignalId={(id) => {
                  const hit = signals.find((s) => s.id === id);
                  if (hit) setSelectedSig(hit);
                  setTab('learn');
                }}
                onJumpToSurvey={(slug) => {
                  setSelectedRepo('eigensteve-concepts-research');
                  setSelectedSlug(slug);
                  setTab('library');
                }}
                onJumpToLab={() => setTab('lab')}
              />
            )}

            {tab === 'advisor' && (
              <AdvisorView
                problem={problem}
                onChangeProblem={setProblem}
                diagnosis={diagnosis}
                busy={advisorBusy}
                onRun={handleDiagnose}
                onJumpToLab={(lim) => {
                  setLabLimit(lim);
                  setTab('lab');
                }}
              />
            )}

            {tab === 'lab' && (
              <LabView
                experiments={exps}
                labLimit={labLimit}
                onChangeLimit={setLabLimit}
                runResults={runResults}
                sweepResults={sweepResults}
                onRunExp={handleRunExp}
                onSweepExp={handleSweepExp}
              />
            )}
          </Suspense>

          {tab === 'learn' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
              {puzzle && (
                <div className="sos-card sos-card-subtle">
                  <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.5rem' }}>
                    <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap' }}>
                      <span className="sos-pill sos-pill-accent">Recall-First SM-2 Transfer Gym</span>
                      <span className="sos-pill">{puzzle.fundamental_limit}</span>
                      <span className={puzzle.claims_allowed ? 'sos-pill sos-pill-verified' : 'sos-pill sos-pill-draft'}>
                        {puzzle.claims_allowed ? 'Verified Claim' : 'Draft'}
                      </span>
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

              <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
                <input className="sos-input" style={{ flex: 1, minWidth: 200 }} value={searchQ} onChange={(e) => setSearchQ(e.target.value)} placeholder="Filter 182 signals..." />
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
                  <div className="sos-mono sos-muted">Showing {signals.length} signals</div>
                  {signals.map((s) => (
                    <button
                      key={s.id}
                      onClick={() => setSelectedSig(s)}
                      className="sos-card"
                      style={{
                        textAlign: 'left',
                        cursor: 'pointer',
                        borderColor: selectedSig?.id === s.id ? 'var(--sos-accent)' : undefined,
                        padding: '0.65rem 0.8rem',
                      }}
                    >
                      <div style={{ fontWeight: 600, fontSize: '0.86rem' }}>{s.title}</div>
                      <div className="sos-mono sos-muted" style={{ marginTop: '0.2rem' }}>
                        {s.arena} · {s.fundamental_limit} {s.disproof_receipt ? '· Lab PASSED' : ''}
                      </div>
                    </button>
                  ))}
                </div>

                <div className="sos-card">
                  {!selectedSig ? (
                    <p className="sos-muted">Select a signal to read its 3-Layer MML brief.</p>
                  ) : (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem' }}>
                        <span className="sos-pill sos-pill-accent">{ARENA_LABELS[selectedSig.arena]}</span>
                        <span className="sos-pill">{selectedSig.fundamental_limit}</span>
                        <span className={selectedSig.claims_allowed ? 'sos-pill sos-pill-verified' : 'sos-pill sos-pill-draft'}>
                          {selectedSig.claims_allowed ? 'Verified Claim' : 'Draft · Awaiting Meaning Review'}
                        </span>
                        {selectedSig.disproof_receipt && (
                          <span className="sos-pill sos-pill-verified">Disproof Lab: {selectedSig.disproof_receipt.status}</span>
                        )}
                      </div>
                      <h2 style={{ margin: 0 }}>{selectedSig.title}</h2>
                      <div className="sos-mono sos-muted">{selectedSig.org} · {selectedSig.date} · {selectedSig.subtheme_key}</div>
                      <LimitIllustration limit={selectedSig.fundamental_limit} compact />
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
                      <DeepWhyLadder
                        whyLadder={selectedSig.why_ladder}
                        limit={selectedSig.fundamental_limit}
                      />
                      <div>
                        <h3 style={{ margin: '0.2rem 0' }}>Hard Boundary &amp; Evidence Scope</h3>
                        <BoundaryNote>
                          {selectedSig.mml.layer_3.evidence.evidence_boundaries}
                        </BoundaryNote>
                      </div>
                      <div>
                        <h3 style={{ margin: '0.2rem 0' }}>Layer 3 — Precise Terms &amp; Provenance</h3>
                        <ul style={{ margin: '0.25rem 0', paddingLeft: '1.2rem', fontSize: '0.85rem' }}>
                          {selectedSig.mml.layer_3.precise_terms.map((pt, idx) => (
                            <li key={idx}><strong>{pt.term}:</strong> {pt.plain_meaning}</li>
                          ))}
                        </ul>
                        <div className="sos-mono sos-muted" style={{ marginTop: '0.35rem' }}>Source: {selectedSig.source}</div>
                      </div>
                    </div>
                  )}
                </div>
              </div>
            </div>
          )}

          {tab === 'review' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
              <div style={{ display: 'flex', gap: '0.6rem', flexWrap: 'wrap', alignItems: 'center' }}>
                <select className="sos-select" value={queueMode} onChange={(e) => setQueueMode(e.target.value)}>
                  <option value="lab_first">Disproof-Lab Verified First</option>
                  <option value="lab_only">Disproof-Lab Verified Only</option>
                  <option value="external_only">External Signals Only</option>
                </select>
                <input className="sos-input" value={reviewer} onChange={(e) => setReviewer(e.target.value)} placeholder="Reviewer name" />
                <span className="sos-mono sos-muted">
                  Keyboard shortcuts for top card: <span className="sos-kbd">A</span> Accept · <span className="sos-kbd">V</span> Revise · <span className="sos-kbd">X</span> Reject
                </span>
              </div>

              <div className="sos-grid-2">
                {queue.slice(0, 16).map((s, idx) => (
                  <div
                    key={s.id}
                    className="sos-card"
                    style={{
                      display: 'flex',
                      flexDirection: 'column',
                      gap: '0.5rem',
                      borderColor: idx === 0 ? 'var(--sos-accent)' : undefined,
                    }}
                  >
                    <div style={{ display: 'flex', justifyContent: 'space-between', gap: '0.4rem', flexWrap: 'wrap' }}>
                      <span className="sos-pill sos-pill-accent">{idx === 0 ? 'ACTIVE · ' : ''}{s.arena} · {s.fundamental_limit}</span>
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
                      <Button variant="primary" onClick={() => handleReview(s.id, 'accept')}>Accept (A)</Button>
                      <Button onClick={() => handleReview(s.id, 'revise')}>Revise (V)</Button>
                      <Button onClick={() => handleReview(s.id, 'reject')}>Reject (X)</Button>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </PanelBoundary>
      </div>

      <CommandPalette
        open={paletteOpen}
        onClose={() => setPaletteOpen(false)}
        courses={courses?.courses ?? []}
        pillars={pillars}
        signals={signals}
        experiments={exps}
        onSelect={handlePaletteSelect}
      />
    </div>
  );
}
