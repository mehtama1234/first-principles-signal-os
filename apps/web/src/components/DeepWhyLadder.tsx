import React from 'react';
import { LIMIT_META } from './LimitIllustration';

export function DeepWhyLadder({
  whyLadder,
  limit,
  sha256,
  inspectionScope,
}: {
  whyLadder: Record<string, string>;
  limit: string;
  sha256?: string;
  inspectionScope?: string;
}) {
  const plainLimit = LIMIT_META[limit]?.plainName || limit;
  const rungs = [
    {
      step: '1',
      question: 'What actually changed?',
      answer: whyLadder.what_changed || '—',
      accent: false,
    },
    {
      step: '2',
      question: 'Why does that fix the bottleneck?',
      answer: whyLadder.why_it_helps || '—',
      accent: false,
    },
    {
      step: '3',
      question: `Why does that matter at bottom? (${plainLimit})`,
      answer: whyLadder.why_that_matters || '—',
      accent: true,
    },
    {
      step: '4',
      question: 'What concrete physical behavior happens?',
      answer: whyLadder.simple_picture || '—',
      accent: false,
    },
    {
      step: '5',
      question: 'What single test would prove this wrong?',
      answer: whyLadder.disproof_test || '—',
      accent: true,
    },
  ];

  return (
    <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.6rem' }}>
      <div className="sos-row" style={{ justifyContent: 'space-between' }}>
        <span className="sos-mono sos-muted" style={{ fontSize: '0.75rem', fontWeight: 700 }}>
          5-RUNG DEEP &ldquo;WHY?&rdquo; LADDER · NO CIRCULAR ANSWERS
        </span>
        <span className="sos-pill accent">{plainLimit}</span>
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
        {rungs.map((r) => (
          <div
            key={r.step}
            style={{
              display: 'grid',
              gridTemplateColumns: '26px 1fr',
              gap: '0.55rem',
              padding: '0.5rem 0.65rem',
              borderRadius: 8,
              background: r.accent ? 'var(--sos-accent-soft)' : 'var(--sos-subtle)',
              border: `1px solid ${r.accent ? 'var(--sos-accent)' : 'var(--sos-border)'}`,
            }}
          >
            <div
              className="sos-mono"
              style={{
                width: 24,
                height: 24,
                borderRadius: 999,
                background: r.accent ? 'var(--sos-accent)' : 'var(--sos-surface)',
                color: r.accent ? '#fff' : 'var(--sos-ink)',
                border: '1px solid var(--sos-border)',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: '0.75rem',
                fontWeight: 700,
              }}
            >
              {r.step}
            </div>
            <div>
              <div style={{ fontWeight: 700, fontSize: '0.84rem', marginBottom: '0.15rem' }}>
                {r.question}
              </div>
              <div style={{ fontSize: '0.84rem', lineHeight: 1.48 }}>{r.answer}</div>
            </div>
          </div>
        ))}
      </div>

      {sha256 && (
        <div className="sos-mono sos-muted" style={{ fontSize: '0.7rem', wordBreak: 'break-all' }}>
          Pinned Source SHA-256: {sha256.slice(0, 24)}… {inspectionScope ? `· ${inspectionScope}` : ''}
        </div>
      )}
    </div>
  );
}
