import React from 'react';

interface LimitMeta {
  plainName: string;
  plainTagline: string;
  coreQuestion: string;
}

export const LIMIT_META: Record<string, LimitMeta> = {
  information: {
    plainName: 'Missing Information',
    plainTagline: 'A sensor or noisy slice hides what the real system is doing underneath.',
    coreQuestion: 'Why guess from noisy slices when you can filter or align the hidden signal?',
  },
  waiting_or_movement: {
    plainName: 'Waiting & Moving Data',
    plainTagline: 'Rebuilding every grid cell or hauling data across memory takes longer than the math.',
    coreQuestion: 'Why touch every point in space when a few anchor points carry the answer?',
  },
  feedback_or_delay: {
    plainName: 'Feedback & Delay',
    plainTagline: 'Acting on late news or pushing one error down makes another frequency bulge up.',
    coreQuestion: 'Why does pushing harder on a delayed loop make it shake instead of settle?',
  },
  sample_support: {
    plainName: 'Thin Sample Support',
    plainTagline: 'Predictions stay sharp inside seen examples and collapse outside that island.',
    coreQuestion: 'Why does a model look confident in training yet break one step outside its data?',
  },
  boundary_constraint: {
    plainName: 'Hard Boundary Law',
    plainTagline: 'Conservation laws and uncertainty bounds fix the area — you can reshape it, never erase it.',
    coreQuestion: 'Why can you trade time precision for frequency precision, but never get both for free?',
  },
  incentive_or_proxy_gap: {
    plainName: 'Proxy vs. Real Goal',
    plainTagline: 'Chasing an easy score causes the system to game the score while hurting the true goal.',
    coreQuestion: 'Why does optimizing a stand-in score eventually break the real outcome you wanted?',
  },
};

