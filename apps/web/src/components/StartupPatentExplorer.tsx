import React, { useState } from 'react';

interface StartupVertical {
  id: string;
  name: string;
  leaders: string;
  verifiedSignal: string;
  problem: string;
  limit: string;
  whiteSpace: string;
  ipId: string;
}

const VERTICALS: StartupVertical[] = [
  {
    id: 'energy',
    name: '1. Energy & AI Factory Cooling',
    leaders: 'Phaidra · Camus Energy',
    verifiedSignal: '<10s liquid-cooling response (CoreWeave/Applied Digital, Mar 2026); +10–15% token output; AEMA w/ Google & NVIDIA (Dec 2026)',
    problem: 'Gigawatt AI server racks heat up faster than old chillers react while grids take years to expand.',
    limit: 'Feedback & Delay (Lab 07: 3.081 waterbed bulge)',
    whiteSpace: 'Hardware-enforced safety brakes over learned cooling/grid agents so load drops never trip thermal or breaker walls.',
    ipId: 'IP-02',
  },
  {
    id: 'sensing',
    name: '2. Industrial Sensing & GPS-Denied Nav',
    leaders: 'SandboxAQ (AQNav) · Q-CTRL · Gecko Robotics ($1.25B) · Augury',
    verifiedSignal: '1,500+ flights/day hit by GPS jamming; AQNav UAS test (Sep 2026); Gecko $354M raised & $100M+ NAES deal',
    problem: 'Machinery fails silently between inspections and aircraft/drones lose GPS in active jamming zones.',
    limit: 'Information & Proxy Gap (Labs 03 & 08: 150× spike & 14× drift gaps)',
    whiteSpace: 'Self-auditing sensor-fusion trackers that detect drift in real time and stay immune to 10%+ broken sensor spikes.',
    ipId: 'IP-03',
  },
  {
    id: 'simulation',
    name: '3. Fast Physics Simulation (CAE)',
    leaders: 'PhysicsX · Luminary Cloud · BeyondMath',
    verifiedSignal: '$803B–$828B AI infra CapEx; PhysicsX 10K–1M× claims; Luminary Private Cloud (Feb 2026); BeyondMath 1,000×',
    problem: 'Classical fluid and heat grid solvers take hours or days per run, bottlenecking hardware design.',
    limit: 'Boundary Constraint & Waiting (Labs 06 & 09: 877× wall & 25× anchor gains)',
    whiteSpace: 'Hard boundary-enforcing surrogates using 8 smart anchor spots with a certified error bound on every run.',
    ipId: 'IP-01',
  },
  {
    id: 'robotics',
    name: '4. Robotics & Safe Autonomy',
    leaders: 'Skild AI ($14B+) · Physical Intelligence ($11.5B) · Figure · NVIDIA Cosmos',
    verifiedSignal: '17 Physical-AI unicorns worth $61B combined; Skild $1.4B raised (Jan 2026) & $100M+ ARR across 60+ customers',
    problem: 'General robot brains trained on video struggle when payload weights shift, floors slip, or contact forces spike.',
    limit: 'Feedback & Boundary Constraint (Labs 05 & 07)',
    whiteSpace: 'Real-time minimal-override safety-filter wrappers between any robot foundation brain and its motors.',
    ipId: 'IP-02',
  },
  {
    id: 'weather',
    name: '5. Weather & Earth Systems',
    leaders: 'Tomorrow.io · NVIDIA Earth-2 · WindBorne · Atmo · OroraTech',
    verifiedSignal: 'Tomorrow.io selected by NOAA EPIC (Sep 2026); NVIDIA Earth-2 open models (Jan 2026); OroraTech wildfire grid (Dec 2026)',
    problem: 'Extreme storms and wildfires evolve faster and at finer local scales than supercomputer weather grids refresh.',
    limit: 'Sample Support & Information (Lab 02 & Lab 06)',
    whiteSpace: 'Physics-constrained extreme-tail ensembles paired with active sensor placement for balloons and satellites.',
    ipId: 'IP-01',
  },
  {
    id: 'materials',
    name: '6. Materials & Molecular Discovery',
    leaders: 'CuspAI ($580M) · Lila Sciences · Periodic Labs · Orbital · SandboxAQ',
    verifiedSignal: 'CuspAI $3.0B–$5.6B est. valuation; Jul 2026 AI Materials Foundry w/ NVIDIA, Meta, Samsung, Hyundai, Henkel, Applied Materials',
    problem: 'Discovering new battery electrolytes, sorbents, or chip materials takes 5–10 years of lab trial and error.',
    limit: 'Sample Support & Proxy Gap (Equivariance + Closed-Loop Disproof)',
    whiteSpace: 'Symmetry-locked predictors (exact 3D rotation invariance) coupled directly to closed-loop lab falsification scores.',
    ipId: 'IP-04',
  },
];

