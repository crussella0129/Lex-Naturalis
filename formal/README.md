# Lex-Naturalis — Lean 4 Formalization Workspace (`formal/`)

This workspace houses selective machine-checked **Lean 4** formalizations for deductive modules across `Lex-Naturalis` (Stratum I Foundations, Stratum II Core Combinatorics/Algebra/Topology/Analysis/Probability, Stratum III Computability & Program Verification, Stratum VI Cyber-Physical Safety Logic, Stratum VII Discrete Axiomatic Game Theory & Social Choice, and Stratum VIII Formal Grammars, Hohfeldian/Deontic Jurisprudence & Welfare Axiology).

## Design Principles

1. **Strict Metalanguage Separation**: In Stratum I (`LexNaturalis/Foundations/`), object-language formulas (`Form V`) and object-language deductive calculi (`ND`, `CND`) are encoded as explicit inductive data/judgment families rather than collapsed into Lean's ambient `Prop`.
2. **Zero-Dependency Root Kernel**: The Stratum I root modules depend solely on Lean 4's core standard library (`leanprover/lean4:v4.16.0`), allowing instant typechecking without external network downloads. As Stratum II modules are formalized in Phase 2, `mathlib4` can be added as a `[[require]]` target in `lakefile.toml`.
3. **CI / Prose Synchronization**: Every declaration listed under `lean_decls` in a chapter's YAML frontmatter is checked by `python tools/validate_corpus.py`.

## Building & Typechecking

Once [elan](https://github.com/leanprover/elan) (the Lean version manager) is installed:

```powershell
Push-Location formal
lake build
Pop-Location
```
