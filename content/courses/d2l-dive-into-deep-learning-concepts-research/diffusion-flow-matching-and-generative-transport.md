# Score-Based Diffusion, Flow Matching & Few-Step Generative Sampling

> **Core Limit:** Few Measurements and Broken Readings  
> **Course:** `d2l-dive-into-deep-learning-concepts-research` · **Review Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)

---

## Why does turning random static into a picture along a straight guided path beat trying to guess clean pictures directly in empty space?

Real pictures occupy a tiny island inside a vast empty ocean, so a model dropped in empty space has no clue which way to move. Adding static builds a smooth bridge from anywhere in the ocean back to the island. Taking a straight path instead of a sharp curve lets the generator cross that bridge in far fewer steps, unless you distill the whole trip into one jump.

---

## Why Does the Usual Shortcut Fail — and What Actually Changes?

**What changes:** Diffusion and Flow Matching replace brittle GAN min-max games with supervised denoising/velocity fields over Gaussian noise paths, and straight-line Flow Matching + distillation replace curved trajectories.

**Why that mechanism works:** Perturbing data with graded Gaussian noise populates zero-density ambient space so the score or velocity field is well-defined everywhere, while straightening the transport path cuts numerical step-by-step motion rules splitting into grid steps error at low step counts.

**Why this hits a hard limit (Few Measurements and Broken Readings):** It overcomes the off-curved surfaces sample-support void that breaks direct score estimation while slashing the live answering-time step budget.

---

## Where Does This Stop Working — and How Could You Disprove It?

- **When the answer flips:** The answer flips whenever the underlying noise, delay, or physical boundary shifts outside what the measurements can see.
- **Exact break test:** Integrate a bimodal target distribution from Gaussian noise using a curved variance-preserving path versus a straight-line flow-matching velocity field at 2, 4, and 8 Euler steps; if the straight path did not cut splitting into grid steps error sharply at low step counts relative to the curved path, the transport-curvature explanation would be falsified.

---

## Formal Names & Verified Sources

| Formal Term | Plain-Language Meaning You Just Learned |
| :--- | :--- |
| **Denoising Score Matching** | learning which way points back to the data island across graded levels of static |
| **Flow Matching (Straight-Line ODE Transport)** | training a velocity field along straight bridges from noise to data to minimize path curve |
| **ODE / SDE Discretization Error** | overshoot caused by taking large straight steps along a curved trajectory |
| **Latent Diffusion Transformer (DiT)** | running the denoising path inside a compact compressed hidden space using a Transformer |

- **Original Course Title:** Score-Based Diffusion, Flow Matching & Few-Step Generative Sampling
- **Pinned Primary Source:** `research/deep-surveys/diffusion-flow-matching-and-generative-transport.md` (`sha256: pinned-in-course...`)
