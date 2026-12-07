import React, { useEffect, useMemo, useState } from 'react';
import { CourseSummary, ExperimentItem, LibraryPillar, SignalAtom } from '../api';

export interface PaletteAction {
  kind: 'view' | 'course' | 'pillar' | 'signal' | 'lab';
  id: string;
  title: string;
  subtitle: string;
}

export function CommandPalette({
  open,
  onClose,
  courses,
  pillars,
  signals,
  experiments,
  onSelect,
}: {
  open: boolean;
  onClose: () => void;
  courses: CourseSummary[];
  pillars: LibraryPillar[];
  signals: SignalAtom[];
  experiments: ExperimentItem[];
  onSelect: (item: PaletteAction) => void;
}) {
  const [query, setQuery] = useState('');

  useEffect(() => {
    if (!open) setQuery('');
  }, [open]);

  const items = useMemo<PaletteAction[]>(() => {
    const views: PaletteAction[] = [
      { kind: 'view', id: 'library', title: 'Observatory & Multi-Course Reading Studio', subtitle: `${courses.length || 35} Course Repos · SplitPane · Deep Surveys · Zero-GPU Labs` },
      { kind: 'view', id: 'radar', title: '1 · Frontier Signal Radar', subtitle: 'HeatGrid · KnowledgeRings Graph · Visual Pulse Diff' },
      { kind: 'view', id: 'advisor', title: '2 · Bottleneck & Architecture Advisor', subtitle: '4-Stage TaskProgress · MessageBubble Receipts · Blueprint' },
      { kind: 'view', id: 'lab', title: '3 · Executable Disproof Lab', subtitle: '14 SHA-256 Benchmarks & LineChart Break-Point Sweeps' },
      { kind: 'view', id: 'learn', title: '4 · Learning & Transfer Academy', subtitle: 'Recall-First SM-2 Gym & 3-Layer Signal Explorer' },
      { kind: 'view', id: 'review', title: '5 · Meaning-Review OS', subtitle: 'Keyboard Review Queue (A / V / X) & Epistemic Gate' },
    ];
    const all: PaletteAction[] = [
      ...views,
      ...courses.map((c) => ({
        kind: 'course' as const,
        id: c.repo,
        title: c.title,
        subtitle: `Course · ${c.domain} · ${c.mml_count} MML · ${c.survey_count} Surveys · ${c.lab_count} Labs`,
      })),
      ...pillars.map((p) => ({
        kind: 'pillar' as const,
        id: p.slug,
        title: p.title,
        subtitle: `Flagship Survey · ${p.fundamental_limit}`,
      })),
      ...experiments.map((e) => ({
        kind: 'lab' as const,
        id: e.id,
        title: `${e.id} — ${e.title}`,
        subtitle: `Disproof Lab · ${e.fundamental_limit}`,
      })),
      ...signals.slice(0, 120).map((s) => ({
        kind: 'signal' as const,
        id: s.id,
        title: s.title,
        subtitle: `Signal · ${s.arena} · ${s.fundamental_limit} · ${s.org}`,
      })),
    ];
    const q = query.trim().toLowerCase();
    if (!q) return all.slice(0, 18);
    return all
      .filter((it) => `${it.title} ${it.subtitle} ${it.id}`.toLowerCase().includes(q))
      .slice(0, 24);
  }, [query, courses, pillars, signals, experiments]);

  if (!open) return null;

  return (
    <div className="sos-modal-backdrop" onClick={onClose}>
      <div className="sos-modal" onClick={(e) => e.stopPropagation()} role="dialog" aria-label="Command Palette">
        <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.5rem' }}>
          <span className="sos-mono sos-muted" style={{ fontSize: '0.75rem' }}>
            COMMAND PALETTE · JUMP ACROSS COURSES, SURVEYS, SIGNALS &amp; LABS
          </span>
          <span className="sos-kbd">ESC</span>
        </div>
        <input
          autoFocus
          className="sos-input"
          style={{ width: '100%', fontSize: '0.95rem', padding: '0.6rem 0.8rem' }}
          placeholder="Type a course (MIT, Stanford, Scaling), limit (information), survey, or lab..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Escape') onClose();
            if (e.key === 'Enter' && items[0]) {
              onSelect(items[0]);
              onClose();
            }
          }}
        />
        <div style={{ marginTop: '0.65rem', maxHeight: 360, overflowY: 'auto', display: 'flex', flexDirection: 'column', gap: '0.25rem' }}>
          {items.map((item) => (
            <button
              key={`${item.kind}:${item.id}`}
              type="button"
              className="sos-palette-item"
              onClick={() => {
                onSelect(item);
                onClose();
              }}
            >
              <div>
                <div style={{ fontWeight: 700, fontSize: '0.88rem' }}>{item.title}</div>
                <div className="sos-muted" style={{ fontSize: '0.77rem' }}>{item.subtitle}</div>
              </div>
              <span className="sos-pill">{item.kind}</span>
            </button>
          ))}
          {items.length === 0 && (
            <div className="sos-muted" style={{ padding: '1rem', textAlign: 'center', fontSize: '0.86rem' }}>
              No matching courses, surveys, signals, or labs.
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
