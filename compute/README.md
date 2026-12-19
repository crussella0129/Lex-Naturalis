# Lex-Naturalis — Computational & Simulation Workspace (`compute/`)

This package houses **selective**, reproducible numerical implementations and dynamical simulations for modules whose epistemic regime (`Empirical::Model`, `Computational::Algorithm`, `Engineering::SystemSpec`, `Normative::Equilibrium`) benefits from computation beyond closed-form analytical proofs.

- Pure deductive chapters (`logic.*`, foundational `math.*`) do **not** include ceremonial scripts here; their formal verification lives in [`../formal/`](file:///c:/Users/charl/Lex-Naturalis/formal/README.md).
- Every computational artifact referenced by a chapter's `compute_refs` frontmatter field is verified by `python tools/validate_corpus.py`.
