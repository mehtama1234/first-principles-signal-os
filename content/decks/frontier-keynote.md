# Physical-World AI: Hard Walls, Not Just Faster Guesses

> **Canonical Deck Source:** This Markdown file is the single source of truth for the 16-Slide Industry & Research Deck (`apps/web/public/decks/frontier-keynote.html`). Every headline, subheader, deep why-question, and presenter note is written in plain everyday words with zero clichés, zero analogies, and zero unanchored jargon (all formal engineering terms are isolated to Slide 16).

---

## Slide 01
- **Kicker:** PHYSICAL-WORLD AI · DECEMBER 2026
- **Title:** Physical-World AI Needs *Hard Walls*, Not Just Faster Guesses
- **Subhead:** Why does a 1% mistake in text cost nothing, while a 1% mistake in a server hall, aircraft, or factory breaks real hardware?
- **Visual:** `cover`
- **Notes:** Open by framing the shift from word-predicting AI to machine-controlling AI. Every number on this deck is pinned to a verified December 2026 source or a live reproducible test.

Plain everyday words anyone can follow. No advanced math assumed. Every market figure, startup milestone, patent trend, and lab test is tied to a verified source.

- **KPI:** `$803B–$828B` | 2026 Top-5 AI Build Budget
- **KPI:** `17 Leaders` | $61B Robot-Brain Value
- **KPI:** `+1,400%` | Physics-AI Patent Surge
- **KPI:** `58% → 0.07%` | Error Drop When Walls Lock

---

## Slide 02
- **Kicker:** THE PROBLEM
- **Title:** Word Software Can Retry for Free — *Physical Machines Cannot*
- **Subhead:** Why do old simulators arrive too late while unchecked AI drifts past heat, weight, and power limits?
- **Visual:** `text_vs_physical`
- **Callout:** **The Market Wall:** Old step-by-step physics simulators take hours per run, while pure pattern-matching AI breaks the moment real heat, wind, or weight shifts outside past recordings.
- **Notes:** Focus on failure cost. Buyers ship a 99%-accurate word tool immediately, but a 99%-accurate cooling or flight controller still breaks expensive hardware.

---

## Slide 03
- **Kicker:** RESEARCH ARC · 2018 TO 2028
- **Title:** Ten Years of Physics AI Led to One Gap: *Speed With Guaranteed Walls*
- **Subhead:** Why did 1,000× to 1,000,000× faster learned maps still fail to replace slow grid tools in safety-critical plants?
- **Visual:** `sota_trajectory`
- **Notes:** Walk left to right: Full Grid Math was accurate but slow; Pure Pattern AI was fast but broke physical laws; Soft-Penalty AI hid 58% wall errors; Shape Maps gave 1,000x speed; Hard-Wall Models build safety inside.

- **Card:** **The Soft-Penalty Trap:** Training charts look clean while large errors hide along physical walls.
- **Card:** **The Speed Leap:** Shape-to-shape learned maps run 1,000× to 1,000,000× faster than full grids.
- **DarkCard:** **What Wins Production:** Hard physical walls + live drift alarms built directly into the solver and controller.

---

## Slide 04
- **Kicker:** SIX FAILURE MODES
- **Title:** Six Physical and Data Laws *Break Unchecked AI* in Real Plants
- **Subhead:** Why do noise, weak walls, broken spikes, shaking tradeoffs, slow grids, and blind trackers each fail in a measured way?
- **Visual:** `six_limits`
- **Notes:** Each card pairs a simple visual of the failure with the exact error measured in our reproducible tests.

- **LimitCard:** `noise` | NOISY SENSORS | Noisy Readings Explode | Subtracting noisy neighbors blows up rule error to **1,006.7%**. Smooth averages cut it 2,455×.
- **LimitCardFocus:** `wall` | SOFT WALLS | Walls Hide Real Drift | A tiny inside score (0.00059) still hides a **58.18%** real heat error when walls are weak.
- **LimitCard:** `spike` | BROKEN SPIKES | Bad Readings Pull Fits | Just 10% broken readings pull squared-error lines off by **75.02%** vs. 0.50% for plain distance.
- **LimitCard:** `waterbed` | CONTROL TRADEOFF | Quieting One Speed Bulges Another | Quieting slow shake on a tipping machine forces a hard **3.081** extra bulge elsewhere.
- **LimitCard:** `anchors` | SLOW GRIDS | Full Grids Stall Live Decisions | Checking every spot slows flow 25×; checking 8 smart anchor spots keeps error at **0.63%**.
- **LimitCard:** `tracker` | BLIND CONFIDENCE | Overconfident Trackers Ignore Fresh Data | Trusting math 100% makes trackers ignore fresh GPS, drifting **4.39** vs. **0.314** when self-checked.

