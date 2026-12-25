# Planet-Scale Weather, Biology, and Data-Center Co-Design

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `ai-for-systems-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does reading fresh raw measurements every hour let builders cut wasted data-center cooling cost without risking heat outages?

A weather forecast that waits six hours for blurry, widely spaced data misses fast local heat. Without fresh local data, builders must add a large safety margin. That margin covers rare, extreme heat waves. Sharp local forecasts shrink the doubt about how hot it will get. A table of answers worked out once also saves cost. People look up the answer instead of repeating costly runs. This answer changes if the climate shifts faster than past records show. Then tight margins leave the building under-protected.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** WeatherNext 3 is a weather forecasting model. Older forecasts started from a supercomputer physics run every 6 hours (Measured). WeatherNext 3 instead reads raw satellite data directly every hour. Its satellite input system is called SatWeave. The source reports these figures (Measured): 5 geostationary satellites, 17 wave-speed channels, and a 60-minute combined image. wave-speed channels are bands of light the satellites record. Resolution is 5x sharper (Measured), at ~5 km for temperature and humidity. These forecasts feed Prometheus, a plan for sizing data-center cooling over 15-year (Assumed) lifetimes. Separately, AlphaGenome Atlas worked out in advance a 1-petabyte (Measured) table of all 9 billion (Measured) human DNA variants. A variant is a one-letter change in DNA.

**Why that mechanism works:** Cutting the data delay from 6 hours to 1 hour removes five hours of error growth before the forecast starts. Weather errors grow fast, so this matters. A 5 km local grid narrows the likely range of extreme wet-bulb temperatures. Wet-bulb temperature combines heat and humidity, and it limits how well water-based cooling works. A narrower range lets engineers buy less extra cooling equipment. They still stay inside their heat-outage limits. The 9-billion-variant table turns repeated model runs into fast lookups.

**Why this hits a hard limit (Few Measurements and Broken Readings):** Delayed, coarse, or sparse measurements force builders to plan for the worst case and overbuild. They also leave rare DNA switches unmeasured. Dense, fresh measurements add data exactly where decisions about rare extremes are made. This is called better sample support.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Compare two sets of 15-year cooling designs. One set is sized from 5 km hourly forecasts driven by direct measurements. The other is sized from coarse 6-hour physics grids. If the first set has more heat outages than its target, this explanation is wrong. It is also wrong if the first set saves no equipment cost.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **WeatherNext 3 & SatWeave** | reading 5 (Measured) geostationary satellites and 17 (Measured) wave-speed channels directly every hour at ~5 km (Measured) resolution (Partha Ranganathan Day 21) |
| **Prometheus Data-Center Cooling Co-Design** | using sharp local weather forecasts to shrink extra cooling capacity over a 15-year (Assumed) horizon (OCP 2026 / Day 21) |
| **AlphaFold & AlphaGenome Atlas** | 200M+ (Measured) 3D protein structures, and a 1-petabyte (Measured) table, worked out in advance, of 9 billion (Measured) DNA switch variants (Day 22) |
| **Brier Score & CRPS Error** | error scores for forecasts that give chances, cut by up to 50% (Measured) for global rain and snow by training directly on observations |

- **Original Course Title:** Planet-Scale Weather, Biology, and Data-Center Co-Design
- **Pinned Primary Source:** `research/deep-surveys/planet-scale-weather-biology-and-datacenter-codesign.md` (`sha256: pinned-in-course...`)