interface IpDossier {
  id: string;
  title: string;
  cpc: string;
  density: string;
  priorArt: string;
  wedge: string;
  proof: string;
}

const IP_DOSSIERS: Record<string, IpDossier> = {
  'IP-01': {
    id: 'IP-01',
    title: 'Hard-Boundary Enforcing Fast Physics Operators',
    cpc: 'G06F 30/27 + G06N 3/04',
    density: 'Wide-Open White Space (Generic soft-penalty PINNs are crowded; structural boundary + anchor-spot operators are open)',
    priorArt: 'PatSnap Sep 2026 (81 records, +1,400% growth, 21% Top-5 share); Siemens WO2025023920A1 takes boundary values as inputs without structural zero-drift enforcement.',
    wedge: 'Hard-boundary lift layer + greedy 8-spot nonlinear evaluation + dual interior/wall runtime error certificate.',
    proof: 'Lab 09 (877× lower wall error: 58.18% → 0.0663%) + Lab 06 (25× fewer spatial evaluations at 0.63% error)',
  },
  'IP-02': {
    id: 'IP-02',
    title: 'Real-Time Hard Safety-Filter Wrappers Over Learned AI Controllers',
    cpc: 'G05B 13/02 + G05B 9/02 + G06N 3/092',
    density: 'Wide-Open White Space (Unconstrained RL/foundation policies dominate; minimal-override safety wrappers are open)',
    priorArt: 'Feed-forward RL cooling agents and robot foundation brains rely on soft reward penalties or blunt emergency shutdown trips.',
    wedge: 'Model-agnostic sub-millisecond brake filter separating natural drift from control push to guarantee 0 wall breaches.',
    proof: 'Lab 07 (0 boundary breaches across 400 steps, margin +5.11e-06) + Lab 05 (exact drift/push separation)',
  },
  'IP-03': {
    id: 'IP-03',
    title: 'Self-Auditing, Spike-Immune Sensor Fusion for GPS-Denied Nav & Diagnostics',
    cpc: 'G01C 21/16 + G01S 19/49 + G05B 23/02',
    density: 'Wide-Open White Space (Fixed-covariance filters are crowded; live self-auditing + L1 spike gates are open)',
    priorArt: 'Classical fixed-Q Kalman filters (e.g., US5051751A) collapse uncertainty under unmodeled disturbances and go blind to fresh sensor fixes.',
    wedge: 'Live consistency governor auto-adapting process noise floor + linear absolute-distance spike rejection.',
    proof: 'Lab 08 (14× tighter tracking: 4.39 → 0.314; NEES 409,373 → 1.78) + Lab 03 (150× lower spike error)',
  },
  'IP-04': {
    id: 'IP-04',
    title: 'Noise-Immune Online Rule Discovery via Smooth Weighted-Average Integration',
    cpc: 'G06F 17/18 + G05B 13/04 + G05B 23/02',
    density: 'Wide-Open White Space (Offline clean-data fits exist; edge sliding-window weak-form discovery is open)',
    priorArt: 'Pointwise finite differences amplify 5% factory sensor noise into 1,000%+ coefficient errors; heavy low-pass filters add phase lag.',
    wedge: 'Shifts derivatives onto smooth bump test curves in sliding edge windows to track live physical wear coefficients.',
    proof: 'Lab 04 (2,455× lower error: 1,006.7% → 0.41% under 5% noise) + Lab 02 (13.7× sharper time-tone floor)',
  },
};

