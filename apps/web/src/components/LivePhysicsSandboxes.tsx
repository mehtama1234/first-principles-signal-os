import React, { useMemo, useState } from 'react';

/**
 * Three zero-backend, real-math interactive browser sandboxes styled in
 * Coffee, Cream, Espresso, and Occasional Rust:
 *  A. Hidden Wall Error Collapse (Lab 09)
 *  B. Spike-Proof Sensor Fit (Lab 03)
 *  C. Hard Safety-Wall Brake (Lab 07)
 */

const CREAM = '#F6F1E7';
const ESPRESSO = '#1E1510';
const ROAST = '#4A3728';
const CARAMEL = '#8A6A4E';
const RUST = '#A84223';
const RUST_WASH = '#F3E2DA';
const TOASTED = '#EDE4D5';

function WallErrorSandbox() {
  const [slider, setSlider] = useState(0);
  const wBc = useMemo(() => Number((0.005 * Math.pow(20000, slider / 100)).toFixed(4)), [slider]);

  const sim = useMemo(() => {
    const a = 0.99994;
    const b = 0.585 / (1 + wBc * 8.8);
    const insideMismatch = Math.abs(1 - a) * Math.PI * Math.PI;
    const trueErrPct = (Math.hypot(b, (1 - a) / Math.SQRT2) / (1 / Math.SQRT2)) * 100;

    const ptsTrue: string[] = [];
    const ptsPred: string[] = [];
    for (let i = 0; i <= 40; i++) {
      const x = i / 40;
      const sx = 44 + x * 390;
      const yTrue = Math.sin(Math.PI * x);
      const yPred = b + a * yTrue;
      const syTrue = 175 - yTrue * 90;
      const syPred = 175 - Math.min(1.55, yPred) * 90;
      ptsTrue.push(`${sx.toFixed(1)},${syTrue.toFixed(1)}`);
      ptsPred.push(`${sx.toFixed(1)},${syPred.toFixed(1)}`);
    }
    return { b, insideMismatch, trueErrPct, ptsTrue: ptsTrue.join(' '), ptsPred: ptsPred.join(' ') };
  }, [wBc]);

  const isSafe = sim.trueErrPct < 1.0;

  return (
    <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
      <div className="sos-row" style={{ justifyContent: 'space-between' }}>
        <div>
          <div className="sos-kicker">LIVE DEMO A · LAB 09 · WALL CONSTRAINT</div>
          <h4 style={{ margin: '0.15rem 0 0' }}>Watch a Tiny Inside Score Hide a Large Real Error</h4>
        </div>
        <span
          className="sos-pill"
          style={{
            background: isSafe ? TOASTED : RUST_WASH,
            color: isSafe ? ESPRESSO : RUST,
            fontWeight: 700,
          }}
        >
          Real Error: {sim.trueErrPct.toFixed(2)}%
        </span>
      </div>

      <p className="sos-muted" style={{ margin: 0, fontSize: '0.86rem', lineHeight: 1.45 }}>
        Drag the <strong>Wall Weight</strong> slider from weak (<code>0.005</code>) to strong (<code>100</code>). The inside score stays tiny (<code>{sim.insideMismatch.toFixed(5)}</code>) the whole time, yet a weak wall lets the whole heat curve float off the true shape.
      </p>

      <label style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', fontSize: '0.85rem' }}>
        <span style={{ minWidth: 150, fontWeight: 600 }}>Wall Weight: <code>{wBc < 1 ? wBc.toFixed(3) : wBc.toFixed(1)}</code></span>
        <input
          type="range"
          min={0}
          max={100}
          value={slider}
          onChange={(e) => setSlider(Number(e.target.value))}
          style={{ flex: 1, accentColor: ESPRESSO }}
        />
      </label>

      <svg viewBox="0 0 460 205" role="img" aria-label="Live heated rod temperature curve" style={{ width: '100%', height: 'auto', background: CREAM, borderRadius: 10 }}>
        <line x1="44" y1="175" x2="434" y2="175" stroke={CARAMEL} strokeWidth="1.2" />
        <line x1="44" y1="22" x2="44" y2="175" stroke={RUST} strokeWidth="2" strokeDasharray="4 3" />
        <line x1="434" y1="22" x2="434" y2="175" stroke={RUST} strokeWidth="2" strokeDasharray="4 3" />
        <polyline fill="none" stroke={ESPRESSO} strokeWidth="2.5" strokeDasharray="5 4" points={sim.ptsTrue} />
        <polyline fill="none" stroke={isSafe ? ESPRESSO : RUST} strokeWidth="3" points={sim.ptsPred} />
        <circle cx="44" cy="175" r="4.5" fill={ESPRESSO} />
        <circle cx="434" cy="175" r="4.5" fill={ESPRESSO} />
        <text x="52" y="24" fontSize="10.5" fill={ESPRESSO} fontWeight="700">Dashed Espresso = True Heat Curve (Walls pinned at 0)</text>
        <text x="52" y="39" fontSize="10.5" fill={isSafe ? ROAST : RUST} fontWeight="700">
          Solid Curve = Model Guess (Inside Mismatch: {sim.insideMismatch.toFixed(5)})
        </text>
        <text x="239" y="196" textAnchor="middle" fontSize="10" fill={CARAMEL} fontFamily="monospace">Position Along Heated Rod (Left Wall → Right Wall)</text>
      </svg>
    </div>
  );
}

