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
    name: 'Energy & Cooling',
    leaders: 'Phaidra · Camus Energy',
    verifiedSignal: '<10s liquid-cooling reaction (CoreWeave & Applied Digital, Mar 2026); +10–15% server output; grid energy alliance w/ Google & NVIDIA (Dec 2026)',
    problem: 'Large AI server halls heat up faster than old chillers react while power grids take years to expand.',
    limit: 'Feedback & Delay (3.081 extra bulge on tipping systems)',
    whiteSpace: 'Hard safety brakes over learned cooling and grid agents so sudden power drops never trip heat or breaker walls.',
    ipId: 'safety-brakes',
  },
  {
    id: 'sensing',
    name: 'Sensing & Navigation',
    leaders: 'SandboxAQ · Q-CTRL · Gecko Robotics ($1.25B) · Augury',
    verifiedSignal: '1,500+ flights/day hit by GPS jamming; magnetic-map flight test on Northrop Grumman aircraft (Sep 2026); Gecko $354M raised & $100M+ plant deal',
    problem: 'Factory machines wear out silently between inspections and aircraft lose GPS in active jamming zones.',
    limit: 'Noisy & Blind Sensors (150× spike & 14× drift gaps)',
    whiteSpace: 'Self-checking trackers that spot drift live and stay immune to 10%+ broken sensor spikes.',
    ipId: 'self-checking-trackers',
  },
  {
    id: 'simulation',
    name: 'Fast Simulation',
    leaders: 'PhysicsX · Luminary Cloud · BeyondMath',
    verifiedSignal: '$803B–$828B top-5 AI build budget; PhysicsX 10K–1M× claims; Luminary Private Cloud (Feb 2026); BeyondMath 1,000×',
    problem: 'Old step-by-step fluid and heat grid runs take hours or days, slowing down hardware engineers.',
    limit: 'Wall Drift & Slow Grids (877× wall & 25× anchor gains)',
    whiteSpace: 'Hard-wall fast models checking only 8 smart anchor spots with a proven error bound on every answer.',
    ipId: 'hard-wall-models',
  },
  {
    id: 'robotics',
    name: 'Robotics & Motion',
    leaders: 'Skild AI ($14B+) · Physical Intelligence ($11.5B) · Figure · NVIDIA Cosmos',
    verifiedSignal: '17 billion-dollar robot-brain leaders worth $61B combined; Skild $1.4B raised (Jan 2026) & $100M+ yearly sales across 60+ buyers',
    problem: 'General robot brains trained on video struggle when box weights change, floors slip, or contact forces spike.',
    limit: 'Contact Forces & Hard Walls',
    whiteSpace: 'A fast safety-brake layer sitting between any robot brain and its motors with zero wall crossings.',
    ipId: 'safety-brakes',
  },
  {
    id: 'weather',
    name: 'Weather & Earth',
    leaders: 'Tomorrow.io · NVIDIA Earth-2 · WindBorne · Atmo · OroraTech',
    verifiedSignal: 'Tomorrow.io picked by NOAA for national forecast center (Sep 2026); NVIDIA Earth-2 open models (Jan 2026); OroraTech wildfire grid (Dec 2026)',
    problem: 'Extreme storms and wildfires move faster and in smaller local areas than old weather grids refresh.',
    limit: 'Rare Extreme Events & Sensor Placement',
    whiteSpace: 'Physics-checked extreme-storm forecasts paired with smart sensor steering for balloons and satellites.',
    ipId: 'hard-wall-models',
  },
  {
    id: 'materials',
    name: 'Materials & Molecules',
    leaders: 'CuspAI ($580M) · Lila Sciences · Periodic Labs · Orbital · SandboxAQ',
    verifiedSignal: 'CuspAI $3.0B–$5.6B est. value; Jul 2026 Materials Foundry w/ NVIDIA, Meta, Samsung, Hyundai, Henkel & Applied Materials',
    problem: 'Finding a new battery liquid, filter, or chip material takes 5–10 years of lab trial and error.',
    limit: 'Lab Validation Gap (3D Rotation Lock + Break Tests)',
    whiteSpace: 'Rotation-locked 3D predictors tied directly to real wet-lab break-tests to convert trials into repeat orders.',
    ipId: 'noise-proof-rules',
  },
];

interface IpDossier {
  id: string;
  shortLabel: string;
  title: string;
  cpc: string;
  density: string;
  priorArt: string;
  mechanism: string;
  proof: string;
}

