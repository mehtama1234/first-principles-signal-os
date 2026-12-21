import React, { useState } from 'react';
import { Button } from '@mehtama1234/signal-desk-ui';
import { LibraryPillar } from '../api';
import { LIMIT_META } from './LimitIllustration';
import { PillarBespokeDiagram } from './PillarBespokeDiagram';

interface ChartSpec {
  headline: string;
  subtitle: string;
  unit: string;
  baselineLabel: string;
  baselineVal: number;
  baselineDisplay: string;
  fixLabel: string;
  fixVal: number;
  fixDisplay: string;
  gainBadge: string;
  higherIsBetter?: boolean;
}

const PILLAR_CHARTS: Record<string, ChartSpec> = {
  'svd-low-rank-coordinates': {
    headline: 'Top-Pattern Energy Captured on a Moving Pulse',
    subtitle: 'Lab 01 · Fixed grid splits one moving wave into many modes; aligning frames restores 100% capture.',
    unit: '%',
    baselineLabel: 'Fixed Grid (Unaligned)',
    baselineVal: 20.11,
    baselineDisplay: '20.11%',
    fixLabel: 'Aligned Co-Moving Frame',
    fixVal: 100.0,
    fixDisplay: '100.00%',
    gainBadge: '4.97× gain',
    higherIsBetter: true,
  },
  'fourier-wavelets-multiscale': {
    headline: 'Time × Frequency Spread Product (Lower Is Sharper, Floor = 0.500)',
    subtitle: 'Lab 02 & exp_09 · Sharp box edges splatter false frequencies (6.882) vs. smooth bell floor (0.500).',
    unit: '',
    baselineLabel: 'Sharp Box-Cut Window',
    baselineVal: 6.882,
    baselineDisplay: '6.882',
    fixLabel: 'Smooth Bell Window (Floor)',
    fixVal: 0.5,
    fixDisplay: '0.500',
    gainBadge: '13.7× sharper',
  },
  'sparsity-compressed-sensing': {
    headline: 'Slope Error Under 10% Corrupted Sensor Readings',
    subtitle: 'Lab 03 · Squaring errors lets a few glitches drag the line off by 75%; plain absolute cost stays at 0.50%.',
    unit: '%',
    baselineLabel: 'Squared Error (L2)',
    baselineVal: 75.02,
    baselineDisplay: '75.02%',
    fixLabel: 'Absolute Error (L1)',
    fixVal: 0.5,
    fixDisplay: '0.50%',
    gainBadge: '150× lower error',
  },
  'sindy-governing-equations': {
    headline: 'Equation Coefficient Error Under 5% Measurement Noise',
    subtitle: 'Lab 04 · Subtracting noisy neighbors explodes static (1006.7%); smooth test curves cut error to 0.41%.',
    unit: '%',
    baselineLabel: 'Pointwise Differences',
    baselineVal: 1006.67,
    baselineDisplay: '1006.67%',
    fixLabel: 'Weak-Form Test Curves',
    fixVal: 0.41,
    fixDisplay: '0.41%',
    gainBadge: '2,455× lower error',
  },
  'dmd-koopman-linear-lifting': {
    headline: 'Held-Out Forecast Error Under New Control Inputs',
    subtitle: 'Lab 05 · Mixing motor push into natural drift fails on new inputs (1.616) vs. separated drift + push (0.0).',
    unit: 'RMSE',
    baselineLabel: 'Ignoring Control Push',
    baselineVal: 1.616,
    baselineDisplay: '1.616',
    fixLabel: 'Separated Drift + Push',
    fixVal: 0.001,
    fixDisplay: '9.4×10⁻¹⁶',
    gainBadge: 'Exact separation',
  },
  'reduced-order-models-fluids': {
    headline: 'Grid Cells Evaluated per Time Step (Nonlinear Physics)',
    subtitle: 'Lab 06 · Greedy anchor cells cut online nonlinear work by 25× while keeping held-out error at 0.63%.',
    unit: 'cells',
    baselineLabel: 'Full Mesh Evaluation',
    baselineVal: 200,
    baselineDisplay: '200 cells',
    fixLabel: 'Greedy Anchor Points',
    fixVal: 8,
    fixDisplay: '8 cells',
    gainBadge: '25× less work',
  },
  'feedback-control-waterbed-limits': {
    headline: 'Mandatory Disturbance Amplification Area (Bode Integral)',
    subtitle: 'Lab 07 · An unstable plant (pole p = 1) forces a mandatory positive error bulge (3.081 vs. 0.013 stable).',
    unit: '',
    baselineLabel: 'Unstable Plant (p = 1)',
    baselineVal: 3.081,
    baselineDisplay: '3.081 (≈ π)',
    fixLabel: 'Stable Plant Reference',
    fixVal: 0.013,
    fixDisplay: '0.013',
    gainBadge: 'Hard physical law',
  },
  'observability-kalman-validation': {
    headline: 'Position Tracking Error Under Small Unmodeled Wind',
    subtitle: 'Lab 08 · Trusting physics 100% (Q = 0) blinds the tracker to fresh GPS (4.39) vs. calibrated Q > 0 (0.314).',
    unit: 'RMSE',
    baselineLabel: 'Zero-Q Blind Tracker',
    baselineVal: 4.39,
    baselineDisplay: '4.39',
    fixLabel: 'Calibrated Q > 0 Tracker',
    fixVal: 0.314,
    fixDisplay: '0.314',
    gainBadge: '14× tighter lock',
  },
  'weighted-residuals-pinns-neural-operators': {
    headline: 'True Solution Error When Interior Equation Mismatch Is Tiny (0.000589)',
    subtitle: 'Lab 09 · Weak boundary weight hides a 58.18% real error despite near-zero interior PDE residual.',
    unit: '%',
    baselineLabel: 'Weak Wall Weight (0.005)',
    baselineVal: 58.18,
    baselineDisplay: '58.18% err',
    fixLabel: 'Enforced Wall Weight (100)',
    fixVal: 0.0663,
    fixDisplay: '0.0663% err',
    gainBadge: '877× lower error',
  },
};

