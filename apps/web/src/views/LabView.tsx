import React, { useState } from 'react';
import { Button } from '@house/design-kit';
import { LineChart } from '@house/design-kit/charts';
import { ExperimentItem } from '../api';
import { LivePhysicsSandboxes } from '../components/LivePhysicsSandboxes';

const LIMITS = [
  'information',
  'waiting_or_movement',
  'feedback_or_delay',
  'sample_support',
  'boundary_constraint',
  'incentive_or_proxy_gap',
];

export function LabView({
  experiments,
  labLimit,
  onChangeLimit,
  runResults,
  sweepResults,
  onRunExp,
  onSweepExp,
}: {
  experiments: ExperimentItem[];
  labLimit: string;
  onChangeLimit: (l: string) => void;
  runResults: Record<string, any>;
  sweepResults: Record<string, any>;
  onRunExp: (id: string) => void;
  onSweepExp: (id: string) => void;
}) {
  const [sliderVals, setSliderVals] = useState<Record<string, number>>({});

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <LivePhysicsSandboxes />

      <div style={{ display: 'flex', gap: '0.75rem', alignItems: 'center', flexWrap: 'wrap' }}>
        <select className="sos-select" value={labLimit} onChange={(e) => onChangeLimit(e.target.value)}>
          <option value="">All 6 Fundamental Limits ({experiments.length} experiments)</option>
          {LIMITS.map((l) => (
            <option key={l} value={l}>{l}</option>
          ))}
        </select>
        <span className="sos-mono sos-muted">
          SHA-256 allowlisted · isolated subprocess · official design-kit <code>charts</code> LineChart break-point curves
        </span>
      </div>

      <div className="sos-grid-2">
        {experiments
          .filter((e) => !labLimit || e.fundamental_limit === labLimit)
          .map((ex) => {
            const liveRun = runResults[ex.id];
            const sweep = sweepResults[ex.id];
            const sl = ex.sliders[0];
            const curVal = sl ? (sliderVals[ex.id] ?? sl.default) : null;

            return (
              <div key={ex.id} className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.6rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.4rem' }}>
                  <div style={{ display: 'flex', gap: '0.35rem', flexWrap: 'wrap' }}>
                    <span className="sos-pill sos-pill-verified">{liveRun?.status ?? ex.status}</span>
                    <span className="sos-pill sos-pill-accent">{ex.fundamental_limit}</span>
                  </div>
                  <span className="sos-mono sos-muted">sha256:{ex.script_sha256.slice(0, 10)}</span>
                </div>

                <h3 style={{ margin: 0 }}>{ex.title}</h3>
                <p style={{ margin: 0, fontSize: '0.86rem' }}>{liveRun?.plain_verdict ?? ex.plain_verdict}</p>

                {sl && (
                  <div className="sos-card sos-card-subtle" style={{ padding: '0.65rem 0.8rem' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem' }}>
                      <strong>{sl.label}</strong>
                      <span className="sos-mono">
                        {curVal} {sl.unit} {sl.break_point !== null ? `(break-point: ${sl.break_point})` : '(invariant bound)'}
                      </span>
                    </div>
                    <input
                      type="range"
                      min={sl.min}
                      max={sl.max}
                      step={sl.step}
                      value={curVal ?? sl.default}
                      onChange={(e) => setSliderVals((prev) => ({ ...prev, [ex.id]: Number(e.target.value) }))}
                      style={{ width: '100%', marginTop: '0.35rem', accentColor: 'var(--sos-accent)' }}
                    />
                    {ex.expected_behavior && (
                      <div className="sos-muted" style={{ fontSize: '0.78rem', marginTop: '0.2rem' }}>
                        {ex.expected_behavior}
                      </div>
                    )}
                  </div>
                )}

                <table className="sos-table">
                  <thead>
                    <tr><th>Metric</th><th>Baseline</th><th>Method</th><th>Verdict</th></tr>
                  </thead>
                  <tbody>
                    {(liveRun?.metrics ?? ex.metrics).map((m: any, i: number) => (
                      <tr key={i}>
                        <td>{m.label}</td>
                        <td className="sos-mono">{String(m.baseline)}</td>
                        <td className="sos-mono" style={{ fontWeight: 700, color: 'var(--sos-accent)' }}>{String(m.method)}</td>
                        <td>{m.improvement}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>

                <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginTop: '0.2rem' }}>
                  <Button variant="primary" onClick={() => onRunExp(ex.id)}>
                    Re-Run in Sandbox {liveRun ? `(${liveRun.runtime_ms}ms)` : ''}
                  </Button>
                  {sl && (
                    <Button onClick={() => onSweepExp(ex.id)}>
                      Sweep to Break-Point
                    </Button>
                  )}
                </div>

                {sweep && sweep.points.length > 0 && (
                  <div style={{ marginTop: '0.4rem' }}>
                    <LineChart
                      title={`Break-Point Sweep: ${sweep.param_label}`}
                      subtitle={sweep.points[0].metric_label}
                      x={sweep.points.map((p: any) => String(p.x))}
                      unit={sweep.unit || 'val'}
                      series={[
                        {
                          key: 'baseline',
                          label: 'Naive Baseline',
                          values: sweep.points.map((p: any) => Number(p.baseline)),
                          status: 'illustrative',
                        },
                        {
                          key: 'method',
                          label: 'Tested Method',
                          values: sweep.points.map((p: any) => Number(p.method)),
                          status: 'public',
                        },
                      ]}
                    />
                  </div>
                )}
              </div>
            );
          })}
      </div>
    </div>
  );
}