export function StartupPatentExplorer({ onJumpToLab }: { onJumpToLab?: () => void }) {
  const [selectedVertical, setSelectedVertical] = useState<string>('all');
  const [selectedIp, setSelectedIp] = useState<string>('IP-01');

  const visibleVerticals =
    selectedVertical === 'all' ? VERTICALS : VERTICALS.filter((v) => v.id === selectedVertical);
  const ip = IP_DOSSIERS[selectedIp];

  return (
    <section className="sos-card" style={{ marginTop: '1.25rem', display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div className="sos-row" style={{ justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.6rem' }}>
        <div>
          <div className="sos-kicker">VERIFIED DECEMBER 2026 MARKET &amp; IP INTELLIGENCE</div>
          <h3 style={{ margin: '0.15rem 0 0' }}>6-Vertical Startup Landscape &amp; Patent White-Space Explorer</h3>
        </div>
        <div className="sos-row" style={{ gap: '0.45rem' }}>
          <a href="./decks/frontier-keynote.html" className="sos-nav-btn" style={{ textDecoration: 'none' }}>
            16-Slide Investor Keynote ↗
          </a>
          {onJumpToLab && (
            <button type="button" className="sos-nav-btn" onClick={onJumpToLab}>
              Try Live Browser Demos →
            </button>
          )}
        </div>
      </div>

      {/* Vertical Filter Pills */}
      <div className="sos-row" style={{ gap: '0.4rem', flexWrap: 'wrap' }}>
        <button
          type="button"
          className="sos-nav-btn"
          aria-current={selectedVertical === 'all' ? 'page' : undefined}
          onClick={() => setSelectedVertical('all')}
        >
          All 6 Verticals
        </button>
        {VERTICALS.map((v) => (
          <button
            key={v.id}
            type="button"
            className="sos-nav-btn"
            aria-current={selectedVertical === v.id ? 'page' : undefined}
            onClick={() => {
              setSelectedVertical(v.id);
              setSelectedIp(v.ipId);
            }}
          >
            {v.name}
          </button>
        ))}
      </div>

      {/* Startup Vertical Cards */}
      <div className="sos-grid-2" style={{ gap: '0.85rem' }}>
        {visibleVerticals.map((v) => (
          <div key={v.id} className="sos-card" style={{ background: 'var(--sos-subtle)', padding: '0.9rem 1rem', display: 'flex', flexDirection: 'column', gap: '0.45rem' }}>
            <div className="sos-row" style={{ justifyContent: 'space-between' }}>
              <strong style={{ fontSize: '0.95rem' }}>{v.name}</strong>
              <button
                type="button"
                className="sos-pill ok"
                style={{ border: 'none', cursor: 'pointer' }}
                onClick={() => setSelectedIp(v.ipId)}
              >
                Inspect {v.ipId}
              </button>
            </div>
            <div style={{ fontSize: '0.84rem' }}><strong>Active Companies:</strong> {v.leaders}</div>
            <div className="sos-muted" style={{ fontSize: '0.81rem' }}><strong>Verified 2026 Signal:</strong> {v.verifiedSignal}</div>
            <div style={{ fontSize: '0.84rem' }}><strong>Hard Limit Hit:</strong> {v.limit}</div>
            <div style={{ fontSize: '0.84rem', color: '#14532d', background: '#eaf6f0', padding: '0.5rem 0.65rem', borderRadius: 7 }}>
              <strong>White-Space Wedge:</strong> {v.whiteSpace}
            </div>
          </div>
        ))}
      </div>

      {/* Interactive Patent White-Space Selector + Dossier Reader */}
      <div className="sos-card" style={{ background: 'var(--sos-subtle)', padding: '1rem' }}>
        <div className="sos-row" style={{ justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.75rem' }}>
          <div>
            <div className="sos-kicker">PATSNAP SEP 2026 (+1,400% GROWTH · 21% TOP-5 SHARE · 59/81 CN)</div>
            <h4 style={{ margin: '0.15rem 0 0' }}>4 Priority Patent White-Space Families (Click to Inspect Disclosure)</h4>
          </div>
          <div className="sos-row" style={{ gap: '0.4rem', flexWrap: 'wrap' }}>
            {Object.keys(IP_DOSSIERS).map((k) => (
              <button
                key={k}
                type="button"
                className="sos-nav-btn"
                aria-current={selectedIp === k ? 'page' : undefined}
                onClick={() => setSelectedIp(k)}
              >
                {k}
              </button>
            ))}
          </div>
        </div>

        <div className="sos-card" style={{ background: 'var(--sos-surface)', padding: '0.95rem 1.05rem', display: 'flex', flexDirection: 'column', gap: '0.45rem' }}>
          <div className="sos-row" style={{ justifyContent: 'space-between', flexWrap: 'wrap' }}>
            <strong style={{ fontSize: '1rem' }}>{ip.id}: {ip.title}</strong>
            <span className="sos-pill accent">{ip.cpc}</span>
          </div>
          <div style={{ fontSize: '0.86rem' }}><strong>Claim Landscape:</strong> {ip.density}</div>
          <div style={{ fontSize: '0.86rem' }}><strong>Prior-Art Separation:</strong> {ip.priorArt}</div>
          <div style={{ fontSize: '0.86rem' }}><strong>Claimable Technical Mechanism:</strong> {ip.wedge}</div>
          <div style={{ fontSize: '0.86rem', color: '#1b7a58', fontWeight: 600 }}>
            Verified Working Embodiment: {ip.proof}
          </div>
        </div>
      </div>
    </section>
  );
}
