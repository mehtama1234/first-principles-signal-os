import React from 'react';
import { BoundaryNote, Button } from '@mehtama1234/signal-desk-ui';
import { AdvisorResponse } from '../api';

const ADVISOR_PRESETS = [
  'We compressed our 400,000-cell fluid combustion solver down to 15 POD modes, yet every timestep is still almost as slow as the full CFD solver because we have to reconstruct the full mesh to evaluate nonlinear reaction terms.',
  'When we tighten our drone attitude feedback loop to reject slow wind gusts, mid-frequency gyro vibrations suddenly amplify violently and the loop becomes fragile.',
  'Our navigation filter reports 1-meter certainty while the vehicle has drifted 50 meters off course under small unmodeled wind forces, because we assumed our Newton physics model was exact with Q=0.',
  'Our offline RL policy looks amazing in our learned reward model during training, but collapses in real deployment because it exploits out-of-distribution actions that hack the proxy reward.',
  'We are trying to discover the governing PDE of a reaction-diffusion fluid from noisy camera measurements, but finite-difference second derivatives explode with static and sparse regression keeps picking wrong terms.',
];

function BlueprintFlowDiagram({ diagnosis }: { diagnosis: AdvisorResponse }) {
  const top = diagnosis.candidate_approaches[0];
  const exp = diagnosis.recommended_disproof_experiments[0];
  const stages = [
    { k: '1 · Primary Limit', v: diagnosis.primary_limit, accent: true },
    { k: '2 · SOTA Mechanism', v: top ? top.title.slice(0, 34) + (top.title.length > 34 ? '…' : '') : '—', accent: false },
    { k: '3 · Tradeoff Guard', v: diagnosis.secondary_limits[0] || 'boundary_constraint', accent: false },
    { k: '4 · Disproof Gate', v: exp ? exp.experiment_id : 'verify_script', accent: true },
  ];
  return (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', gap: '0.5rem', margin: '0.35rem 0' }}>
      {stages.map((st, idx) => (
        <div
          key={st.k}
          className="sos-card"
          style={{
            padding: '0.6rem 0.75rem',
            borderColor: st.accent ? 'var(--sos-accent)' : undefined,
            background: st.accent ? 'var(--sos-accent-soft)' : 'var(--sos-subtle)',
          }}
        >
          <div className="sos-mono sos-muted" style={{ fontSize: '0.72rem' }}>{st.k}</div>
          <div style={{ fontWeight: 700, fontSize: '0.82rem', marginTop: '0.2rem' }}>{st.v}</div>
          {idx < stages.length - 1 && <div className="sos-mono sos-muted" style={{ fontSize: '0.7rem', marginTop: '0.2rem' }}>→ next stage</div>}
        </div>
      ))}
    </div>
  );
}

export function AdvisorView({
  problem,
  onChangeProblem,
  diagnosis,
  busy,
  onDiagnose,
  onOpenLab,
}: {
  problem: string;
  onChangeProblem: (v: string) => void;
  diagnosis: AdvisorResponse | null;
  busy: boolean;
  onDiagnose: () => void;
  onOpenLab: (expId: string) => void;
}) {
  return (
    <div className="sos-split">
      <div className="sos-card sos-no-print" style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
        <h2 style={{ margin: 0 }}>Bottleneck &amp; Architecture Advisor</h2>
        <p className="sos-muted" style={{ margin: 0, fontSize: '0.86rem' }}>
          Describe a real failure mode. The 4-stage engine diagnoses the active Fundamental Limit, warns of coupled tradeoff risks, and cites strictly DB-verified SOTA approaches + runnable Disproof Tests.
        </p>
        <textarea
          className="sos-textarea"
          value={problem}
          onChange={(e) => onChangeProblem(e.target.value)}
          placeholder="Describe your failure mode..."
        />
        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
          <Button variant="primary" onClick={onDiagnose} disabled={busy}>
            {busy ? 'Diagnosing…' : 'Run First-Principles Diagnosis'}
          </Button>
          {diagnosis && (
            <Button onClick={() => window.print()}>Print / Save PDF Brief</Button>
          )}
        </div>
        <div className="sos-mono sos-muted">Golden Eval Benchmark Presets:</div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.35rem' }}>
          {ADVISOR_PRESETS.map((p, idx) => (
            <button
              key={idx}
              className="sos-nav-btn"
              style={{ textAlign: 'left', borderRadius: 8, fontSize: '0.78rem' }}
              onClick={() => onChangeProblem(p)}
            >
              {p.slice(0, 96)}…
            </button>
          ))}
        </div>
      </div>

      <div className="sos-card">
        {!diagnosis ? (
          <p className="sos-muted">
            Click <strong>Run First-Principles Diagnosis</strong> to generate a grounded Architecture Blueprint and visual flow diagram.
          </p>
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

            <BlueprintFlowDiagram diagnosis={diagnosis} />

            <p style={{ margin: 0, fontSize: '0.92rem' }}>{diagnosis.plain_diagnosis}</p>
            <h3 style={{ margin: '0.35rem 0 0' }}>DB-Verified SOTA Candidate Approaches</h3>
            {diagnosis.candidate_approaches.map((a) => (
              <div key={a.signal_id} className="sos-card sos-card-subtle">
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem', marginBottom: '0.35rem' }}>
                  <span className="sos-pill sos-pill-accent">{a.arena}</span>
                  <span className={a.claims_allowed ? 'sos-pill sos-pill-verified' : 'sos-pill sos-pill-draft'}>
                    {a.claims_allowed ? 'Verified Claim' : `Draft · ${a.review_status.replace(/_/g, ' ')}`}
                  </span>
                </div>
                <strong>{a.title}</strong> <span className="sos-mono sos-muted">({a.org})</span>
                <p style={{ fontSize: '0.85rem', margin: '0.4rem 0' }}>
                  <strong>Why it helps:</strong> {a.why_it_helps}
                </p>
                <BoundaryNote>
                  <strong>Where it breaks:</strong> {a.where_it_breaks}
                </BoundaryNote>
                <p className="sos-muted" style={{ fontSize: '0.82rem', margin: '0.4rem 0 0' }}>
                  <strong>Disproof test:</strong> {a.disproof_test}
                </p>
              </div>
            ))}

            {diagnosis.recommended_disproof_experiments.length > 0 && (
              <div className="sos-no-print">
                <h3 style={{ margin: '0.25rem 0' }}>Run the Disproof Test Immediately</h3>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
                  {diagnosis.recommended_disproof_experiments.map((ex) => (
                    <Button key={ex.experiment_id} onClick={() => onOpenLab(ex.experiment_id)}>
                      Open &amp; Sweep {ex.experiment_id} →
                    </Button>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