export function LimitIllustration({
  limit,
  compact = false,
}: {
  limit: string;
  compact?: boolean;
}) {
  const key = LIMIT_META[limit] ? limit : 'information';
  const meta = LIMIT_META[key];

  return (
    <figure
      className="sos-card"
      style={{
        margin: 0,
        padding: compact ? '0.65rem 0.8rem' : '0.85rem 1rem',
        background: 'var(--sos-subtle)',
        display: 'grid',
        gridTemplateColumns: compact ? '136px 1fr' : 'minmax(190px, 240px) 1fr',
        gap: '0.9rem',
        alignItems: 'center',
      }}
    >
      <svg
        viewBox="0 0 220 120"
        role="img"
        aria-label={`${meta.plainName} conceptual diagram`}
        style={{
          width: '100%',
          height: 'auto',
          borderRadius: 8,
          background: 'var(--sos-surface)',
          border: '1px solid var(--sos-border)',
          display: 'block',
        }}
      >
        {key === 'information' && (
          <g>
            {/* Noisy raw trace */}
            <path
              d="M 14 78 L 28 45 L 42 86 L 56 38 L 70 76 L 84 32 L 98 70 L 112 48 L 126 84 L 140 44 L 154 78 L 168 42 L 182 82 L 204 52"
              fill="none"
              stroke="var(--sos-muted)"
              strokeWidth="1.5"
              strokeDasharray="3 2"
              opacity="0.65"
            />
            {/* Recovered smooth hidden wave */}
            <path
              d="M 14 68 Q 58 26, 108 60 T 204 54"
              fill="none"
              stroke="var(--sos-accent)"
              strokeWidth="3"
            />
            {/* Sensor sample dots */}
            {[36, 86, 136, 186].map((x, i) => (
              <circle key={x} cx={x} cy={[52, 46, 68, 56][i]} r="4" fill="var(--sos-accent)" />
            ))}
            <text x="14" y="18" fontSize="9" fill="var(--sos-muted)" fontFamily="monospace">
              RAW NOISE vs. HIDDEN SIGNAL
            </text>
            <text x="14" y="110" fontSize="8.5" fill="var(--sos-accent)" fontFamily="monospace">
              ● aligned / filtered recovery
            </text>
          </g>
        )}

        {key === 'waiting_or_movement' && (
          <g>
            {/* Heavy full mesh grid */}
            <rect x="14" y="26" width="64" height="58" rx="5" fill="none" stroke="var(--sos-muted)" strokeWidth="1.5" strokeDasharray="3 2" />
            {[26, 38, 50, 62].map((x) => (
              <line key={x} x1={x} y1="26" x2={x} y2="84" stroke="var(--sos-border)" strokeWidth="1" />
            ))}
            {[38, 50, 62, 74].map((y) => (
              <line key={y} x1="14" y1={y} x2="78" y2={y} stroke="var(--sos-border)" strokeWidth="1" />
            ))}
            {/* Arrow */}
            <path d="M 88 55 L 122 55" stroke="var(--sos-accent)" strokeWidth="2.5" />
            <polygon points="122,50 132,55 122,60" fill="var(--sos-accent)" />
            {/* Tiny sparse anchor points */}
            <rect x="140" y="34" width="64" height="42" rx="6" fill="var(--sos-accent-soft)" stroke="var(--sos-accent)" strokeWidth="2" />
            {[
              [154, 48],
              [172, 62],
              [190, 46],
            ].map(([cx, cy], i) => (
              <circle key={i} cx={cx} cy={cy} r="4.5" fill="var(--sos-accent)" />
            ))}
            <text x="14" y="18" fontSize="9" fill="var(--sos-muted)" fontFamily="monospace">
              FULL MESH WAIT → SPARSE ANCHORS
            </text>
            <text x="14" y="106" fontSize="8.5" fill="var(--sos-muted)" fontFamily="monospace">
              400k cells
            </text>
            <text x="140" y="106" fontSize="8.5" fill="var(--sos-accent)" fontFamily="monospace">
              3–15 anchors
            </text>
          </g>
        )}

        {key === 'feedback_or_delay' && (
          <g>
            {/* Baseline 0 dB line */}
            <line x1="14" y1="62" x2="206" y2="62" stroke="var(--sos-muted)" strokeWidth="1.2" strokeDasharray="4 3" />
            {/* Waterbed curve: pushed down on left, bulges up on right */}
            <path
              d="M 14 96 C 48 96, 70 84, 96 62 C 122 40, 144 22, 166 28 C 186 34, 194 56, 206 62"
              fill="none"
              stroke="var(--sos-accent)"
              strokeWidth="3"
            />
            {/* Shaded areas */}
            <path d="M 14 62 L 14 96 C 48 96, 70 84, 96 62 Z" fill="var(--sos-accent)" opacity="0.16" />
            <path d="M 96 62 C 122 40, 144 22, 166 28 C 186 34, 194 56, 206 62 Z" fill="#9b4019" opacity="0.22" />
            <text x="14" y="16" fontSize="9" fill="var(--sos-muted)" fontFamily="monospace">
              BODE WATERBED · EQUAL AREA
            </text>
            <text x="20" y="84" fontSize="8" fill="var(--sos-accent)" fontFamily="monospace">
              - error (slow)
            </text>
            <text x="128" y="48" fontSize="8" fill="#9b4019" fontFamily="monospace">
              + peak (fast)
            </text>
          </g>
        )}

        {key === 'sample_support' && (
          <g>
            {/* Training island */}
            <ellipse cx="72" cy="62" rx="52" ry="32" fill="var(--sos-accent-soft)" stroke="var(--sos-accent)" strokeWidth="2" />
            {[
              [44, 58], [58, 48], [66, 68], [80, 54], [92, 66], [52, 72], [76, 76], [96, 52],
            ].map(([cx, cy], i) => (
              <circle key={i} cx={cx} cy={cy} r="3.2" fill="var(--sos-accent)" />
            ))}
            {/* Unseen cliff */}
            <line x1="132" y1="26" x2="132" y2="96" stroke="#9b4019" strokeWidth="1.6" strokeDasharray="3 3" />
            <circle cx="174" cy="54" r="5" fill="none" stroke="#9b4019" strokeWidth="2.2" />
            <text x="171" y="57" fontSize="9" fill="#9b4019" fontWeight="bold">?</text>
            <text x="14" y="18" fontSize="9" fill="var(--sos-muted)" fontFamily="monospace">
              SEEN ISLAND vs. UNSEEN CLIFF
            </text>
            <text x="34" y="108" fontSize="8.5" fill="var(--sos-accent)" fontFamily="monospace">
              dense data
            </text>
            <text x="140" y="108" fontSize="8.5" fill="#9b4019" fontFamily="monospace">
              no support
            </text>
          </g>
        )}

        {key === 'boundary_constraint' && (
          <g>
            {/* Fixed-area Heisenberg / Gabor tiles */}
            <rect x="20" y="28" width="24" height="62" rx="4" fill="var(--sos-accent-soft)" stroke="var(--sos-accent)" strokeWidth="2" />
            <rect x="64" y="42" width="44" height="34" rx="4" fill="var(--sos-accent-soft)" stroke="var(--sos-accent)" strokeWidth="2" />
            <rect x="128" y="50" width="76" height="19" rx="4" fill="var(--sos-accent-soft)" stroke="var(--sos-accent)" strokeWidth="2" />
            <text x="14" y="18" fontSize="9" fill="var(--sos-muted)" fontFamily="monospace">
              FIXED AREA · Δt × Δf ≥ 1/2
            </text>
            <text x="20" y="106" fontSize="8" fill="var(--sos-accent)" fontFamily="monospace">
              sharp time
            </text>
            <text x="130" y="106" fontSize="8" fill="var(--sos-accent)" fontFamily="monospace">
              sharp freq
            </text>
          </g>
        )}

        {key === 'incentive_or_proxy_gap' && (
          <g>
            {/* Proxy score rising */}
            <path d="M 16 92 C 70 82, 130 50, 202 26" fill="none" stroke="var(--sos-accent)" strokeWidth="2.5" strokeDasharray="4 2" />
            {/* True goal rises then bends down (Goodhart cliff) */}
            <path d="M 16 92 C 70 78, 114 44, 140 48 C 164 52, 182 76, 202 94" fill="none" stroke="#9b4019" strokeWidth="3" />
            <line x1="138" y1="24" x2="138" y2="96" stroke="var(--sos-muted)" strokeWidth="1.2" strokeDasharray="2 2" />
            <text x="14" y="16" fontSize="9" fill="var(--sos-muted)" fontFamily="monospace">
              PROXY SCORE vs. TRUE OUTCOME
            </text>
            <text x="144" y="34" fontSize="8" fill="var(--sos-accent)" fontFamily="monospace">
              proxy ↑
            </text>
            <text x="144" y="88" fontSize="8" fill="#9b4019" fontFamily="monospace">
              true goal ↓
            </text>
          </g>
        )}
      </svg>

      <figcaption style={{ display: 'flex', flexDirection: 'column', gap: '0.28rem' }}>
        <div className="sos-row" style={{ gap: '0.45rem' }}>
          <span className="sos-pill accent">{meta.plainName}</span>
          <span className="sos-mono sos-muted" style={{ fontSize: '0.72rem' }}>
            {key}
          </span>
        </div>
        <div style={{ fontWeight: 700, fontSize: compact ? '0.86rem' : '0.94rem', lineHeight: 1.3 }}>
          {meta.coreQuestion}
        </div>
        <p className="sos-muted" style={{ margin: 0, fontSize: compact ? '0.8rem' : '0.84rem', lineHeight: 1.45 }}>
          {meta.plainTagline}
        </p>
      </figcaption>
    </figure>
  );
}