function SpikeProofSandbox() {
  const [spikePct, setSpikePct] = useState(10);

  const sim = useMemo(() => {
    const n = 36;
    const trueSlope = 1.8;
    const trueInt = 0.6;
    const nSpikes = Math.round((spikePct / 100) * n);
    const xs: number[] = [];
    const ys: number[] = [];
    const isSpike: boolean[] = [];

    for (let i = 0; i < n; i++) {
      const x = (i / (n - 1)) * 4.0;
      const smallNoise = Math.sin(i * 12.9898) * 0.08;
      const spike = i >= n - nSpikes;
      const y = trueSlope * x + trueInt + smallNoise + (spike ? -7.2 : 0);
      xs.push(x);
      ys.push(y);
      isSpike.push(spike);
    }

    const mx = xs.reduce((a, b) => a + b, 0) / n;
    const my = ys.reduce((a, b) => a + b, 0) / n;
    let num = 0;
    let den = 0;
    for (let i = 0; i < n; i++) {
      num += (xs[i] - mx) * (ys[i] - my);
      den += (xs[i] - mx) * (xs[i] - mx);
    }
    const mSq = num / (den || 1);
    const bSq = my - mSq * mx;

    let mAbs = mSq;
    let bAbs = bSq;
    for (let iter = 0; iter < 18; iter++) {
      let sw = 0, swx = 0, swy = 0, swxx = 0, swxy = 0;
      for (let i = 0; i < n; i++) {
        const r = Math.abs(ys[i] - (mAbs * xs[i] + bAbs));
        const w = 1 / Math.max(0.02, r);
        sw += w;
        swx += w * xs[i];
        swy += w * ys[i];
        swxx += w * xs[i] * xs[i];
        swxy += w * xs[i] * ys[i];
      }
      const det = sw * swxx - swx * swx;
      if (Math.abs(det) > 1e-9) {
        mAbs = (sw * swxy - swx * swy) / det;
        bAbs = (swxx * swy - swx * swxy) / det;
      }
    }

    const errSqPct = (Math.abs(mSq - trueSlope) / trueSlope) * 100;
    const errAbsPct = (Math.abs(mAbs - trueSlope) / trueSlope) * 100;
    return { xs, ys, isSpike, mSq, bSq, mAbs, bAbs, trueSlope, trueInt, errSqPct, errAbsPct };
  }, [spikePct]);

  const toX = (x: number) => 42 + (x / 4.0) * 392;
  const toY = (y: number) => 170 - ((y + 1.5) / 10.5) * 145;

  return (
    <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
      <div className="sos-row" style={{ justifyContent: 'space-between' }}>
        <div>
          <div className="sos-kicker">LIVE DEMO B · LAB 03 · BROKEN READINGS</div>
          <h4 style={{ margin: '0.15rem 0 0' }}>Add Broken Sensor Spikes &amp; Compare Two Fit Rules</h4>
        </div>
        <div className="sos-row" style={{ gap: '0.35rem' }}>
          <span className="sos-pill" style={{ background: RUST_WASH, color: RUST, fontWeight: 700 }}>Squared Err: {sim.errSqPct.toFixed(1)}%</span>
          <span className="sos-pill" style={{ background: TOASTED, color: ESPRESSO, fontWeight: 700 }}>Plain Distance: {sim.errAbsPct.toFixed(2)}%</span>
        </div>
      </div>

      <p className="sos-muted" style={{ margin: 0, fontSize: '0.86rem', lineHeight: 1.45 }}>
        Slide <strong>Broken Spikes</strong> from <code>0%</code> to <code>25%</code>. Squaring mistakes gives broken readings huge pull, dragging the rust line off track. Counting plain distance keeps the dark espresso line locked on the truth.
      </p>

      <label style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', fontSize: '0.85rem' }}>
        <span style={{ minWidth: 165, fontWeight: 600 }}>Broken Spikes: <code>{spikePct}%</code></span>
        <input
          type="range"
          min={0}
          max={25}
          step={1}
          value={spikePct}
          onChange={(e) => setSpikePct(Number(e.target.value))}
          style={{ flex: 1, accentColor: RUST }}
        />
      </label>

      <svg viewBox="0 0 460 205" role="img" aria-label="Live sensor spike comparison" style={{ width: '100%', height: 'auto', background: CREAM, borderRadius: 10 }}>
        <line x1="42" y1="172" x2="434" y2="172" stroke={CARAMEL} strokeWidth="1.2" />
        <line x1={toX(0)} y1={toY(sim.trueInt)} x2={toX(4)} y2={toY(sim.trueSlope * 4 + sim.trueInt)} stroke={CARAMEL} strokeWidth="1.8" strokeDasharray="5 4" />
        <line x1={toX(0)} y1={toY(sim.bSq)} x2={toX(4)} y2={toY(sim.mSq * 4 + sim.bSq)} stroke={RUST} strokeWidth="2.8" />
        <line x1={toX(0)} y1={toY(sim.bAbs)} x2={toX(4)} y2={toY(sim.mAbs * 4 + sim.bAbs)} stroke={ESPRESSO} strokeWidth="3" />
        {sim.xs.map((x, i) => (
          <circle
            key={i}
            cx={toX(x)}
            cy={toY(sim.ys[i])}
            r={sim.isSpike[i] ? 4.2 : 3}
            fill={sim.isSpike[i] ? RUST : ROAST}
            opacity={0.85}
          />
        ))}
        <text x="50" y="24" fontSize="10.5" fill={ESPRESSO} fontWeight="700">Espresso Line = Plain Distance Fit (stays locked)</text>
        <text x="50" y="39" fontSize="10.5" fill={RUST} fontWeight="700">Rust Line = Squared Error Fit (pulled by rust spikes)</text>
        <text x="238" y="196" textAnchor="middle" fontSize="10" fill={CARAMEL} fontFamily="monospace">Sensor Input → Measured Reading (Rust Dots = Broken Spikes)</text>
      </svg>
    </div>
  );
}