const IP_DOSSIERS: Record<string, IpDossier> = {
  'hard-wall-models': {
    id: 'hard-wall-models',
    shortLabel: 'Hard-Wall Models',
    title: 'Hard-Wall Fast Physics Models with Live Error Bounds',
    cpc: 'G06F 30/27 + G06N 3/04',
    density: 'Unclaimed Area (Generic soft-penalty models are crowded; hard-wall + 8-anchor fast models are open)',
    priorArt: 'PatSnap Sep 2026 (81 records, +1,400% growth, 21% Top-5 share); Siemens WO2025023920A1 feeds walls as inputs instead of enforcing zero wall drift.',
    mechanism: 'Hard-wall structure + 8 smart anchor spots + live interior-vs.-wall error certificate.',
    proof: '877× lower wall error (58.18% → 0.0663%) + 25× less work at 0.63% error',
  },
  'safety-brakes': {
    id: 'safety-brakes',
    shortLabel: 'Safety Brakes',
    title: 'Live Hard Safety-Brake Wrappers Over Learned AI Controllers',
    cpc: 'G05B 13/02 + G05B 9/02 + G06N 3/092',
    density: 'Unclaimed Area (Unchecked learned controllers dominate; minimal-override safety wrappers are open)',
    priorArt: 'Learned cooling agents and robot brains rely on soft penalties or blunt full-plant shutdown trips.',
    mechanism: 'Fast brake layer that works with any controller separating natural drift from motor push to guarantee 0 wall crossings.',
    proof: '0 wall crossings across 400 steps + exact separation of natural drift vs. motor push',
  },
  'self-checking-trackers': {
    id: 'self-checking-trackers',
    shortLabel: 'Self-Checking Trackers',
    title: 'Self-Checking, Spike-Proof Sensor Blending for GPS-Free Nav & Plants',
    cpc: 'G01C 21/16 + G01S 19/49 + G05B 23/02',
    density: 'Unclaimed Area (Fixed-setting trackers are crowded; live self-checking + spike rejection are open)',
    priorArt: 'Old fixed-setting trackers (e.g. US5051751A) grow overconfident under unexpected wind or load and ignore fresh sensor fixes.',
    mechanism: 'Live self-check alarm that keeps the tracker listening to fresh fixes + plain-distance spike rejection.',
    proof: '14× tighter lock (4.39 → 0.314) + 150× lower spike error',
  },
  'noise-proof-rules': {
    id: 'noise-proof-rules',
    shortLabel: 'Noise-Proof Rules',
    title: 'Noise-Proof Live Rule Finding via Smooth Weighted Averages',
    cpc: 'G06F 17/18 + G05B 13/04 + G05B 23/02',
    density: 'Unclaimed Area (Clean-data offline fits exist; noisy live factory-floor rule finding is open)',
    priorArt: 'Subtracting noisy adjacent readings blows up 5% factory static into 1,000%+ rule errors.',
    mechanism: 'Shifts rate checks onto smooth bump averages in sliding windows to track live machine wear.',
    proof: '2,455× lower error (1,006.7% → 0.41% under 5% noise) + 13.7× sharper time-tone focus',
  },
};