---

## Slide 05
- **Kicker:** MARKET POSITION
- **Title:** Buyers Pay for Fast Decisions That *Cannot Silently Cross a Limit*
- **Subhead:** Why do old tools stay trapped in the safe-but-slow corner while most new AI sits in the fast-but-unproven corner?
- **Visual:** `quadrant`
- **CalloutDark:** **The Buyer Truth:** Energy, aerospace, defense, and factory buyers will not pay for speed alone — they pay for *fast decisions that cannot silently cross physical limits*.
- **Notes:** Old vendors sit top-left (safe, slow). Most new AI startups sit bottom-right or middle-right (fast, uncertified). Top-right is the wide-open commercial target.

---

## Slide 06
- **Kicker:** STARTUP LANDSCAPE
- **Title:** Six Physical Industries Are Racing to Replace *Slow Guesswork*
- **Subhead:** Why do cooling, GPS-free flight, part design, robotics, storm alerts, and new materials all hit the same math wall?
- **Visual:** `six_markets`
- **Notes:** Give a crisp 30-second overview of all six markets before walking through each pair with verified data charts.

- **VertCard:** `energy` | Energy & Cooling Control | Phaidra, Camus Energy | Server-hall liquid cooling & flexible grid power.
- **VertCard:** `sensing` | Sensing & GPS-Free Nav | SandboxAQ, Q-CTRL, Gecko, Augury | Magnetic-map navigation & climbing inspection robots.
- **VertCard:** `sim` | Fast Engineering Simulation | PhysicsX, Luminary Cloud, BeyondMath | Instant airflow, heat, and part strength checks.
- **VertCard:** `robot` | Robotics & Safe Motion | Skild AI, Physical Intelligence, Figure | General robot brains for factories & warehouses.
- **VertCard:** `weather` | Weather & Earth Systems | Tomorrow.io, WindBorne, OroraTech | Satellite + AI extreme storm & wildfire alerts.
- **VertCard:** `materials` | Materials & Molecules | CuspAI, Lila Sciences, Periodic, Orbital | Computer-designed battery liquids, chips & filters.

---

## Slide 07
- **Kicker:** ENERGY & SENSING
- **Title:** Cooling Lag Costs Server Output, While GPS Jamming Hits *1,500+ Flights Daily*
- **Subhead:** Why does early-power cooling react in under 10 seconds, and how do magnetic maps keep aircraft flying without satellites?
- **Visual:** `pair_energy_sensing`
- **Notes:** Point to the two verified bar charts: Phaidra cut liquid-cooling delay from minutes to under 10 seconds, while GPS jamming hit 1,500+ flights every day.

---

## Slide 08
- **Kicker:** SIMULATION & ROBOTICS
- **Title:** Fast Design Models and $61B Robot Brains Still Lack *Hard Safety Brakes*
- **Subhead:** Why is speed alone not enough when a weak wall hides 58% heat error or a new box weight triggers a collision?
- **Visual:** `pair_sim_robotics`
- **Notes:** Highlight both the speed and the missing safety layer: fast simulators still need hard wall checks, and $61B of robot-brain startups still need hard contact brakes.

---

## Slide 09
- **Kicker:** WEATHER & MATERIALS
- **Title:** Software Predictions Only Matter When Tied to *Real Satellites and Wet Labs*
- **Subhead:** Why do weather leaders steer their own sensors while materials leaders build foundries to test ideas in real labs?
- **Visual:** `pair_weather_materials`
- **Notes:** Software predictions alone are never enough: winners pair fast physics models with real satellites, weather balloons, and automated wet labs.

---

