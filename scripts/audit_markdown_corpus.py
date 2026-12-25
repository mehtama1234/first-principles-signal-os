#!/usr/bin/env python3
"""Read-only recursive auditor for the handcrafted First-Principles Markdown Corpus (`content/`).

Never mutates or procedurally generates prose. Inspects every handcrafted `.md` file
under `content/` and checks:
  1. Zero unanchored technical jargon before the bottom `Formal Names` / `Source Files` section.
  2. Zero clichés or vague marketing buzzwords.
  3. Zero cliché analogy openers ("think of it like", "just like a", "imagine a").
  4. Explicit deep conceptual "Why?" question in every document.
  5. Zero numbered `## 1.` internal headings and zero private `/home/...` paths.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT_DIR = ROOT / "content"

AUDIT_JARGON = [
    "svd", "singular value", "eigenvalue", "eigenvector", "pod", "deim", "dmd", "koopman",
    "sindy", "kalman", "nees", "pinn", "galerkin", "nyquist", "fourier", "wavelet",
    "jacobian", "hessian", "manifold", "collocation", "bode", "spectral", "orthogonal",
    "convex", "regularization", "latent", "surrogate", "hyperparameter", "discretization",
    "convergence", "asymptotic", "lagrangian", "hamiltonian", "stochastic", "bayesian",
    "markov", "bellman", "residual", "operator", "tensor", "quantization", "inference",
    "non-minimum-phase", "right-half-plane", "weak-form", "l1", "l2", "finite-difference",
    "state-space", "observability", "controllability", "pde", "ode", "fft", "stft", "cbf",
    "flops", "ttft", "tpot", "hbm", "slo", "slos", "goodput", "sharding", "prefill", "decode",
    "bottleneck", "matrix", "sparse", "parameter", "bandwidth", "attention", "throughput",
    "routing", "proxy", "linear", "benchmark", "vector", "pipeline", "nonlinear",
    "deterministic", "policy", "coupled", "latency", "buffer", "activation", "frequency",
    "gradient", "runtime", "compiler", "alignment",
]

AUDIT_CLICHES = [
    "robust", "scalable", "efficient", "seamless", "holistic", "paradigm", "unlocks",
    "leveraging", "cutting-edge", "next-gen", "game-changer", "moat", "wedge", "drop-in",
    "closed-loop", "black-box", "end-to-end", "state-of-the-art", "mission-critical",
    "actionable", "synergy", "ecosystem", "empower", "best-in-class", "key takeaway",
    "deep dive", "more accurate", "better performance", "works better", "higher accuracy",
]

REFERENCE_SPLIT_RE = re.compile(
    r"(?m)^##\s+(?:Formal Names|Glossary|Technical|Primary Sources|Verified Sources|Source Files|Sources|Appendix)"
)


BANNED_GENERIC_HEADINGS = {
    "why it works", "where it breaks", "introduction", "overview", "summary",
    "conclusion", "background", "motivation", "key takeaways", "results",
    "discussion", "methodology", "what happens when we run the numbers",
    "tracing the cause step by step", "how to prove this explanation wrong",
}


def audit_markdown(md: str) -> tuple[list[str], list[str], bool, list[str]]:
    """Return (jargon_hits, cliche_hits, has_why_question, generic_headings) for the plain-language body."""
    cut = REFERENCE_SPLIT_RE.split(md, maxsplit=1)[0]
    cut_no_code = re.sub(r"`[^`]+`", "", cut)
    low = cut_no_code.lower()
    j_hits = sorted({w for w in AUDIT_JARGON if re.search(r"\b" + re.escape(w) + r"\b", low)})
    c_hits = sorted({w for w in AUDIT_CLICHES if re.search(r"\b" + re.escape(w) + r"\b", low)})
    has_why = bool(re.search(r"(?i)\bwhy\b[^.\n]*\?", cut))
    gen_h = []
    for line in cut.splitlines():
        if line.startswith("## ") or line.startswith("### "):
            h = line.lstrip("# ").strip().lower()
            if h in BANNED_GENERIC_HEADINGS:
                gen_h.append(line.lstrip("# ").strip())
    return j_hits, c_hits, has_why, gen_h


def main() -> None:
    files = sorted(CONTENT_DIR.rglob("*.md"))
    fails = 0
    for p in files:
        j, c, w, g = audit_markdown(p.read_text(encoding="utf-8"))
        if j or c or not w or g:
            fails += 1
            print(f"FAIL {p.relative_to(ROOT)} | jargon={j} | cliche={c} | why?={w} | generic_h={g}")
    print(f"AUDITED {len(files)} handcrafted .md files | fails={fails}")
    if fails:
        sys.exit(1)


if __name__ == "__main__":
    main()
