# Why Learned System Tuners Need Fixed Classical Guards Around Them

> **Core Limit:** Missing or Mixed Information · **Course:** `ai-for-systems-unified-concepts-research` · **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

## Why does an automated system tuner break hidden delay limits during sudden traffic bursts?

Live computer systems obey dozens of hard safety rules that nobody wrote down in public code or textbooks. Chips quietly slow down at undocumented heat points. Server queues hit sudden cliffs when too many tasks wait on one shared lock. Data centers enforce strict response-time ceilings on the slowest 1% of user requests.

An all-in-one AI tuner trained only on public data and calm traffic logs does not know where those hidden cliffs sit. During calm hours it trims spare capacity to push work per second higher, then drives straight over the cliff when a burst arrives. Keeping live systems fast and safe requires pairing AI proposals with fixed classical guards that cap unsafe moves before they run.

## Why Unchecked AI Tuners Drive Over Hidden Cliffs

Queueing math explains why trimming spare capacity looks safe right up until it fails. As incoming request rates climb closer to a server's maximum handling rate, waiting times do not rise gently—they shoot upward steeply as spare capacity shrinks toward zero.

Under calm traffic, an unchecked AI tuner raises batch sizes or cuts safety buffers to squeeze out extra completed requests per second. On quiet days, every metric looks great.

Then a sudden traffic burst arrives. Because the tuner never saw the site's unwritten spare-capacity rule in its training data, it keeps running tight settings. Waiting lines explode past the promised response-time limit all at once. Across software scheduling, code compilers, and chip design, a cross-stack survey found this same obstacle everywhere: critical operating limits live in unwritten site habits and hardware quirks missing from training data.

## Why Wrapping AI Proposals in Classical Guards Fixes the Root Limit

The root limit here is **Missing or Mixed Information** (`information`): a model cannot obey physical or operational boundaries absent from its training data and live inputs.

Splitting control into two layers supplies that missing information right before any action runs:

1. **AI proposal layer:** The learned tuner inspects live measurements and proposes aggressive settings, schedules, or code rewrites across many knobs at once, finding gains that cautious fixed rules leave behind.
2. **Classical guard layer:** A fixed rule-based checker tests every proposal against explicit hard bounds. If the proposal sits inside the safe region, it runs unchanged. If it crosses a limit, the guard pulls it back to the closest safe setting and logs the cap.

This hybrid pattern works across every layer of computing:

- **Live servers:** AI proposes request placement or batch sizes while fixed rate limiters, circuit breakers, and admission guards enforce queue depth and response-time ceilings.
- **Compilers:** AI proposes code rewrites while fixed checks verify the rewritten program still computes identical answers.
- **Chip blueprints:** AI proposes layouts while classical design-rule checks, signal-timing checks, and formal checkers enforce manufacturing and clock-speed rules.

Unlike a cautious fixed rule that wastes calm-day speed, or an unchecked AI that breaks during bursts, the hybrid keeps calm-day gains while holding safety breaks to zero for every guarded rule.

## Where This Stops Working — and How to Disprove It

**Answer-changing condition:** A classical guard can only protect limits that engineers actually wrote into it. Any unwritten failure mode—such as an unmodeled power cap or a hidden interaction between two locks—remains completely unprotected until someone encodes that rule in the guard.

**How to disprove this explanation:** Train a pure all-in-one AI tuner with no explicit safety guards and run it alongside a guarded hybrid tuner across both calm traffic and unseen adversarial traffic bursts. If the unguarded AI tuner causes zero response-time or capacity violations across every burst while matching the hybrid's completed work per second, then classical guards are unnecessary in that setting.

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning |
| --- | --- |
| Tacit Knowledge Problem | Unwritten site-specific operating rules, hardware errata, and failure cliffs missing from public training data (`arXiv:2602.15241`) |
| Hybrid AI + Classical Tools | Pairing an AI proposer with fixed deterministic checkers (rate limiters, static analyzers, EDA sign-off tools) |
| Safe-Set Projection | Moving an out-of-bounds AI proposal to the nearest verified safe setting before execution |
| Tail-Latency SLO Bound | A hard upper limit on the slowest responses (such as p99 latency) promised under a service-level objective |
| EDA Checks (DRC, STA, Formal Equivalence) | Classical chip-design checks verifying manufacturability, signal timing, and functional sameness |

- **Primary Source:** `research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md`
- **Source SHA-256:** `670a5245d8abc931d5f79713a4ab591b1cff45507a67409cb33d99caea2b5a1e`
- **Citations:** `arXiv:2602.15241` (Harvard, Feb 2026), Partha Ranganathan `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`), `arXiv:2512.14806` (UC Berkeley, Dec 2025).