## Slide 10
- **Kicker:** PATENT TRENDS
- **Title:** Physics-AI Patents Grew *+1,400% Since 2021*, Yet Two-Thirds Sit With Small Filers
- **Subhead:** Why does no single company own this field yet, and why are Western industrial leaders only starting to file?
- **Visual:** `patent_charts`
- **CalloutDark:** **What This Means:** Two-thirds of all filings sit across small one- or two-patent entrants. Western industrial software giants (such as Siemens, `WO2025023920A1`, Jan 2025) are only beginning to file.
- **Notes:** Walk through all three verified PatSnap charts (Sep 2026): 1 to 15 to 36 filings, top-5 hold only 21%, and 59 of 81 are routed through China — leaving US/EU space wide open.

---

## Slide 11
- **Kicker:** OPEN PATENT SPACE
- **Title:** Offline Training Is Crowded — *Hard Walls and Live Self-Checks* Are Wide Open
- **Subhead:** Why do four unclaimed patent areas sit exactly where live speed meets guaranteed physical limits?
- **Visual:** `patent_heatmap`
- **CalloutDark:** **Four Wide-Open Patent Areas:** Hard-wall fast physics models · Live safety-brake wrappers for AI controllers · Self-checking drift & spike-proof trackers · Noise-proof live rule finding.
- **Notes:** Skip generic offline soft-penalty models (dashed boxes). File in the dark espresso boxes: hard safety walls, live self-audits, and noise-proof edge rule finding.

---

## Slide 12
- **Kicker:** MEASURED BREAK TESTS
- **Title:** Fixing the Root Physical Limit Beats *Brute-Force Tuning* Every Time
- **Subhead:** Why does removing the exact cause of noise, drift, or wall error outperform throwing more data at the problem?
- **Visual:** `verified_proofs`
- **CalloutDark:** **Why This Holds Up Under Scrutiny:** Every claim is backed by an open break-test that shows the naive method failing and proves the exact fix.
- **Notes:** Every bar comes from a fixed-seed test anyone can re-run in two seconds with no special hardware.

---

## Slide 13
- **Kicker:** HOW IT FITS TOGETHER
- **Title:** Hard Walls at the Bottom, Self-Checking Sensors in the Middle, *Human Sign-Off on Top*
- **Subhead:** Why does combining all three layers prevent silent failures without slowing down live decisions?
- **Visual:** `architecture_stack`
- **Notes:** Old vendors sell slow safety; new startups sell fast uncertified guesses. Combining all three layers stops silent failure without slowing down decisions.

- **Card:** **Why It Works:** Directly solves the exact six hard walls where unchecked AI fails in real plants.
- **Card:** **Gets Safer Over Time:** Every caught near-miss and break-test makes the next deployment safer.
- **DarkCard:** **Clear Written Records:** Plain-word logs and exact source records for safety teams and regulators.

---

## Slide 14
- **Kicker:** COMMERCIAL ROLLOUT
- **Title:** Land in 30 Days as a *Safety Layer* — Never Ask a Plant to Rip Out Working Gear
- **Subhead:** Why do plants adopt a protective wrapper in 30 days instead of ripping out working cooling, robot, or design tools?
- **Visual:** `gtm_roadmap`
- **CalloutDark:** **Why Plants Adopt This Fast:** Adding a safety layer needs no new hardware, stops outages right away, and collects the field data needed to expand.
- **Notes:** Never ask a plant leader to rip out working gear on day one. Land fast as a protective wrapper, then expand.

---

## Slide 15
- **Kicker:** WHO NEEDS THIS TODAY
- **Title:** Four Buyer Groups Have *Urgent Daily Losses* We Can Measure Today
- **Subhead:** Why do server halls, aerospace teams, aviation operators, and factory lines each map directly to a tested fix?
- **Visual:** `buyer_table`
- **Notes:** Tie each buyer's budget directly to an urgent operational pain and a measured benchmark.

---

## Slide 16
- **Kicker:** GLOSSARY & SOURCES
- **Title:** Plain Words Matched to *Formal Engineering Names* and December 2026 Sources
- **Subhead:** Where does every technical term and December 2026 public figure in this deck come from?
- **Visual:** `glossary_sources`
- **Notes:** All formal engineering terms and patent codes live here so non-technical listeners and specialists both get complete precision.
