import React, { useMemo, useState } from 'react';
import { BoundaryNote } from '@house/design-kit';
import { HeatGrid } from '@house/design-kit/charts';
import { DiffViewer } from '@house/design-kit/editor';
import { KnowledgeRings } from '@house/design-kit/flow';
import type { KnowNode, KnowType } from '@house/design-kit/flow';
import { FrontierLandscapeData } from '../api';
import { FrontierLandscape } from '../components/FrontierLandscape';
import { StartupPatentExplorer } from '../components/StartupPatentExplorer';

const LIMITS = [
  'information',
  'waiting_or_movement',
  'feedback_or_delay',
  'sample_support',
  'boundary_constraint',
  'incentive_or_proxy_gap',
];

const LIMIT_SHORT: Record<string, string> = {
  information: 'Information',
  waiting_or_movement: 'Waiting / Move',
  feedback_or_delay: 'Feedback / Delay',
  sample_support: 'Sample Support',
  boundary_constraint: 'Boundary Limit',
  incentive_or_proxy_gap: 'Incentive / Proxy',
};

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
  landscape,
  onJumpToExplorer,
  onSelectSignalId,
  onJumpToSurvey,
  onJumpToLab,
}: {
  radar: any;
  diff: any;
  bridges: any[];
  landscape: FrontierLandscapeData | null;
  onJumpToExplorer: (opts: { arena?: string; limit?: string }) => void;
  onSelectSignalId: (id: string) => void;
  onJumpToSurvey: (slug: string) => void;
  onJumpToLab?: () => void;
}) {
  const [activeLimit, setActiveLimit] = useState<string>('');

  const { ringNodes, ringLinks, startShown } = useMemo(() => {
    const nodes: KnowNode[] = [];
    const links: Array<[string, string, boolean]> = [];
    const seen = new Set<string>();

    LIMITS.forEach((lim) => {
      nodes.push({ id: `L:${lim}`, t: 'L', st: 'public', short: LIMIT_SHORT[lim], name: `Fundamental Limit · ${lim}` });
      seen.add(`L:${lim}`);
    });
    ARENAS.forEach((ar) => {
      nodes.push({ id: `A:${ar}`, t: 'A', st: 'public', short: ARENA_LABELS[ar].slice(0, 14), name: ARENA_LABELS[ar] });
      seen.add(`A:${ar}`);
    });

    (bridges || []).forEach((b) => {
      const limId = `L:${b.limit}`;
      (b.examples || []).slice(0, 3).forEach((ex: any) => {
        const sid = `S:${ex.id}`;
        if (!seen.has(sid)) {
          seen.add(sid);
          nodes.push({
            id: sid,
            t: 'S',
            st: ex.claims_allowed ? 'public' : 'reading',
            short: String(ex.title).slice(0, 16),
            name: `${ex.title} (${ex.org})`,
          });
        }
        links.push([limId, sid, true]);
        if (seen.has(`A:${ex.arena}`)) {
          links.push([sid, `A:${ex.arena}`, true]);
        }
      });
    });

    const shown = [
      'L:information',
      'L:feedback_or_delay',
      'L:sample_support',
      'L:boundary_constraint',
      'A:course',
      'A:academia',
      'A:industry',
      ...nodes.filter((n) => n.t === 'S').slice(0, 8).map((n) => n.id),
    ];
    return { ringNodes: nodes, ringLinks: links, startShown: shown };
  }, [bridges]);

  const diffTexts = useMemo(() => {
    if (!diff) return { before: '', after: '' };
    const beforeLines = [
      `Total validated signals: ${diff.old_total}`,
      `Uncovered taxonomy subthemes: 6`,
      ...Object.entries(diff.arena_deltas || {}).map(([k, d]: [string, any]) => `Arena ${k}: ${d.old}`),
      ...Object.entries(diff.limit_deltas || {}).map(([k, d]: [string, any]) => `Limit ${k}: ${d.old}`),
    ];
    const afterLines = [
      `Total validated signals: ${diff.new_total}`,
      `Uncovered taxonomy subthemes: ${diff.remaining_gap_count}`,
      ...Object.entries(diff.arena_deltas || {}).map(([k, d]: [string, any]) => `Arena ${k}: ${d.new}`),
      ...Object.entries(diff.limit_deltas || {}).map(([k, d]: [string, any]) => `Limit ${k}: ${d.new}`),
    ];
    return { before: beforeLines.join('\n'), after: afterLines.join('\n') };
  }, [diff]);

  if (!radar) return <div className="sos-card">Loading Frontier Signal Radar…</div>;

  const heatValues: Array<Array<number | null>> = ARENAS.map((a) =>
    LIMITS.map((l) => Number(radar.arena_limit_matrix?.[a]?.[l] ?? 0))
  );

  const selectedBridge = bridges.find((b) => b.limit === activeLimit) || bridges[0];

  const ringTypes: Record<string, KnowType> = {
    L: { one: 'Limit', many: 'Limits', icon: 'target' },
    A: { one: 'Arena', many: 'Arenas', icon: 'layers' },
    S: { one: 'Signal', many: 'Signals', icon: 'spark' },
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.15rem' }}>
      {diff && (
        <BoundaryNote>
          <strong>Pulse Diff ({diff.old_snapshot} → {diff.new_snapshot}):</strong>{' '}
          +{diff.total_delta ?? diff.net_new_signals ?? 0} new signals · Coverage gaps dropped from{' '}
          <strong>{diff.old_gap_count ?? 6}</strong> to <strong>{diff.new_gap_count ?? diff.remaining_gap_count ?? 0}</strong>{' '}
          across all 26 taxonomy subthemes.
        </BoundaryNote>
      )}

      {/* Signal-Desk UI HeatGrid */}
      <div className="sos-card">
        <HeatGrid
          title="Bottleneck Heatmap · Arena × Fundamental Limit"
          subtitle="Click any limit chip below to inspect cross-domain bridges or filter the 3-Layer Signal Explorer."
          rows={ARENAS.map((a) => ARENA_LABELS[a])}
          columns={LIMITS.map((l) => LIMIT_SHORT[l])}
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
        <div className="sos-row" style={{ marginTop: '0.85rem' }}>
          <span className="sos-muted" style={{ fontSize: '0.82rem' }}>Filter Explorer by Limit:</span>
          {LIMITS.map((l) => (
            <button
              key={l}
              className={`sos-tab ${activeLimit === l ? 'active' : ''}`}
              style={{ fontSize: '0.78rem', padding: '0.28rem 0.6rem' }}
              onClick={() => setActiveLimit(l)}
            >
              {l}
            </button>
          ))}
          {activeLimit && (
            <button
              className="sos-tab active"
              style={{ fontSize: '0.78rem', padding: '0.28rem 0.6rem' }}
              onClick={() => onJumpToExplorer({ limit: activeLimit })}
            >
              Open {activeLimit} in Explorer →
            </button>
          )}
        </div>
      </div>

      {/* Complete Field Map: 11 Topics -> 26 Subtopics -> Research Problems -> Solution Approaches */}
      <FrontierLandscape
        landscape={landscape}
        onSelectSignalId={onSelectSignalId}
        onJumpToSurvey={onJumpToSurvey}
      />

      {/* Signal-Desk UI KnowledgeRings: Interactive Cross-Domain Bridge Graph */}
      {ringNodes.length > 0 && (
        <div className="sos-card">
          <div style={{ marginBottom: '0.5rem' }}>
            <h3 style={{ margin: 0 }}>Interactive First-Principles Knowledge Graph (KnowledgeRings)</h3>
            <p className="sos-muted" style={{ margin: '0.2rem 0 0', fontSize: '0.85rem' }}>
              Pick any Fundamental Limit, Arena, or Signal to center it in concentric hop rings, or select two nodes to trace the shortest cross-domain bridge in plain English.
            </p>
          </div>
          <KnowledgeRings
            nodes={ringNodes}
            links={ringLinks}
            types={ringTypes}
            typeOrder={['L', 'A', 'S']}
            startShown={startShown}
            defaultSelected="L:information"
            defaultFrom="A:course"
            defaultTo="A:industry"
          />
        </div>
      )}

      {/* Signal-Desk UI DiffViewer: Visual Pulse Diff */}
      {diff && (
        <div className="sos-card">
          <h3 style={{ margin: '0 0 0.45rem' }}>Visual Pulse Diff ({diff.old_snapshot} → {diff.new_snapshot})</h3>
          <DiffViewer
            before={diffTexts.before}
            after={diffTexts.after}
            kind="figure"
            beforeLabel={`${diff.old_snapshot} · earlier`}
            afterLabel={`${diff.new_snapshot} · current`}
          />
        </div>
      )}

      {/* Interactive RFC-001 Cross-Domain Limit Bridge Explorer */}
      {selectedBridge && (
        <div className="sos-card">
          <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.5rem' }}>
            <div>
              <h3 style={{ margin: 0 }}>
                Shared Physical Limit Across Fields · <span className="sos-mono">{selectedBridge.limit}</span>
              </h3>
              <p className="sos-muted" style={{ margin: '0.2rem 0 0', fontSize: '0.86rem' }}>
                {selectedBridge.total_signals} signals across {selectedBridge.arena_count} arenas hit this exact physical/data limit.
              </p>
            </div>
            <button
              className="sos-tab active"
              onClick={() => onJumpToExplorer({ limit: selectedBridge.limit })}
            >
              Inspect all {selectedBridge.total_signals} signals →
            </button>
          </div>

          <div className="sos-grid-2">
            {(selectedBridge.examples || []).map((ex: any) => (
              <div key={ex.id} className="sos-card" style={{ padding: '0.75rem', background: 'var(--sos-subtle)' }}>
                <div className="sos-row" style={{ marginBottom: '0.3rem' }}>
                  <span className="sos-pill accent">{ex.arena}</span>
                  <span className="sos-muted" style={{ fontSize: '0.76rem' }}>{ex.org}</span>
                </div>
                <div style={{ fontWeight: 700, fontSize: '0.9rem' }}>{ex.title}</div>
                <p className="sos-muted" style={{ margin: '0.35rem 0 0', fontSize: '0.83rem' }}>
                  {ex.why_that_matters}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      <StartupPatentExplorer onJumpToLab={onJumpToLab} />
    </div>
  );
}
