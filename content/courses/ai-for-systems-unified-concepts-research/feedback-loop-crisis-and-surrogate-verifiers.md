# The Feedback Loop Crisis and Two-Stage fast stand-in models Verifiers

> **Core Limit:** Feedback and Delay  
> **Course:** `ai-for-systems-unified-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does speeding up an AI design writer barely help when each hardware test takes an hour? How does a two-step filter cut the wait?

A computer program can write a design in seconds. The full check can take an hour. So the wait for the check sets the pace. A fast first screen drops weak ideas in seconds. Only designs that pass it reach the slow check. Keeping the final check required stops any screen mistake from shipping. If the fast screen guesses poorly, good ideas fail to pass early.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Teams added a fast first step before the slow exact check. Before, every generated candidate went through the full check. Step one is a quick, approximate pre-screen. Step two is the slow exact hardware simulator or the sign-off toolchain. Sign-off is the final set of checks a chip design must pass before it is built.

**Why that mechanism works:** The pre-screen rejects the bottom 90 to 95 percent (Assumed) of candidates in seconds. So far fewer ideas use up hour-long exact runs. Many more candidates get evaluated per hour of real time. The exact final sign-off still runs on every design that moves forward.

**Why this hits a hard limit (Feedback and Delay):** Physical simulation and chip timing sign-off take a fixed minimum time. That wait stalls any search that repeats many rounds. Cheap early filtering removes obvious losers before they join the slow line.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Replace the trained pre-screen with a random filter. The random filter's ranking has no link to the exact simulator's ranking. Count true passing designs found per hour by each setup. If the random filter finds as many as the trained two-step setup, then the pre-screen's accuracy does not cause the speedup.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Feedback Loop Crisis** | the gap where fast AI idea writing stalls behind slow simulators, compilers, and chip sign-off |
| **Surrogate Model** | a fast approximate screen trained to predict the slow exact check's result in seconds |
| **Multi-Fidelity Verification** | a two-step process that combines a cheap early screen with a required slow exact check |
| **False-Accept Escape** | a broken design that reaches real use because the exact check was skipped |

- **Original Course Title:** The Feedback Loop Crisis and Two-Stage Surrogate Verifiers
- **Pinned Primary Source:** `research/deep-surveys/feedback-loop-crisis-and-surrogate-verifiers.md` (`sha256: pinned-in-course...`)
