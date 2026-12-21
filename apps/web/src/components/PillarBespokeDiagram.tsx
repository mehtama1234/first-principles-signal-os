import React from 'react';
import { LimitIllustration } from './LimitIllustration';

const BESPOKE_META: Record<string, { title: string; question: string; caption: string }> = {
  'svd-low-rank-coordinates': {
    title: 'Fixed Grid vs. Co-Moving Alignment (SVD)',
    question: 'Why does one sliding pulse split into 15 modes on a fixed grid yet collapse to 1 mode when aligned?',
    caption: 'Lab 01: Fixed grid captures 20.11% energy in mode 1; aligning frame centers restores 100.00% in 1 mode.',
  },
  'fourier-wavelets-multiscale': {
    title: 'Equal-Area Multiresolution Tiling (Δt · Δf ≥ 0.500)',
    question: 'How do wavelets pinpoint fast clicks and slow hums without breaking the 0.500 area floor?',
    caption: 'Lab 02: Narrowing time by 4.00× widens frequency by exact 4.00×; smooth bell hits 0.500 vs. boxcar 6.882.',
  },
  'sparsity-compressed-sensing': {
    title: 'L1 Corner Geometry vs. L2 Outlier Tilt',
    question: 'Why do plain absolute penalties ignore 10% bad readings and snap sparse signals to exact zero?',
    caption: 'Lab 03 & exp_07: L1 cuts outlier slope error from 75.02% to 0.50% and recovers 32/128 sparse samples to 1.75e-15.',
  },
  'sindy-governing-equations': {
    title: 'Moving Derivatives Off Noisy Data (Weak Form)',
    question: 'How does multiplying by a smooth bell curve stop sensor noise from exploding by 1/Δt²?',
    caption: 'Lab 04: Integration by parts moves derivatives onto exact smooth test curves, cutting error from 1006.7% to 0.41%.',
  },
  'dmd-koopman-linear-lifting': {
    title: 'Lifting Curved Motion + Separating Drift (A) from Push (B)',
    question: 'How does adding one derived coordinate make nonlinear motion linear—and why must control inputs be separated?',
    caption: 'Lab 05: Separating A and B cuts held-out forecast error from 1.616 to 9.43e-16.',
  },
  'reduced-order-models-fluids': {
    title: 'Full 400k-Cell Wait vs. 8 Greedy Anchor Points (DEIM)',
    question: 'Why does evaluating nonlinear terms at 8 anchor points reconstruct the whole 200-cell field to 0.63% error?',
    caption: 'Lab 06: 8/200 greedy anchors cut online nonlinear work by 25× with 0.6273% held-out error.',
  },
  'feedback-control-waterbed-limits': {
    title: 'S + T = 1 Crossover, Bode Waterbed & Safety Wall (CBF)',
    question: 'Why does crushing low-frequency wind error force a mid-frequency spike—and how does a safety gate stop wall crossings?',
    caption: 'Lab 07: S+T=1 holds to 3.3e-16; unstable pole p=1 forces integral 3.081 (theory π=3.142); CBF margin ≥ 5.1e-6.',
  },
  'observability-kalman-validation': {
    title: 'Zero-Q Blind Confidence vs. Calibrated Q > 0 Tracking',
    question: 'Why does setting process uncertainty Q = 0 make a tracker ignore real GPS fixes while reporting tiny error bars?',
    caption: 'Lab 08: Zero-Q drifts to RMSE 4.39 (NEES 409,373); calibrated Q > 0 locks to RMSE 0.314 (NEES 1.78).',
  },
  'weighted-residuals-pinns-neural-operators': {
    title: 'Weak Wall Weight Tilt (58.18% Error) & Operator Map (DeepONet / FNO)',
    question: 'Why can a 0.000589 interior PDE residual hide a 58.18% real error—and how do operators avoid retraining?',
    caption: 'Lab 09 & arXiv:2612.17513: Strong-form least squares squares stiffness (64 → 4096); enforcing wall weight cuts error 877× to 0.0663%.',
  },
};