export function PillarMeasuredChart({ slug }: { slug: string }) {
  const spec = PILLAR_CHARTS[slug];
  if (!spec) return null;

  const maxV = Math.max(spec.baselineVal, spec.fixVal, 0.001);
  const wBase = Math.max(6, Math.round((spec.baselineVal / maxV) * 340));
  const wFix = Math.max(6, Math.round((spec.fixVal / maxV) * 340));

  const baseColor = spec.higherIsBetter ? '#8c7a6b' : '#c0392b';
  const fixColor = '#1e7e5c';

  return (
    <div className="sos-card" style={{ background: 'var(--sos-subtle)', padding: '0.9rem 1rem' }}>
      <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.35rem' }}>
        <div>
          <div style={{ fontWeight: 700, fontSize: '0.9rem' }}>{spec.headline}</div>
          <div className="sos-muted" style={{ fontSize: '0.8rem', marginTop: '0.1rem' }}>{spec.subtitle}</div>
        </div>
        <span className="sos-pill ok">{spec.gainBadge}</span>
      </div>

      <svg
        viewBox="0 0 540 108"
        role="img"
        aria-label={spec.headline}
        style={{ width: '100%', height: 'auto', display: 'block', marginTop: '0.45rem' }}
      >
        {/* Baseline Row */}
        <text x="0" y="24" fontSize="11" fill="var(--sos-ink)" fontWeight="600">
          {spec.baselineLabel}
        </text>
        <rect x="0" y="31" width="340" height="16" rx="4" fill="var(--sos-surface)" stroke="var(--sos-border)" />
        <rect x="0" y="31" width={wBase} height="16" rx="4" fill={baseColor} />
        <text x="352" y="43" fontSize="12" fill={baseColor} fontFamily="monospace" fontWeight="700">
          {spec.baselineDisplay}
        </text>

        {/* Fix Row */}
        <text x="0" y="72" fontSize="11" fill="var(--sos-ink)" fontWeight="600">
          {spec.fixLabel}
        </text>
        <rect x="0" y="79" width="340" height="16" rx="4" fill="var(--sos-surface)" stroke="var(--sos-border)" />
        <rect x="0" y="79" width={wFix} height="16" rx="4" fill={fixColor} />
        <text x="352" y="91" fontSize="12" fill={fixColor} fontFamily="monospace" fontWeight="700">
          {spec.fixDisplay}
        </text>
      </svg>
    </div>
  );
}

