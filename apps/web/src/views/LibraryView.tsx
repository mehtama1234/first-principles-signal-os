import React, { useEffect, useMemo, useState } from 'react';
import { BoundaryNote, Button, StatusTag } from '@mehtama1234/signal-desk-ui';
import { MarkdownNote, SplitPane } from '@mehtama1234/signal-desk-ui/editor';
import { api, CourseCatalog, CourseDetail, LibraryPillar } from '../api';
import { DeepWhyLadder } from '../components/DeepWhyLadder';
import { LimitIllustration } from '../components/LimitIllustration';
import { PillarBespokeDiagram } from '../components/PillarBespokeDiagram';
import { PillarMeasuredChart, PillarSlideDeck } from '../components/PillarVisualDeck';

export function LibraryView({
  pillars,
  driveFolderUrl,
  selectedSlug,
  onSelectSlug,
  courses,
  selectedRepo,
  onSelectRepo,
  onJumpToLab,
}: {
  pillars: LibraryPillar[];
  driveFolderUrl: string;
  selectedSlug: string;
  onSelectSlug: (slug: string) => void;
  courses: CourseCatalog | null;
  selectedRepo: string;
  onSelectRepo: (repo: string) => void;
  onJumpToLab: (limit: string) => void;
}) {
  const [copiedSlug, setCopiedSlug] = useState<string>('');
  const [viewMode, setViewMode] = useState<'paper' | 'deck'>('paper');
  const [domainFilter, setDomainFilter] = useState<string>('All');
  const [courseSearch, setCourseSearch] = useState<string>('');
  const [courseDetail, setCourseDetail] = useState<CourseDetail | null>(null);
  const [loadingCourse, setLoadingCourse] = useState<boolean>(false);
  const [activeCourseItem, setActiveCourseItem] = useState<string>('');

  const isFlagship = !selectedRepo || selectedRepo === 'eigensteve-concepts-research';

  useEffect(() => {
    if (isFlagship) {
      setCourseDetail(null);
      return;
    }
    let alive = true;
    setLoadingCourse(true);
    api
      .courseDetail(selectedRepo)
      .then((d) => {
        if (!alive) return;
        setCourseDetail(d);
        const firstSlug = d.surveys[0]?.slug || d.packets[0]?.slug || '';
        setActiveCourseItem(firstSlug);
      })
      .catch(() => {
        if (alive) setCourseDetail(null);
      })
      .finally(() => {
        if (alive) setLoadingCourse(false);
      });
    return () => {
      alive = false;
    };
  }, [selectedRepo, isFlagship]);

  const domains = useMemo(() => {
    const set = new Set<string>(['All']);
    (courses?.courses || []).forEach((c) => set.add(c.domain));
    return Array.from(set);
  }, [courses]);

  const filteredCourses = useMemo(() => {
    const q = courseSearch.trim().toLowerCase();
    return (courses?.courses || []).filter((c) => {
      if (domainFilter !== 'All' && c.domain !== domainFilter) return false;
      if (q && !`${c.title} ${c.repo} ${c.domain}`.toLowerCase().includes(q)) return false;
      return true;
    });
  }, [courses, domainFilter, courseSearch]);

  const activePillar = pillars.find((p) => p.slug === selectedSlug) || pillars[0];

  function copyPrompt(slug: string, text: string) {
    navigator.clipboard?.writeText(text).catch(() => {});
    setCopiedSlug(slug);
    setTimeout(() => setCopiedSlug(''), 2000);
  }

  // Build reader + inspector content for SplitPane
  let readerNode: React.ReactNode = <div className="sos-card">Loading Observatory…</div>;
  let inspectorNode: React.ReactNode = null;

  if (isFlagship && activePillar) {
    readerNode = (
      <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
        <div className="sos-row" style={{ justifyContent: 'space-between' }}>
          <div className="sos-row">
            <span className="sos-pill accent">{activePillar.fundamental_limit}</span>
            {activePillar.claims_allowed ? (
              <StatusTag kind="public" />
            ) : (
              <span className="sos-pill draft">Draft · Awaiting Meaning Review</span>
            )}
          </div>
          <div className="sos-row">
            <button
              type="button"
              className={`sos-tab ${viewMode === 'paper' ? 'active' : ''}`}
              style={{ fontSize: '0.78rem', padding: '0.25rem 0.6rem' }}
              onClick={() => setViewMode('paper')}
            >
              White Paper
            </button>
            <button
              type="button"
              className={`sos-tab ${viewMode === 'deck' ? 'active' : ''}`}
              style={{ fontSize: '0.78rem', padding: '0.25rem 0.6rem' }}
              onClick={() => setViewMode('deck')}
            >
              5-Slide Deck
            </button>
            {activePillar.lab && (
              <Button variant="secondary" size="sm" onClick={() => onJumpToLab(activePillar.fundamental_limit)}>
                Open Disproof Lab →
              </Button>
            )}
          </div>
        </div>

        {viewMode === 'deck' ? (
          <PillarSlideDeck key={activePillar.slug} pillar={activePillar} />
        ) : (
          <>
            <h2 style={{ margin: 0 }}>{activePillar.title}</h2>

            <div className="sos-row">
              {activePillar.everyday_words.map((w) => (
                <span key={w} className="sos-pill">
                  {w}
                </span>
              ))}
            </div>

            <PillarBespokeDiagram slug={activePillar.slug} fallbackLimit={activePillar.fundamental_limit} />

            <PillarMeasuredChart slug={activePillar.slug} />

            <BoundaryNote>
              <strong>Plain-Language Core Answer:</strong> {activePillar.question_and_purpose}{' '}
              {activePillar.layer_1_plain_answer}
            </BoundaryNote>

            <div className="sos-reading-prose" style={{ paddingTop: '0.25rem' }}>
              <MarkdownNote
                source={activePillar.survey_markdown}
                mode="reader"
                topLevel={2}
                label={`${activePillar.title} White Paper`}
              />
            </div>
          </>
        )}
      </div>
    );

    inspectorNode = (
      <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
        <DeepWhyLadder
          whyLadder={activePillar.why_ladder}
          limit={activePillar.fundamental_limit}
        />

        {activePillar.boundary && (
          <div className="sos-card">
            <div className="sos-mono sos-muted" style={{ fontSize: '0.75rem', marginBottom: '0.35rem' }}>
              HARD BOUNDARY · WHERE THIS METHOD BREAKS
            </div>
            <p style={{ margin: 0, fontSize: '0.84rem', lineHeight: 1.5 }}>{activePillar.boundary}</p>
          </div>
        )}

        {activePillar.lab && (
          <div className="sos-card">
            <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.4rem' }}>
              <span className="sos-mono" style={{ fontSize: '0.76rem', fontWeight: 700 }}>
                ZERO-GPU PYTHON LAB · {activePillar.lab.lab_id.toUpperCase()}
              </span>
              <span className="sos-pill ok">{activePillar.lab.passed ? 'PASS' : 'CHECK'}</span>
            </div>
            <p style={{ margin: '0 0 0.5rem', fontSize: '0.84rem' }}>{activePillar.lab.takeaway}</p>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(115px, 1fr))', gap: '0.4rem' }}>
              {Object.entries(activePillar.lab.metrics).map(([k, v]) => (
                <div key={k} style={{ padding: '0.4rem 0.55rem', borderRadius: 6, background: 'var(--sos-subtle)', border: '1px solid var(--sos-border)' }}>
                  <div className="sos-mono sos-muted" style={{ fontSize: '0.68rem' }}>{k}</div>
                  <div className="sos-mono" style={{ fontWeight: 700, fontSize: '0.84rem' }}>{String(v)}</div>
                </div>
              ))}
            </div>
          </div>
        )}

        <div className="sos-card">
          <div className="sos-mono sos-muted" style={{ fontSize: '0.75rem', marginBottom: '0.4rem' }}>
            NOTEBOOKLM AUDIO STUDY DECK
          </div>
          <div className="sos-row">
            <Button
              variant="secondary"
              size="sm"
              onClick={() => copyPrompt(activePillar.slug, activePillar.podcast_prompt)}
            >
              {copiedSlug === activePillar.slug ? '✓ Host Prompt Copied' : 'Copy NotebookLM Prompt'}
            </Button>
            {driveFolderUrl && (
              <a
                href={driveFolderUrl}
                target="_blank"
                rel="noreferrer"
                className="sos-pill accent"
                style={{ textDecoration: 'none', padding: '0.35rem 0.65rem' }}
              >
                Open Drive Folder ↗
              </a>
            )}
          </div>
        </div>
      </div>
    );
  } else if (!isFlagship) {
    if (loadingCourse) {
      readerNode = <div className="sos-card">Loading course repository <code>{selectedRepo}</code>…</div>;
    } else if (courseDetail) {
      const activeSurvey = courseDetail.surveys.find((s) => s.slug === activeCourseItem) || courseDetail.surveys[0];
      const activePacket =
        activeSurvey?.mml_packet ||
        courseDetail.packets.find((p) => p.slug === activeCourseItem) ||
        courseDetail.packets[0];

      readerNode = (
        <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
          <div className="sos-row" style={{ justifyContent: 'space-between' }}>
            <div className="sos-row">
              <span className="sos-pill accent">{courseDetail.domain}</span>
              <span className="sos-pill">{courseDetail.mml_count} MML · {courseDetail.survey_count} Surveys · {courseDetail.lab_count} Labs</span>
            </div>
            <a
              href={courseDetail.github_url}
              target="_blank"
              rel="noreferrer"
              className="sos-pill accent"
              style={{ textDecoration: 'none' }}
            >
              GitHub Repo ↗
            </a>
          </div>

          <div className="sos-row" style={{ flexWrap: 'wrap' }}>
            {courseDetail.surveys.length > 0
              ? courseDetail.surveys.map((s) => (
                  <button
                    key={s.slug}
                    className={`sos-tab ${activeSurvey?.slug === s.slug ? 'active' : ''}`}
                    style={{ fontSize: '0.78rem', padding: '0.3rem 0.6rem' }}
                    onClick={() => setActiveCourseItem(s.slug)}
                  >
                    {s.title.slice(0, 34)}
                  </button>
                ))
              : courseDetail.packets.slice(0, 18).map((p) => (
                  <button
                    key={p.slug}
                    className={`sos-tab ${activePacket?.slug === p.slug ? 'active' : ''}`}
                    style={{ fontSize: '0.78rem', padding: '0.3rem 0.6rem' }}
                    onClick={() => setActiveCourseItem(p.slug)}
                  >
                    {p.title.slice(0, 34)}
                  </button>
                ))}
          </div>

          {activePacket && <LimitIllustration limit={activePacket.fundamental_limit} />}

          {activeSurvey ? (
            <div className="sos-reading-prose">
              <MarkdownNote
                source={activeSurvey.survey_markdown}
                mode="reader"
                topLevel={2}
                label={activeSurvey.title}
              />
            </div>
          ) : activePacket ? (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.65rem' }}>
              <h2 style={{ margin: 0 }}>{activePacket.title}</h2>
              <div className="sos-row">
                <span className="sos-pill accent">{activePacket.fundamental_limit}</span>
                {activePacket.claims_allowed ? (
                  <StatusTag kind="public" />
                ) : (
                  <span className="sos-pill draft">Draft · Awaiting Meaning Review</span>
                )}
              </div>
              <BoundaryNote>
                <strong>Layer 1 · Everyday Words Answer:</strong> {activePacket.mml.question_and_purpose}{' '}
                {activePacket.mml.layer_1_plain_answer}
              </BoundaryNote>
              {activePacket.mml.answer_changing_condition && (
                <p style={{ margin: 0, fontSize: '0.88rem' }}>
                  <strong>Where this answer changes:</strong> {activePacket.mml.answer_changing_condition}
                </p>
              )}
            </div>
          ) : (
            <p className="sos-muted">No surveys or packets found in this course repository.</p>
          )}
        </div>
      );

      inspectorNode = (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
          {activePacket && (
            <DeepWhyLadder
              whyLadder={activePacket.why_ladder}
              limit={activePacket.fundamental_limit}
              sha256={activePacket.sha256}
              inspectionScope={activePacket.inspection_scope}
            />
          )}

          {courseDetail.labs.length > 0 && (
            <div className="sos-card">
              <div className="sos-mono sos-muted" style={{ fontSize: '0.75rem', marginBottom: '0.4rem' }}>
                ZERO-GPU PYTHON LABS ({courseDetail.labs.length})
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.35rem' }}>
                {courseDetail.labs.map((l) => (
                  <div key={l.id} className="sos-row" style={{ justifyContent: 'space-between', fontSize: '0.82rem' }}>
                    <code>{l.path}</code>
                    <span className="sos-pill ok">deterministic</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeSurvey?.notebooklm_prompt && (
            <div className="sos-card">
              <Button
                variant="secondary"
                size="sm"
                onClick={() => copyPrompt(activeSurvey.slug, activeSurvey.notebooklm_prompt)}
              >
                {copiedSlug === activeSurvey.slug ? '✓ Host Prompt Copied' : 'Copy NotebookLM Prompt'}
              </Button>
            </div>
          )}
        </div>
      );
    }
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      {/* Universal Multi-Course Atlas Strip */}
      {courses && courses.total_courses > 0 && (
        <div className="sos-card">
          <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.55rem' }}>
            <div>
              <h3 style={{ margin: 0 }}>
                Universal Course &amp; Research Atlas ({courses.total_courses} Repos · {courses.total_mml} MML · {courses.total_surveys} Surveys · {courses.total_labs} Labs)
              </h3>
              <p className="sos-muted" style={{ margin: '0.15rem 0 0', fontSize: '0.84rem' }}>
                Switch between the Flagship Eigensteve Observatory or dive into any of your {courses.total_courses} course &amp; research repositories side-by-side.
              </p>
            </div>
            <div className="sos-row">
              <input
                className="sos-input"
                style={{ width: 200 }}
                placeholder="Filter courses (MIT, Stanford…)"
                value={courseSearch}
                onChange={(e) => setCourseSearch(e.target.value)}
              />
              <select
                className="sos-select"
                value={domainFilter}
                onChange={(e) => setDomainFilter(e.target.value)}
              >
                {domains.map((d) => (
                  <option key={d} value={d}>
                    {d}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div
            style={{
              display: 'grid',
              gridTemplateColumns: 'repeat(auto-fill, minmax(225px, 1fr))',
              gap: '0.55rem',
              maxHeight: 215,
              overflowY: 'auto',
              paddingRight: '0.2rem',
            }}
          >
            {filteredCourses.map((c) => {
              const active =
                (isFlagship && c.repo === 'eigensteve-concepts-research') || selectedRepo === c.repo;
              return (
                <button
                  key={c.repo}
                  type="button"
                  onClick={() => onSelectRepo(c.repo)}
                  className="sos-card"
                  style={{
                    textAlign: 'left',
                    padding: '0.55rem 0.7rem',
                    cursor: 'pointer',
                    borderColor: active ? 'var(--sos-accent)' : undefined,
                    background: active ? 'var(--sos-accent-soft)' : 'var(--sos-subtle)',
                  }}
                >
                  <div style={{ fontWeight: 700, fontSize: '0.84rem', lineHeight: 1.25 }}>{c.title}</div>
                  <div className="sos-muted" style={{ fontSize: '0.73rem', marginTop: '0.15rem' }}>{c.domain}</div>
                  <div className="sos-mono sos-muted" style={{ fontSize: '0.71rem', marginTop: '0.3rem' }}>
                    {c.mml_count} MML · {c.survey_count} Surv · {c.lab_count} Labs
                  </div>
                </button>
              );
            })}
          </div>
        </div>
      )}

      {/* Flagship 8-Pillar Selector when viewing Eigensteve Observatory */}
      {isFlagship && pillars.length > 0 && (
        <div className="sos-row" style={{ flexWrap: 'wrap' }}>
          {pillars.map((p, idx) => (
            <button
              key={p.slug}
              className={`sos-tab ${activePillar?.slug === p.slug ? 'active' : ''}`}
              style={{ fontSize: '0.8rem', padding: '0.35rem 0.65rem' }}
              onClick={() => onSelectSlug(p.slug)}
            >
              {idx + 1}. {p.title.slice(0, 32)}
            </button>
          ))}
        </div>
      )}

      {/* Split-Pane Editorial Reading Studio */}
      <SplitPane
        view="observatory"
        reader={readerNode as any}
        other={(inspectorNode || <div className="sos-card sos-muted">Select a survey or packet to inspect its 5-Rung Why-Ladder and Lab metrics.</div>) as any}
        readerName="Deep Survey"
        otherName="Why-Ladder & Lab"
        defaultSplit={0.62}
      />
    </div>
  );
}
