import React, { useMemo, useState } from 'react';
import { BoundaryNote, Button } from '@mehtama1234/signal-desk-ui';
import { MessageBubble, TaskProgress } from '@mehtama1234/signal-desk-ui/agent';
import type { AgentSource, Sentence, TaskItem, TaskStep, ToolCall } from '@mehtama1234/signal-desk-ui/agent';
import { AdvisorResponse } from '../api';
import { LimitIllustration } from '../components/LimitIllustration';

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
    { k: '2 · Tested Mechanism', v: top ? top.title.slice(0, 34) + (top.title.length > 34 ? '…' : '') : '—', accent: false },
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
  onRun,
  onJumpToLab,
}: {
  problem: string;
  onChangeProblem: (val: string) => void;
  diagnosis: AdvisorResponse | null;
  busy: boolean;
  onRun: (text?: string) => void;
  onJumpToLab: (limit: string) => void;
}) {
  const [pickedSource, setPickedSource] = useState<number | null>(null);

  const { agentSources, agentSentences, taskSteps, taskCalls, taskItems } = useMemo(() => {
    if (!diagnosis) {
      return {
        agentSources: [] as AgentSource[],
        agentSentences: [] as Sentence[],
        taskSteps: [] as TaskStep[],
        taskCalls: [] as ToolCall[],
        taskItems: [] as TaskItem[],
      };
    }

    const sources: AgentSource[] = diagnosis.candidate_approaches.map((c, idx) => ({
      n: idx + 1,
      title: `${c.title} (${c.arena} · ${c.org})`,
      status: c.claims_allowed ? 'public' : 'reading',
    }));

    const sentences: Sentence[] = [
      {
        text: diagnosis.plain_diagnosis,
        source: sources[0]?.n,
      },
      ...diagnosis.candidate_approaches.slice(0, 3).map((c, idx) => ({
        text: `${c.title}: ${c.why_it_helps}`,
        source: idx + 1,
      })),
    ];

    const steps: TaskStep[] = [
      { label: '1 · Classify primary & secondary fundamental limits', state: 'done' },
      { label: '2 · Retrieve cross-domain candidate mechanisms from SQLite graph', state: 'done' },
      { label: '3 · Detect coupled-limit tradeoffs (e.g. Bode / reward hacking)', state: 'done' },
      { label: '4 · Verify every citation ID & SHA-256 Disproof Lab receipt', state: 'done' },
    ];

    const calls: ToolCall[] = [
      { tool: 'limit_classifier', detail: diagnosis.primary_limit, result: `secondary: ${diagnosis.secondary_limits.join(', ') || 'none'}` },
      {
        tool: 'db_citation_verifier',
        detail: `${diagnosis.candidate_approaches.length} DB citations verified`,
        result: `${diagnosis.ungrounded_citations_blocked} ungrounded blocked`,
      },
    ];

    const items: TaskItem[] = diagnosis.candidate_approaches.map((c) => ({
      label: c.title.slice(0, 28),
      verdict: c.claims_allowed ? 'match' : 'check',
    }));

    return { agentSources: sources, agentSentences: sentences, taskSteps: steps, taskCalls: calls, taskItems: items };
  }, [diagnosis]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.1rem' }}>
      <div className="sos-card no-print">
        <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.45rem' }}>
          <h3 style={{ margin: 0 }}>Describe Your Engineering Bottleneck</h3>
          <span className="sos-mono sos-muted" style={{ fontSize: '0.78rem' }}>
            4-Stage Grounded Engine · 8/8 Golden Eval · Zero Hallucinated Citations
          </span>
        </div>
        <textarea
          className="sos-textarea"
          value={problem}
          onChange={(e) => onChangeProblem(e.target.value)}
          placeholder="Describe your physics, control, RL, or distributed systems failure mode..."
        />
        <div className="sos-row" style={{ marginTop: '0.65rem', justifyContent: 'space-between' }}>
          <div className="sos-row">
            <Button variant="primary" disabled={busy} onClick={() => onRun()}>
              {busy ? 'Diagnosing…' : 'Diagnose Bottleneck'}
            </Button>
            {diagnosis && (
              <Button variant="secondary" onClick={() => window.print()}>
                Print / Export PDF Brief
              </Button>
            )}
          </div>
          <div className="sos-row">
            <span className="sos-muted" style={{ fontSize: '0.78rem' }}>Presets:</span>
            {ADVISOR_PRESETS.map((p, idx) => (
              <button
                key={idx}
                className="sos-tab"
                style={{ fontSize: '0.76rem', padding: '0.22rem 0.55rem' }}
                onClick={() => {
                  onChangeProblem(p);
                  onRun(p);
                }}
              >
                Case #{idx + 1}
              </button>
            ))}
          </div>
        </div>
      </div>

      {diagnosis && (
        <>
          <div className="sos-card no-print">
            <TaskProgress
              title="4-Stage Grounded Diagnostic Pipeline"
              scope="Read only. Every cited signal ID is verified against the SQLite knowledge graph."
              steps={taskSteps}
              calls={taskCalls}
              items={taskItems}
              verdictWords={{
                match: 'verified meaning-review',
                check: 'draft awaiting review',
                missing: 'not found in DB',
              }}
            />
          </div>

          <div className="sos-grid-2">
            <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
              <div className="sos-row" style={{ justifyContent: 'space-between' }}>
                <span className="sos-pill accent">Primary Limit: {diagnosis.primary_limit}</span>
                <span className="sos-pill ok">
                  {diagnosis.candidate_approaches.length} DB-verified citations · {diagnosis.ungrounded_citations_blocked} ungrounded blocked
                </span>
              </div>

              <BlueprintFlowDiagram diagnosis={diagnosis} />

              <LimitIllustration limit={diagnosis.primary_limit} compact />

              <MessageBubble
                role="assistant"
                author="Bottleneck Advisor"
                sentences={agentSentences}
                sources={agentSources}
                pickedSource={pickedSource}
                onPickSource={setPickedSource}
                showReceipt
              />

              {diagnosis.secondary_limits.length > 0 && (
                <BoundaryNote>
                  <strong>Coupled Secondary Limits:</strong> Solving <code>{diagnosis.primary_limit}</code> interacts with{' '}
                  <code>{diagnosis.secondary_limits.join(', ')}</code>. Verify the disproof test before scaling.
                </BoundaryNote>
              )}
            </div>

            <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.7rem' }}>
              <h3 style={{ margin: 0 }}>Grounded Candidate Mechanisms</h3>
              {diagnosis.candidate_approaches.map((c, idx) => {
                const highlighted = pickedSource === idx + 1;
                return (
                  <div
                    key={c.signal_id}
                    className="sos-card"
                    style={{
                      padding: '0.75rem',
                      background: highlighted ? 'var(--sos-accent-soft)' : 'var(--sos-subtle)',
                      borderColor: highlighted ? 'var(--sos-accent)' : undefined,
                    }}
                  >
                    <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.25rem' }}>
                      <span className="sos-pill accent">[{idx + 1}] {c.arena}</span>
                      {!c.claims_allowed && <span className="sos-pill draft">Draft · Awaiting Review</span>}
                    </div>
                    <div style={{ fontWeight: 700, fontSize: '0.92rem' }}>{c.title}</div>
                    <p style={{ margin: '0.3rem 0', fontSize: '0.84rem' }}>
                      <strong>Mechanism:</strong> {c.why_it_helps}
                    </p>
                    <p style={{ margin: '0.2rem 0', fontSize: '0.82rem' }}>
                      <strong>Where it breaks:</strong> {c.where_it_breaks}
                    </p>
                    <p className="sos-muted" style={{ margin: 0, fontSize: '0.82rem' }}>
                      <strong>Disproof test:</strong> {c.disproof_test}
                    </p>
                  </div>
                );
              })}

              {diagnosis.recommended_disproof_experiments.length > 0 && (
                <div style={{ marginTop: '0.35rem' }}>
                  <div className="sos-mono sos-muted" style={{ fontSize: '0.75rem', marginBottom: '0.35rem' }}>
                    RECOMMENDED DISPROOF LAB VERIFICATION
                  </div>
                  {diagnosis.recommended_disproof_experiments.map((e) => (
                    <div key={e.experiment_id} className="sos-row" style={{ justifyContent: 'space-between', padding: '0.35rem 0' }}>
                      <span style={{ fontSize: '0.84rem' }}>
                        <strong>{e.experiment_id}</strong> — {e.title}
                      </span>
                      <Button variant="secondary" size="sm" onClick={() => onJumpToLab(diagnosis.primary_limit)}>
                        Run in Lab →
                      </Button>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </>
      )}
    </div>
  );
}