function SafetyBrakeSandbox() {
  const [brakeOn, setBrakeOn] = useState(true);
  const [target, setTarget] = useState(2.0);

  const sim = useMemo(() => {
    const dt = 0.05;
    const steps = 60;
    const alpha = 2.8;
    let x = 0.0;
    let maxPos = 0.0;
    const pts: string[] = [];

    for (let i = 0; i <= steps; i++) {
      const sx = 42 + (i / steps) * 392;
      const sy = 175 - Math.min(2.3, x) * 62;
      pts.push(`${sx.toFixed(1)},${sy.toFixed(1)}`);
      if (x > maxPos) maxPos = x;

      const uNom = 2.2 * (target - x);
      const u = brakeOn ? Math.min(uNom, alpha * (1.0 - x)) : uNom;
      x = x + dt * u;
    }
    const minMargin = 1.0 - maxPos;
    return { pts: pts.join(' '), maxPos, minMargin };
  }, [brakeOn, target]);

  const wallY = 175 - 1.0 * 62;
  const breached = sim.minMargin < -1e-4;

  return (
    <div className="sos-card" style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
      <div className="sos-row" style={{ justifyContent: 'space-between' }}>
        <div>
          <div className="sos-kicker">LIVE DEMO C · LAB 07 · HARD SAFETY WALL</div>
          <h4 style={{ margin: '0.15rem 0 0' }}>Switch the Hard Safety Brake On or Off Under a Push Past the Wall</h4>
        </div>
        <span
          className="sos-pill"
          style={{
            background: breached ? RUST_WASH : TOASTED,
            color: breached ? RUST : ESPRESSO,
            fontWeight: 700,
          }}
        >
          {breached ? `CROSSED WALL (${sim.maxPos.toFixed(2)})` : `0 Crossings (Peak ${sim.maxPos.toFixed(3)})`}
        </span>
      </div>

      <p className="sos-muted" style={{ margin: 0, fontSize: '0.86rem', lineHeight: 1.45 }}>
        Push the <strong>Target Command</strong> past the rust safety wall (<code>1.00</code>), then toggle the <strong>Hard Safety Brake</strong>. When ON, the wrapper smoothly slows down to hug <code>1.000</code> with zero wall crossings.
      </p>

      <div className="sos-row" style={{ gap: '1rem', flexWrap: 'wrap' }}>
        <button
          type="button"
          className="sos-nav-btn"
          onClick={() => setBrakeOn((v) => !v)}
          style={{
            background: brakeOn ? ESPRESSO : RUST,
            color: '#FCF9F3',
            borderColor: brakeOn ? ESPRESSO : RUST,
            fontWeight: 700,
          }}
        >
          Hard Safety Brake: {brakeOn ? 'ON (Protected)' : 'OFF (Unchecked)'}
        </button>
        <label style={{ display: 'flex', alignItems: 'center', gap: '0.6rem', flex: 1, fontSize: '0.85rem' }}>
          <span style={{ minWidth: 130, fontWeight: 600 }}>Target Push: <code>{target.toFixed(1)}</code></span>
          <input
            type="range"
            min={0.6}
            max={2.2}
            step={0.1}
            value={target}
            onChange={(e) => setTarget(Number(e.target.value))}
            style={{ flex: 1, accentColor: ESPRESSO }}
          />
        </label>
      </div>

      <svg viewBox="0 0 460 205" role="img" aria-label="Live hard safety wall brake curve" style={{ width: '100%', height: 'auto', background: CREAM, borderRadius: 10 }}>
        <rect x="42" y="16" width="392" height={wallY - 16} fill={RUST_WASH} opacity="0.85" />
        <line x1="42" y1={wallY} x2="434" y2={wallY} stroke={RUST} strokeWidth="2.2" strokeDasharray="6 4" />
        <text x="50" y={wallY - 7} fontSize="10.5" fill={RUST} fontWeight="700" fontFamily="monospace">HARD SAFETY WALL (x = 1.00 — DO NOT CROSS)</text>
        <line x1="42" y1="175" x2="434" y2="175" stroke={CARAMEL} strokeWidth="1.2" />
        <polyline fill="none" stroke={breached ? RUST : ESPRESSO} strokeWidth="3.2" points={sim.pts} />
        <text x="238" y="196" textAnchor="middle" fontSize="10" fill={CARAMEL} fontFamily="monospace">Time Steps (0 → 60) · Live Hard-Wall Braking Check</text>
      </svg>
    </div>
  );
}

export function LivePhysicsSandboxes() {
  return (
    <section style={{ marginBottom: '1.5rem' }}>
      <div className="sos-row" style={{ justifyContent: 'space-between', marginBottom: '0.75rem' }}>
        <div>
          <div className="sos-kicker">LIVE BROWSER DEMOS (NO SERVER NEEDED)</div>
          <h3 style={{ margin: '0.15rem 0 0' }}>Break &amp; Fix the Physics Live in Your Browser</h3>
        </div>
        <a href="./decks/frontier-keynote.html" className="sos-nav-btn" style={{ textDecoration: 'none' }}>
          Open 16-Slide Keynote ↗
        </a>
      </div>
      <div className="sos-grid-2" style={{ gap: '1rem' }}>
        <WallErrorSandbox />
        <SpikeProofSandbox />
      </div>
      <div style={{ marginTop: '1rem' }}>
        <SafetyBrakeSandbox />
      </div>
    </section>
  );
}
