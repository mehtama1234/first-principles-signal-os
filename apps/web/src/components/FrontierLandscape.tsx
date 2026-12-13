import React, { useMemo, useState } from 'react';
import { BoundaryNote, StatusTag } from '@mehtama1234/signal-desk-ui';
import { FrontierLandscapeData } from '../api';
import { LIMIT_META } from './LimitIllustration';

const ARENA_LABELS: Record<string, string> = {
  course: 'Course Foundation',
  academia: 'Academia',
  industrial_lab: 'Industrial Lab',
  industry: 'Industry Production',
};

export function FrontierLandscape({
  landscape,
  onSelectSignalId,
  onJumpToSurvey,
}: {
  landscape: FrontierLandscapeData | null;
  onSelectSignalId: (id: string) => void;
  onJumpToSurvey: (slug: string) => void;
}) {
  const [selectedTheme, setSelectedTheme] = useState<string>('ALL');
  const [arenaFilter, setArenaFilter] = useState<string>('ALL');
  const [limitFilter, setLimitFilter] = useState<string>('ALL');
  const [query, setQuery] = useState<string>('');
  const [expandedSub, setExpandedSub] = useState<Record<string, boolean>>({});

  const filteredThemes = useMemo(() => {
    if (!landscape) return [];
    const q = query.trim().toLowerCase();
    return landscape.themes
      .filter((t) => selectedTheme === 'ALL' || t.id === selectedTheme)
      .map((t) => {
        const subs = t.subthemes
          .map((sub) => {
            const matchedApproaches = sub.approaches.filter((a) => {
              if (arenaFilter !== 'ALL' && a.arena !== arenaFilter) return false;
              if (limitFilter !== 'ALL' && a.fundamental_limit !== limitFilter) return false;
              if (q) {
                const hay = `${t.label} ${sub.slug} ${sub.description} ${sub.research_problem} ${a.title} ${a.org} ${a.what_changed} ${a.why_it_helps}`.toLowerCase();
                if (!hay.includes(q)) return false;
              }
              return true;
            });
            return { ...sub, approaches: matchedApproaches };
          })
          .filter((sub) => sub.approaches.length > 0);
        return { ...t, subthemes: subs };
      })
      .filter((t) => t.subthemes.length > 0);
  }, [landscape, selectedTheme, arenaFilter, limitFilter, query]);

  if (!landscape) {
    return <div className="sos-card">Loading Topics, Subtopics &amp; Solution Approaches…</div>;
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.1rem' }}>
      {/* Header & Filter Controls */}
      <div className="sos-card">
        <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.55rem' }}>
          <div>
            <h3 style={{ margin: 0 }}>
              Complete Field Map: {landscape.total_themes} Topics → {landscape.total_subthemes} Subtopics → Research Problems &amp; Solution Approaches
            </h3>
            <p className="sos-muted" style={{ margin: '0.2rem 0 0', fontSize: '0.85rem' }}>
              Every topic and subtopic laid out in plain words: the core problem, the physical or data limit behind it, and how Course Foundations, Academia, Industrial Labs, and Industry Production solve it.
            </p>
          </div>
          <span className="sos-pill accent">{landscape.total_signals} grounded entries</span>
        </div>

        <div className="sos-row" style={{ gap: '0.5rem', flexWrap: 'wrap', marginBottom: '0.65rem' }}>
          <input
            className="sos-input"
            style={{ flex: '1 1 220px' }}
            placeholder="Search topic, subtopic, problem, or solution method..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
          <select className="sos-select" value={arenaFilter} onChange={(e) => setArenaFilter(e.target.value)}>
            <option value="ALL">All 4 Arenas</option>
            <option value="industry">Industry Production</option>
            <option value="industrial_lab">Industrial Lab</option>
            <option value="academia">Academia</option>
            <option value="course">Course Foundation</option>
          </select>
          <select className="sos-select" value={limitFilter} onChange={(e) => setLimitFilter(e.target.value)}>
            <option value="ALL">All 6 Fundamental Limits</option>
            {Object.entries(LIMIT_META).map(([k, m]) => (
              <option key={k} value={k}>
                {m.plainName} ({k})
              </option>
            ))}
          </select>
        </div>

        {/* 11-Topic Quick Selector Pills */}
        <div className="sos-row" style={{ flexWrap: 'wrap', gap: '0.35rem' }}>
          <button
            className={`sos-tab ${selectedTheme === 'ALL' ? 'active' : ''}`}
            style={{ fontSize: '0.78rem', padding: '0.28rem 0.6rem' }}
            onClick={() => setSelectedTheme('ALL')}
          >
            All {landscape.total_themes} Topics ({landscape.total_subthemes} subtopics)
          </button>
          {landscape.themes.map((t, idx) => (
            <button
              key={t.id}
              className={`sos-tab ${selectedTheme === t.id ? 'active' : ''}`}
              style={{ fontSize: '0.78rem', padding: '0.28rem 0.6rem' }}
              onClick={() => setSelectedTheme(t.id)}
            >
              {idx + 1}. {t.label} ({t.subtheme_count})
            </button>
          ))}
        </div>
      </div>

      {/* Topic -> Subtopic -> Problem -> Solution Cards */}
      {filteredThemes.map((theme) => (
        <section
          key={theme.id}
          className="sos-card"
          style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}
        >
          <div className="sos-row" style={{ justifyContent: 'space-between', alignItems: 'flex-start' }}>
            <div>
              <div className="sos-mono sos-muted" style={{ fontSize: '0.72rem' }}>
                TOPIC · {theme.subtheme_count} SUBTOPICS · {theme.total_signals} ENTRIES
              </div>
              <h3 style={{ margin: '0.15rem 0 0.25rem' }}>{theme.label}</h3>
              <p className="sos-muted" style={{ margin: 0, fontSize: '0.86rem' }}>{theme.description}</p>
            </div>
            <div className="sos-row" style={{ flexWrap: 'wrap' }}>
              {theme.arenas_present.map((a) => (
                <span key={a} className="sos-pill">
                  {ARENA_LABELS[a] || a}
                </span>
              ))}
            </div>
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
            {theme.subthemes.map((sub) => {
              const isExpanded = !!expandedSub[sub.id];
              const shownApproaches = isExpanded ? sub.approaches : sub.approaches.slice(0, 4);
              const plainLimit = LIMIT_META[sub.primary_limit]?.plainName || sub.primary_limit;

              return (
                <div
                  key={sub.id}
                  style={{
                    padding: '0.85rem',
                    borderRadius: 10,
                    background: 'var(--sos-subtle)',
                    border: '1px solid var(--sos-border)',
                    display: 'flex',
                    flexDirection: 'column',
                    gap: '0.65rem',
                  }}
                >
                  <div className="sos-row" style={{ justifyContent: 'space-between' }}>
                    <div>
                      <div className="sos-row" style={{ gap: '0.4rem', marginBottom: '0.2rem' }}>
                        <span className="sos-mono" style={{ fontWeight: 700, fontSize: '0.86rem' }}>
                          Subtopic: {sub.slug.replace(/-/g, ' ')}
                        </span>
                        <span className="sos-pill accent">{plainLimit}</span>
                      </div>
                      <div className="sos-muted" style={{ fontSize: '0.82rem' }}>{sub.description}</div>
                    </div>
                    <div className="sos-row" style={{ gap: '0.3rem' }}>
                      {Object.entries(sub.arena_counts).map(([ar, cnt]) => (
                        <span key={ar} className="sos-pill" style={{ fontSize: '0.72rem' }}>
                          {ARENA_LABELS[ar] || ar}: {cnt}
                        </span>
                      ))}
                    </div>
                  </div>

                  <BoundaryNote>
                    <strong>Core Research Problem:</strong> {sub.research_problem}
                  </BoundaryNote>

                  {/* Solution Approaches Grid */}
                  <div className="sos-grid-2">
                    {shownApproaches.map((ap) => (
                      <div
                        key={ap.id}
                        className="sos-card"
                        style={{
                          padding: '0.7rem 0.8rem',
                          display: 'flex',
                          flexDirection: 'column',
                          gap: '0.35rem',
                        }}
                      >
                        <div className="sos-row" style={{ justifyContent: 'space-between' }}>
                          <div className="sos-row" style={{ gap: '0.35rem' }}>
                            <span className="sos-pill accent">{ARENA_LABELS[ap.arena] || ap.arena}</span>
                            {ap.disproof_receipt && (
                              <span className="sos-pill ok">Lab {ap.disproof_receipt.status}</span>
                            )}
                          </div>
                          {ap.claims_allowed ? (
                            <StatusTag kind="public" />
                          ) : (
                            <span className="sos-pill draft">Draft</span>
                          )}
                        </div>
                        <div style={{ fontWeight: 700, fontSize: '0.88rem' }}>{ap.title}</div>
                        <div className="sos-mono sos-muted" style={{ fontSize: '0.72rem' }}>
                          {ap.org} · {ap.date}
                        </div>
                        <div style={{ fontSize: '0.82rem' }}>
                          <strong>Solution shift:</strong> {ap.what_changed}
                        </div>
                        <div style={{ fontSize: '0.82rem' }}>
                          <strong>Why it helps:</strong> {ap.why_it_helps}
                        </div>
                        <div className="sos-muted" style={{ fontSize: '0.8rem' }}>
                          <strong>Where it breaks:</strong> {ap.disproof_test}
                        </div>
                        <div style={{ marginTop: '0.2rem' }}>
                          <button
                            type="button"
                            className="sos-tab"
                            style={{ fontSize: '0.74rem', padding: '0.2rem 0.55rem' }}
                            onClick={() => onSelectSignalId(ap.id)}
                          >
                            Open 3-Layer Brief &amp; Illustration →
                          </button>
                        </div>
                      </div>
                    ))}
                  </div>

                  {sub.approaches.length > 4 && (
                    <div>
                      <button
                        type="button"
                        className="sos-tab"
                        style={{ fontSize: '0.76rem', padding: '0.25rem 0.65rem' }}
                        onClick={() => setExpandedSub((prev) => ({ ...prev, [sub.id]: !prev[sub.id] }))}
                      >
                        {isExpanded
                          ? 'Show fewer solution approaches'
                          : `Show all ${sub.approaches.length} solution approaches (+${sub.approaches.length - 4} more)`}
                      </button>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </section>
      ))}

      {/* Measured Findings Ledger (from papers/findings-ledger.json) */}
      {landscape.findings_ledger.length > 0 && (
        <section className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
          <div className="sos-row" style={{ justifyContent: 'space-between' }}>
            <div>
              <h3 style={{ margin: 0 }}>
                Measured Research Findings Ledger ({landscape.findings_ledger.length} Lab-Pinned Benchmarks)
              </h3>
              <p className="sos-muted" style={{ margin: '0.2rem 0 0', fontSize: '0.84rem' }}>
                Exact measured deltas and failure boundaries pinned by SHA-256 to primary deep surveys and Zero-GPU verification labs.
              </p>
            </div>
            <span className="sos-pill draft">Draft · Awaiting Meaning Review</span>
          </div>

          <div className="sos-grid-2">
            {landscape.findings_ledger.map((f) => (
              <div
                key={f.paper_id}
                className="sos-card"
                style={{ padding: '0.75rem', background: 'var(--sos-subtle)', display: 'flex', flexDirection: 'column', gap: '0.35rem' }}
              >
                <div className="sos-row" style={{ justifyContent: 'space-between' }}>
                  <span className="sos-pill accent">{LIMIT_META[f.fundamental_limit]?.plainName || f.fundamental_limit}</span>
                  <span className="sos-mono sos-muted" style={{ fontSize: '0.72rem' }}>{f.linked_lab_id}</span>
                </div>
                <div style={{ fontWeight: 700, fontSize: '0.9rem' }}>{f.title}</div>
                <div className="sos-muted" style={{ fontSize: '0.78rem' }}>{f.theme} · {f.subtheme}</div>
                <div style={{ fontSize: '0.82rem' }}>
                  <strong>What changed:</strong> {f.what_changed}
                </div>
                <div style={{ fontSize: '0.82rem' }}>
                  <strong>Measured result:</strong> {f.measured_delta}
                </div>
                <div className="sos-muted" style={{ fontSize: '0.8rem' }}>
                  <strong>Where it breaks:</strong> {f.where_it_breaks}
                </div>
                <div className="sos-row" style={{ justifyContent: 'space-between', marginTop: '0.2rem' }}>
                  <span className="sos-mono sos-muted" style={{ fontSize: '0.7rem' }}>
                    SHA-256: {f.source_sha256.slice(0, 16)}…
                  </span>
                  {f.linked_mml_slug && (
                    <button
                      type="button"
                      className="sos-tab"
                      style={{ fontSize: '0.74rem', padding: '0.2rem 0.55rem' }}
                      onClick={() => onJumpToSurvey(f.linked_mml_slug)}
                    >
                      Read Full Deep Survey →
                    </button>
                  )}
                </div>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
