import React, { useEffect, useMemo, useState } from 'react';
import { ExperimentItem, LibraryPillar, SignalAtom } from '../api';

export interface PaletteAction {
  kind: 'view' | 'pillar' | 'signal' | 'lab';
  id: string;
  title: string;
  subtitle: string;
}

export function CommandPalette({
  open,
  onClose,
  pillars,
  signals,
  experiments,
  onSelect,
}: {
  open: boolean;
  onClose: () => void;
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
      { kind: 'view', id: 'library', title: 'Observatory & Editorial Reading Room', subtitle: '8 Deep Surveys · Podcast Kits · Zero-GPU Labs' },
      { kind: 'view', id: 'radar', title: '1 · Frontier Signal Radar', subtitle: 'HeatGrid · Pulse Diff · Cross-Domain Limit Bridges' },
      { kind: 'view', id: 'advisor', title: '2 · Bottleneck & Architecture Advisor', subtitle: '4-Stage Grounded Diagnosis & Visual Blueprint' },
      { kind: 'view', id: 'lab', title: '3 · Executable Disproof Lab', subtitle: '14 SHA-256 Benchmarks & Break-Point Sweeps' },
      { kind: 'view', id: 'learn', title: '4 · Learning & Transfer Academy', subtitle: 'Recall-First SM-2 Gym & 3-Layer Signal Explorer' },
      { kind: 'view', id: 'review', title: '5 · Meaning-Review OS', subtitle: 'Keyboard Review Queue (A / V / X) & Epistemic Gate' },
    ];
    const all: PaletteAction[] = [
      ...views,
      ...pillars.map((p) => ({
        kind: 'pillar' as const,
        id: p.slug,
        title: p.title,
        subtitle: `Deep Survey · ${p.fundamental_limit}`,
      })),
      ...experiments.map((e) => ({
        kind: 'lab' as const,
        id: e.id,
        title: e.title,
        subtitle: `Disproof Lab (${e.status}) · ${e.fundamental_limit}`,
      })),
      ...signals.map((s) => ({
        kind: 'signal' as const,
        id: s.id,
        title: s.title,
        subtitle: `${s.arena} · ${s.fundamental_limit} · ${s.org}`,
      })),
    ];
    const q = query.trim().toLowerCase();
    if (!q) return all.slice(0, 14);
    return all
      .filter((a) => `${a.title} ${a.subtitle} ${a.id}`.toLowerCase().includes(q))
      .slice(0, 18);
  }, [query, pillars, signals, experiments]);

  if (!open) return null;

  return (
    <div className="sos-modal-backdrop" onClick={onClose} role="dialog" aria-label="Command Palette">
      <div className="sos-modal" onClick={(e) => e.stopPropagation()}>
        <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center', marginBottom: '0.6rem' }}>
          <input
            autoFocus
            className="sos-input"
            style={{ flex: 1 }}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Escape') onClose();
              if (e.key === 'Enter' && items[0]) {
                onSelect(items[0]);
                onClose();
              }
            }}
            placeholder="Jump to any of 182 signals, 8 deep surveys, 14 Disproof Labs, or 6 views..."
          />
          <span className="sos-kbd">ESC</span>
        </div>
        <div className="sos-scroll" style={{ maxHeight: '55vh' }}>
          {items.map((item) => (
            <button
              key={`${item.kind}:${item.id}`}
              className="sos-card sos-card-subtle"
              style={{ textAlign: 'left', cursor: 'pointer', padding: '0.55rem 0.75rem' }}
              onClick={() => {
                onSelect(item);
                onClose();
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', gap: '0.5rem' }}>
                <strong style={{ fontSize: '0.86rem' }}>{item.title}</strong>
                <span className="sos-pill sos-pill-accent">{item.kind}</span>
              </div>
              <div className="sos-mono sos-muted" style={{ marginTop: '0.18rem' }}>{item.subtitle}</div>
            </button>
          ))}
          {items.length === 0 && <div className="sos-muted" style={{ padding: '0.75rem' }}>No matching records.</div>}
        </div>
      </div>
    </div>
  );
}