export function PillarBespokeDiagram({ slug, fallbackLimit }: { slug: string; fallbackLimit: string }) {
  const meta = BESPOKE_META[slug];
  if (!meta) return <LimitIllustration limit={fallbackLimit} />;

  return (
    <figure
      className="sos-card"
      style={{
        margin: 0,
        padding: '0.9rem 1rem',
        background: 'var(--sos-subtle)',
        display: 'grid',
        gridTemplateColumns: 'minmax(220px, 280px) 1fr',
        gap: '1rem',
        alignItems: 'center',
      }}
    >
      <svg
        viewBox="0 0 280 140"
        role="img"
        aria-label={meta.title}
        style={{
          width: '100%',
          height: 'auto',
          borderRadius: 8,
          background: 'var(--sos-surface)',
          border: '1px solid var(--sos-border)',
          display: 'block',
        }}
      >
        {slug === 'svd-low-rank-coordinates' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">FIXED GRID (15 MODES)</text>
            <path d="M 14 58 Q 34 26 54 58" fill="none" stroke="#c0392b" strokeWidth="2" opacity="0.45" />
            <path d="M 48 58 Q 68 26 88 58" fill="none" stroke="#c0392b" strokeWidth="2" opacity="0.7" />
            <path d="M 82 58 Q 102 26 122 58" fill="none" stroke="#c0392b" strokeWidth="2.2" />
            <line x1="14" y1="60" x2="128" y2="60" stroke="var(--sos-border)" />
            <path d="M 134 45 L 154 45" stroke="var(--sos-accent)" strokeWidth="2.2" />
            <polygon points="154,40 163,45 154,50" fill="var(--sos-accent)" />
            <text x="168" y="18" fontSize="9.5" fill="#1e7e5c" fontFamily="monospace">ALIGNED (1 MODE)</text>
            <path d="M 178 58 Q 218 18 258 58" fill="rgba(30,126,92,0.16)" stroke="#1e7e5c" strokeWidth="2.8" />
            <line x1="168" y1="60" x2="268" y2="60" stroke="var(--sos-border)" />
            <text x="12" y="88" fontSize="9" fill="var(--sos-muted)" fontFamily="monospace">NOISE FLOOR CUTOFF (RANK 5 vs 57)</text>
            {[50, 38, 28, 22, 16, 7, 6, 5, 5, 4].map((h, i) => (
              <rect key={i} x={14 + i * 24} y={128 - h} width="16" height={h} rx="2" fill={i < 5 ? '#1e7e5c' : '#8c7a6b'} opacity={i < 5 ? 0.9 : 0.45} />
            ))}
            <line x1="12" y1="116" x2="266" y2="116" stroke="#c0392b" strokeWidth="1.5" strokeDasharray="4 3" />
          </g>
        )}

        {slug === 'fourier-wavelets-multiscale' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">WAVELET TILING · AREA = 0.500</text>
            {/* High-freq narrow-time tiles */}
            {[0, 1, 2, 3, 4, 5].map((i) => (
              <rect key={`h${i}`} x={18 + i * 40} y={26} width="36" height="44" rx="3" fill="var(--sos-accent-soft)" stroke="var(--sos-accent)" strokeWidth="1.4" />
            ))}
            {/* Mid-freq balanced tiles */}
            {[0, 1, 2].map((i) => (
              <rect key={`m${i}`} x={18 + i * 80} y={74} width="76" height="24" rx="3" fill="rgba(30,126,92,0.14)" stroke="#1e7e5c" strokeWidth="1.4" />
            ))}
            {/* Low-freq wide-time tile */}
            <rect x="18" y="102" width="236" height="16" rx="3" fill="rgba(30,126,92,0.22)" stroke="#1e7e5c" strokeWidth="1.8" />
            <text x="18" y="132" fontSize="8.5" fill="var(--sos-muted)" fontFamily="monospace">TIME → (sharp clicks top · slow hums bottom)</text>
          </g>
        )}

        {slug === 'sparsity-compressed-sensing' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">L1 CORNERS vs L2 OUTLIER TILT</text>
            {/* L1 Diamond */}
            <line x1="68" y1="30" x2="68" y2="122" stroke="var(--sos-border)" />
            <line x1="20" y1="76" x2="116" y2="76" stroke="var(--sos-border)" />
            <polygon points="68,42 102,76 68,110 34,76" fill="rgba(30,126,92,0.16)" stroke="#1e7e5c" strokeWidth="2.2" />
            <line x1="26" y1="34" x2="112" y2="56" stroke="var(--sos-accent)" strokeWidth="1.8" />
            <circle cx="68" cy="42" r="4.5" fill="#1e7e5c" />
            <text x="20" y="132" fontSize="8.5" fill="#1e7e5c" fontFamily="monospace">L1 hits exact 0</text>
            {/* Outlier fit */}
            <line x1="146" y1="108" x2="262" y2="46" stroke="#1e7e5c" strokeWidth="2.4" />
            <line x1="146" y1="96" x2="262" y2="80" stroke="#c0392b" strokeWidth="2" strokeDasharray="4 3" />
            {[[158, 101], [178, 90], [198, 80], [218, 69], [238, 59]].map(([x, y], i) => (
              <circle key={i} cx={x} cy={y} r="3.2" fill="#1e7e5c" />
            ))}
            <circle cx="250" cy="112" r="5" fill="#c0392b" />
            <text x="148" y="132" fontSize="8.5" fill="#c0392b" fontFamily="monospace">1 glitch tilts L2 (75%)</text>
          </g>
        )}

        {slug === 'sindy-governing-equations' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">DERIVATIVE ON DATA vs TEST CURVE</text>
            {/* Noisy spikes */}
            <path d="M 14 74 L 24 34 L 34 102 L 44 40 L 54 96 L 64 32 L 74 98 L 84 38 L 94 94 L 104 42 L 114 90" fill="none" stroke="#c0392b" strokeWidth="1.8" />
            <text x="14" y="122" fontSize="8.5" fill="#c0392b" fontFamily="monospace">Finite diff: 1006.7% err</text>
            <path d="M 124 68 L 146 68" stroke="var(--sos-accent)" strokeWidth="2.2" />
            <polygon points="146,63 155,68 146,73" fill="var(--sos-accent)" />
            {/* Smooth bump test function */}
            <path d="M 164 96 C 186 96, 194 34, 216 34 C 238 34, 246 96, 268 96" fill="rgba(30,126,92,0.18)" stroke="#1e7e5c" strokeWidth="2.6" />
            <line x1="164" y1="96" x2="268" y2="96" stroke="var(--sos-border)" />
            <text x="162" y="122" fontSize="8.5" fill="#1e7e5c" fontFamily="monospace">Weak form: 0.41% err</text>
          </g>
        )}

        {slug === 'dmd-koopman-linear-lifting' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">CURVED (x1,x2) → LINEAR LIFT (x1,x2,x1²)</text>
            <path d="M 18 102 Q 64 30 112 102" fill="none" stroke="#c0392b" strokeWidth="2.4" />
            <text x="26" y="122" fontSize="8.5" fill="#c0392b" fontFamily="monospace">Nonlinear</text>
            <path d="M 122 72 L 148 72" stroke="var(--sos-accent)" strokeWidth="2.2" />
            <polygon points="148,67 157,72 148,77" fill="var(--sos-accent)" />
            <polygon points="168,94 218,38 266,48 216,104" fill="rgba(30,126,92,0.16)" stroke="#1e7e5c" strokeWidth="2" />
            <line x1="184" y1="86" x2="248" y2="54" stroke="#1e7e5c" strokeWidth="2.6" />
            <text x="166" y="122" fontSize="8.5" fill="#1e7e5c" fontFamily="monospace">A·x + B·u (exact)</text>
          </g>
        )}

        {slug === 'reduced-order-models-fluids' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">200 GRID CELLS → 8 GREEDY ANCHORS</text>
            <path d="M 16 86 Q 74 28 140 76 T 264 56" fill="none" stroke="var(--sos-muted)" strokeWidth="2" strokeDasharray="3 3" />
            <path d="M 16 86 Q 74 28 140 76 T 264 56" fill="none" stroke="#1e7e5c" strokeWidth="2.4" />
            {[28, 62, 92, 126, 160, 194, 224, 254].map((x, i) => (
              <circle key={x} cx={x} cy={[76, 48, 52, 70, 82, 74, 58, 56][i]} r="4.5" fill="var(--sos-accent)" stroke="#fff" strokeWidth="1.2" />
            ))}
            <text x="16" y="122" fontSize="8.5" fill="#1e7e5c" fontFamily="monospace">25× fewer evaluations · 0.6273% error</text>
          </g>
        )}

        {slug === 'feedback-control-waterbed-limits' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">BODE WATERBED + SAFETY WALL (CBF)</text>
            <line x1="14" y1="74" x2="266" y2="74" stroke="var(--sos-muted)" strokeDasharray="4 3" />
            <path d="M 16 112 C 62 112, 92 98, 124 74 C 156 48, 184 26, 212 36 C 236 46, 250 68, 266 74" fill="none" stroke="var(--sos-accent)" strokeWidth="2.8" />
            <path d="M 16 74 L 16 112 C 62 112, 92 98, 124 74 Z" fill="#1e7e5c" opacity="0.2" />
            <path d="M 124 74 C 156 48, 184 26, 212 36 C 236 46, 250 68, 266 74 Z" fill="#c0392b" opacity="0.22" />
            <text x="20" y="100" fontSize="8.5" fill="#1e7e5c" fontFamily="monospace">- slow error</text>
            <text x="158" y="54" fontSize="8.5" fill="#c0392b" fontFamily="monospace">+ mandatory peak (π·p)</text>
            <text x="16" y="130" fontSize="8.5" fill="var(--sos-muted)" fontFamily="monospace">S(ω) + T(ω) = 1 strictly at every ω</text>
          </g>
        )}

        {slug === 'observability-kalman-validation' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">Q=0 BLIND ELLIPSE vs Q&gt;0 LOCK</text>
            {/* True path */}
            <path d="M 18 96 Q 110 72 256 42" fill="none" stroke="#1e7e5c" strokeWidth="2.6" />
            {/* Q=0 diverging straight prediction + tiny overconfident ellipse */}
            <path d="M 18 96 L 244 102" fill="none" stroke="#c0392b" strokeWidth="2" strokeDasharray="4 3" />
            <ellipse cx="244" cy="102" rx="10" ry="6" fill="rgba(192,57,43,0.18)" stroke="#c0392b" strokeWidth="1.5" />
            {/* Q>0 calibrated ellipse on true path */}
            <ellipse cx="244" cy="45" rx="20" ry="13" fill="rgba(30,126,92,0.18)" stroke="#1e7e5c" strokeWidth="1.8" />
            <circle cx="244" cy="45" r="3.5" fill="#1e7e5c" />
            <text x="16" y="128" fontSize="8.5" fill="#c0392b" fontFamily="monospace">Q=0: NEES 409k (blind)</text>
            <text x="152" y="128" fontSize="8.5" fill="#1e7e5c" fontFamily="monospace">Q&gt;0: NEES 1.78</text>
          </g>
        )}

        {slug === 'weighted-residuals-pinns-neural-operators' && (
          <g>
            <text x="12" y="18" fontSize="9.5" fill="var(--sos-muted)" fontFamily="monospace">SAME CURVATURE · TILTED BY WEAK WALLS</text>
            {/* Wall posts */}
            <line x1="26" y1="30" x2="26" y2="112" stroke="var(--sos-ink)" strokeWidth="2" />
            <line x1="254" y1="30" x2="254" y2="112" stroke="var(--sos-ink)" strokeWidth="2" />
            {/* Exact anchored curve u*(x) = sin(pi x) */}
            <path d="M 26 98 Q 140 24 254 98" fill="none" stroke="#1e7e5c" strokeWidth="2.8" />
            <circle cx="26" cy="98" r="4" fill="#1e7e5c" />
            <circle cx="254" cy="98" r="4" fill="#1e7e5c" />
            {/* Tilted weak-BC curve with identical interior curvature! */}
            <path d="M 26 70 Q 140 6 254 58" fill="none" stroke="#c0392b" strokeWidth="2.2" strokeDasharray="5 3" />
            <text x="34" y="46" fontSize="8.5" fill="#c0392b" fontFamily="monospace">w_bc=0.005: 58.18% err</text>
            <text x="34" y="126" fontSize="8.5" fill="#1e7e5c" fontFamily="monospace">w_bc=100: 0.0663% err (877× better)</text>
          </g>
        )}
      </svg>

      <figcaption style={{ display: 'flex', flexDirection: 'column', gap: '0.3rem' }}>
        <span className="sos-pill accent" style={{ alignSelf: 'flex-start' }}>{meta.title}</span>
        <div style={{ fontWeight: 700, fontSize: '0.94rem', lineHeight: 1.32 }}>{meta.question}</div>
        <p className="sos-muted" style={{ margin: 0, fontSize: '0.83rem', lineHeight: 1.45 }}>{meta.caption}</p>
      </figcaption>
    </figure>
  );
}