export function StartupPatentExplorer({ onJumpToLab }: { onJumpToLab?: () => void }) {
  const [selectedVertical, setSelectedVertical] = useState<string>('all');
  const [selectedIp, setSelectedIp] = useState<string>('hard-wall-models');

  const visibleVerticals =
    selectedVertical === 'all' ? VERTICALS : VERTICALS.filter((v) => v.id === selectedVertical);
  const ip = IP_DOSSIERS[selectedIp];

  return (
    <section className="sos-card" style={{ marginTop: '1.25rem', display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div className="sos-row" style={{ justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.6rem' }}>
        <div>
          <div className="sos-kicker">STARTUP &amp; PATENT MAP</div>
          <h3 style={{ margin: '0.15rem 0 0' }}>Who Is Building What — and Where Patent Space Is Still Open</h3>
        </div>
        <div className="sos-row" style={{ gap: '0.45rem' }}>
          <a href="./decks/frontier-keynote.html" className="sos-nav-btn" style={{ textDecoration: 'none' }}>
            Open Industry Deck ↗
          </a>
          {onJumpToLab && (
            <button type="button" className="sos-nav-btn" onClick={onJumpToLab}>
              Try Live Demos →
            </button>
          )}
        </div>
      </div>

      <div className="sos-row" style={{ gap: '0.4rem', flexWrap: 'wrap' }}>
        <button
          type="button"
          className="sos-nav-btn"
          aria-current={selectedVertical === 'all' ? 'page' : undefined}
          onClick={() => setSelectedVertical('all')}
        >
          All Markets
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

      <div className="sos-grid-2" style={{ gap: '0.85rem' }}>
        {visibleVerticals.map((v) => (
          <div key={v.id} className="sos-card" style={{ background: '#f4ede1', borderColor: '#dccfba', borderRadius: 6, padding: '0.9rem 1rem', display: 'flex', flexDirection: 'column', gap: '0.45rem' }}>
            <div className="sos-row" style={{ justifyContent: 'space-between' }}>
              <strong style={{ fontSize: '0.95rem', color: '#211a16' }}>{v.name}</strong>
              <button
                type="button"
                className="sos-pill"
                style={{ border: '1px solid #211a16', borderRadius: 6, cursor: 'pointer', background: '#3a2e26', color: '#fbf8f2', fontWeight: 500 }}
                onClick={() => setSelectedIp(v.ipId)}
              >
                {IP_DOSSIERS[v.ipId]?.shortLabel}
              </button>
            </div>
            <div style={{ fontSize: '0.84rem', color: '#54493f' }}><strong style={{ color: '#211a16' }}>Active Companies:</strong> {v.leaders}</div>
            <div style={{ fontSize: '0.81rem', color: '#54493f' }}><strong style={{ color: '#211a16' }}>Recent Milestones:</strong> {v.verifiedSignal}</div>
            <div style={{ fontSize: '0.84rem', color: '#54493f' }}><strong style={{ color: '#211a16' }}>Where Tools Stall:</strong> {v.limit}</div>
            <div style={{ fontSize: '0.84rem', color: '#211a16', background: '#ece4d5', borderLeft: '3px solid #9b4019', padding: '0.5rem 0.65rem', borderRadius: 4 }}>
              <strong>Missing Piece:</strong> {v.whiteSpace}
            </div>
          </div>
        ))}
      </div>

      <div className="sos-card" style={{ background: '#f4ede1', borderColor: '#dccfba', borderRadius: 6, padding: '1rem' }}>
        <div className="sos-row" style={{ justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.75rem' }}>
          <div>
            <div className="sos-kicker">OPEN PATENT SPACE</div>
            <h4 style={{ margin: '0.15rem 0 0', color: '#211a16' }}>Four Wide-Open Patent Areas (Click to Inspect)</h4>
          </div>
          <div className="sos-row" style={{ gap: '0.4rem', flexWrap: 'wrap' }}>
            {Object.values(IP_DOSSIERS).map((item) => (
              <button
                key={item.id}
                type="button"
                className="sos-nav-btn"
                aria-current={selectedIp === item.id ? 'page' : undefined}
                onClick={() => setSelectedIp(item.id)}
              >
                {item.shortLabel}
              </button>
            ))}
          </div>
        </div>

        <div className="sos-card" style={{ background: '#fbf8f2', borderColor: '#dccfba', borderRadius: 6, padding: '0.95rem 1.05rem', display: 'flex', flexDirection: 'column', gap: '0.45rem' }}>
          <div className="sos-row" style={{ justifyContent: 'space-between', flexWrap: 'wrap' }}>
            <strong style={{ fontSize: '1rem', color: '#211a16' }}>{ip.title}</strong>
            <span className="sos-pill" style={{ background: '#ece4d5', color: '#54493f', border: '1px solid #dccfba', borderRadius: 4, fontWeight: 500 }}>{ip.cpc}</span>
          </div>
          <div style={{ fontSize: '0.86rem', color: '#54493f' }}><strong style={{ color: '#211a16' }}>Filing Density:</strong> {ip.density}</div>
          <div style={{ fontSize: '0.86rem', color: '#54493f' }}><strong style={{ color: '#211a16' }}>Existing Filings Reviewed:</strong> {ip.priorArt}</div>
          <div style={{ fontSize: '0.86rem', color: '#54493f' }}><strong style={{ color: '#211a16' }}>What Can Be Patented:</strong> {ip.mechanism}</div>
          <div style={{ fontSize: '0.86rem', color: '#9b4019', fontWeight: 500 }}>
            Measured Test Result: {ip.proof}
          </div>
        </div>
      </div>
    </section>
  );
}