export function PillarSlideDeck({ pillar }: { pillar: LibraryPillar }) {
  const [slide, setSlide] = useState(0);
  const plainLimit = LIMIT_META[pillar.fundamental_limit]?.plainName || pillar.fundamental_limit;
  const total = 5;

  const slides = [
    {
      kicker: 'SLIDE 1 OF 5 · THE REAL PROBLEM (NO BACKGROUND ASSUMED)',
      title: pillar.title,
      body: (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
          <p style={{ margin: 0, fontSize: '1.08rem', lineHeight: 1.55, fontWeight: 600 }}>
            {pillar.question_and_purpose}
          </p>
          <p style={{ margin: 0, fontSize: '0.98rem', lineHeight: 1.6 }}>
            {pillar.layer_1_plain_answer}
          </p>
          <div className="sos-row" style={{ marginTop: '0.25rem' }}>
            {pillar.everyday_words.map((w) => (
              <span key={w} className="sos-pill accent">{w}</span>
            ))}
          </div>
        </div>
      ),
    },
    {
      kicker: `SLIDE 2 OF 5 · BESPOKE DIAGRAM · ${plainLimit.toUpperCase()}`,
      title: LIMIT_META[pillar.fundamental_limit]?.coreQuestion || plainLimit,
      body: <PillarBespokeDiagram slug={pillar.slug} fallbackLimit={pillar.fundamental_limit} />,
    },
    {
      kicker: 'SLIDE 3 OF 5 · DIRECT MECHANISM (NO ANALOGIES, NO BUZZWORDS)',
      title: 'What Changed and Why It Fixes the Bottleneck',
      body: (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', fontSize: '0.96rem', lineHeight: 1.55 }}>
          <div className="sos-card" style={{ background: 'var(--sos-subtle)', padding: '0.75rem' }}>
            <strong>1. What actually changed:</strong> {pillar.why_ladder.what_changed}
          </div>
          <div className="sos-card" style={{ background: 'var(--sos-subtle)', padding: '0.75rem' }}>
            <strong>2. Why that fixes the bottleneck:</strong> {pillar.why_ladder.why_it_helps}
          </div>
          <div className="sos-card" style={{ background: 'var(--sos-accent-soft)', borderColor: 'var(--sos-accent)', padding: '0.75rem' }}>
            <strong>3. Underlying physical / data limit ({plainLimit}):</strong> {pillar.why_ladder.why_that_matters}
          </div>
        </div>
      ),
    },
    {
      kicker: 'SLIDE 4 OF 5 · DETERMINISTIC LAB PROOF (EXACT MEASURED NUMBERS)',
      title: pillar.lab ? `Verified in ${pillar.lab.lab_id}` : 'Measured Quantitative Comparison',
      body: (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
          <PillarMeasuredChart slug={pillar.slug} />
          {pillar.lab && (
            <p style={{ margin: 0, fontSize: '0.94rem', lineHeight: 1.55 }}>{pillar.lab.takeaway}</p>
          )}
        </div>
      ),
    },
    {
      kicker: 'SLIDE 5 OF 5 · WHERE IT BREAKS & HOW TO DISPROVE IT',
      title: 'Hard Boundaries and Falsifiable Test',
      body: (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', fontSize: '0.96rem', lineHeight: 1.55 }}>
          <div className="sos-card" style={{ background: 'var(--sos-subtle)', padding: '0.8rem' }}>
            <strong>Where this approach breaks:</strong> {pillar.boundary}
          </div>
          <div className="sos-card" style={{ background: 'var(--sos-accent-soft)', borderColor: 'var(--sos-accent)', padding: '0.8rem' }}>
            <strong>Disproof test (what would prove this wrong):</strong> {pillar.why_ladder.disproof_test}
          </div>
        </div>
      ),
    },
  ];

  const active = slides[slide];

  return (
    <div
      className="sos-card"
      style={{
        minHeight: 370,
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'space-between',
        gap: '1rem',
        padding: '1.35rem 1.5rem',
        borderWidth: 2,
      }}
    >
      <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
        <div className="sos-row" style={{ justifyContent: 'space-between' }}>
          <span className="sos-mono sos-muted" style={{ fontSize: '0.75rem', fontWeight: 700 }}>
            {active.kicker}
          </span>
          <span className="sos-pill draft">Presentation Mode</span>
        </div>
        <h2 style={{ margin: 0, fontSize: '1.35rem', lineHeight: 1.25 }}>{active.title}</h2>
        <div>{active.body}</div>
      </div>

      <div className="sos-row" style={{ justifyContent: 'space-between', paddingTop: '0.75rem', borderTop: '1px solid var(--sos-border)' }}>
        <div className="sos-row" style={{ gap: '0.35rem' }}>
          {slides.map((_, idx) => (
            <button
              key={idx}
              type="button"
              onClick={() => setSlide(idx)}
              aria-label={`Go to slide ${idx + 1}`}
              style={{
                width: idx === slide ? 26 : 10,
                height: 10,
                borderRadius: 999,
                border: 'none',
                cursor: 'pointer',
                background: idx === slide ? 'var(--sos-accent)' : 'var(--sos-border)',
                transition: 'width 150ms ease',
              }}
            />
          ))}
        </div>
        <div className="sos-row">
          <Button variant="secondary" size="sm" disabled={slide === 0} onClick={() => setSlide((s) => Math.max(0, s - 1))}>
            ← Prev
          </Button>
          <Button variant="primary" size="sm" disabled={slide === total - 1} onClick={() => setSlide((s) => Math.min(total - 1, s + 1))}>
            Next →
          </Button>
          <Button variant="secondary" size="sm" onClick={() => window.print()}>
            Print / PDF
          </Button>
        </div>
      </div>
    </div>
  );
}
