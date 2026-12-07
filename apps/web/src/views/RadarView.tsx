import React, { useState } from 'react';
import { BoundaryNote } from '@mehtama1234/signal-desk-ui';
import { HeatGrid } from '@mehtama1234/signal-desk-ui/charts';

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

export function RadarView({
  radar,
  diff,
  bridges,
  onJumpToExplorer,
}: {
  radar: any;
  diff: any;
  bridges: any[];
  onJumpToExplorer: (opts: { arena?: string; limit?: string }) => void;
}) {
  const [activeLimit, setActiveLimit] = useState<string>('');

  if (!radar) return <div className="sos-card">Loading Frontier Signal Radar…</div>;

  const heatValues: Array<Array<number | null>> = ARENAS.map((a) =>
    LIMITS.map((l) => Number(radar.arena_limit_matrix?.[a]?.[l] ?? 0))
  );

  const selectedBridge = bridges.find((b) => b.limit === activeLimit) || bridges[0];

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.15rem' }}>
      {diff && (
        <BoundaryNote>
          <strong>Trend-Radar Pulse ({diff.old_snapshot} → {diff.new_snapshot}):</strong>{' '}
          +{diff.total_delta} new signals · Coverage gaps dropped from <strong>{diff.old_gap_count}</strong> to{' '}
          <strong>{diff.new_gap_count}</strong> (100% of all 26 subthemes across 11 themes now have active external arena coverage).
        </BoundaryNote>
      )}

      {/* Official signal-desk-ui HeatGrid */}
      <div className="sos-card">
        <HeatGrid
          title="Bottleneck Heatmap (Arena × Fundamental Limit)"
          subtitle="Counts of validated Signal Atoms by arena and the fundamental physical, informational, or incentive limit they address."
          rows={ARENAS.map((a) => ARENA_LABELS[a])}
          columns={LIMITS.map((l) => l.replace(/_/g, ' '))}
          values={heatValues}
          unit="signals"
          unitSingular="signal"
          bands={[
            { below: 1, label: '0' },
            { below: 5, label: '1–4' },
            { below: 15, label: '5–14' },
            { label: '15+' },
          ]}
          showValues
        />
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem', marginTop: '0.75rem' }}>
          <span className="sos-mono sos-muted" style={{ alignSelf: 'center' }}>Quick drill-down:</span>
          {ARENAS.map((a) => (
            <button key={a} className="sos-nav-btn" style={{ padding: '0.25rem 0.7rem', fontSize: '0.78rem' }} onClick={() => onJumpToExplorer({ arena: a })}>
              {ARENA_LABELS[a]} ({radar.arena_counts?.[a] ?? 0}) →
            </button>
          ))}
        </div>
      </div>

      {/* RFC-001 Interactive Cross-Domain Limit Bridge Graph */}
      <div className="sos-card">
        <h2 style={{ marginTop: 0 }}>RFC-001 Cross-Domain Limit Bridge Explorer (6 Limits ↔ 10 Repositories)</h2>
        <p className="sos-muted" style={{ fontSize: '0.85rem', marginTop: '-0.3rem' }}>
          Select any Fundamental Limit to inspect every repository and external SOTA system solving that exact bottleneck.
        </p>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.45rem', marginBottom: '0.85rem' }}>
          {bridges.map((b) => (
            <button
              key={b.limit}
              className="sos-nav-btn"
              aria-current={selectedBridge?.limit === b.limit ? 'page' : undefined}
              onClick={() => setActiveLimit(b.limit)}
            >
              {b.limit} ({b.total})
            </button>
          ))}
        </div>

        {selectedBridge && (
          <div className="sos-split">
            <div className="sos-card sos-card-subtle">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <span className="sos-pill sos-pill-accent">{selectedBridge.limit}</span>
                <button
                  className="sos-nav-btn"
                  style={{ padding: '0.25rem 0.65rem', fontSize: '0.76rem' }}
                  onClick={() => onJumpToExplorer({ limit: selectedBridge.limit })}
                >
                  Open all {selectedBridge.total} in Explorer →
                </button>
              </div>
              <h3 style={{ margin: '0.65rem 0 0.35rem' }}>Repositories Sharing This Bottleneck</h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.4rem' }}>
                {Object.entries(selectedBridge.repos).map(([repo, cnt]) => (
                  <div key={repo}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem' }}>
                      <span className="sos-mono">{repo}</span>
                      <span className="sos-mono"><strong>{String(cnt)}</strong></span>
                    </div>
                    <div className="sos-bar-track">
                      <div className="sos-bar-fill" style={{ width: `${Math.min(100, (Number(cnt) / selectedBridge.total) * 100)}%` }} />
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div className="sos-card sos-card-subtle">
              <h3 style={{ marginTop: 0 }}>External SOTA Exemplars Breaking `{selectedBridge.limit}`</h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                {selectedBridge.examples.map((ex: any) => (
                  <div key={ex.id} className="sos-card" style={{ padding: '0.6rem 0.8rem' }}>
                    <span className="sos-pill sos-pill-accent">{ex.arena}</span>
                    <div style={{ fontWeight: 600, fontSize: '0.86rem', marginTop: '0.25rem' }}>{ex.title}</div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
