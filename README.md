# Lex-Naturalis

A comprehensive, machine-validated repository on mathematics, logic, geometry, natural sciences, engineering, economics, game theory, computation, artificial intelligence, and broader descriptors of the natural and human world—from primitive first principles (`T0`) to PhD-level research frontiers (`T4`).

---

## Architecture: The Typed Taxonomic DAG

Rather than organizing human knowledge as an isolated folder tree or an untyped note graph, **Lex-Naturalis** indexes every subject across three orthogonal axes (specified in [docs/ARCHITECTURE.md](file:///c:/Users/charl/Lex-Naturalis/docs/ARCHITECTURE.md)):

1. **Taxonomic Strata (7 Volumes)**: Canonical organization by ontological emergence—from pure syntax and formal proof up through mathematical structures, computation, physical law, engineered control, strategic/economic agency, and intelligence.
2. **Concept Dependency DAG & 5 Depth Tiers (`T0`–`T4`)**: Explicit machine-checked prerequisite links (`requires`) ensuring zero circular definitions, paired with a standardized vertical progression inside every module (`T0` First Principles → `T1` Core Formalism → `T2` Structural Theory → `T3` Graduate Generality → `T4` PhD & Open Frontier).
3. **Epistemic & Structural Type System**:
   - **Epistemic Types** ([schema/epistemic-types.yaml](file:///c:/Users/charl/Lex-Naturalis/schema/epistemic-types.yaml)) distinguish deductive mathematical theorems (`Formal::Theorem`) from falsifiable physical models with explicit validity/breakdown boundaries (`Empirical::Model`), engineering synthesis under conservation constraints (`Engineering::SystemSpec`), and strategic models over typed agents (`Normative::Equilibrium`).
   - **Structural Traits** ([schema/structural-traits.yaml](file:///c:/Users/charl/Lex-Naturalis/schema/structural-traits.yaml)) capture formal mathematical interfaces—such as `trait.legendre-fenchel-duality`, `trait.symplectic-flow`, `trait.markov-kernel`, and `trait.fixed-point-equilibrium`—instantiated rigorously across disciplines.

---

## The Seven Ontological Strata

| Stratum | Path | Core Scope |
| :--- | :--- | :--- |
| **I. Logic & Formal Foundations** | [content/01-logic-and-foundations/](file:///c:/Users/charl/Lex-Naturalis/content/01-logic-and-foundations/_index.md) | Metalogic, Propositional & First-Order Logic, Proof/Model Theory, ZFC Set Theory, Dependent Type Theory, Category Theory |
| **II. Pure Mathematics & Geometry** | [content/02-mathematics-and-geometry/](file:///c:/Users/charl/Lex-Naturalis/content/02-mathematics-and-geometry/_index.md) | Algebra, Number Theory, Topology, Differential/Riemannian/Symplectic/Algebraic Geometry, Analysis, PDEs, Measure Probability & Statistics |
| **III. Computation & Information** | [content/03-computation-and-information/](file:///c:/Users/charl/Lex-Naturalis/content/03-computation-and-information/_index.md) | Computability, Complexity, Algorithms & Optimization, Programming Languages & Verification, Classical/Quantum Information, Cryptography |
| **IV. Physical & Natural Sciences** | [content/04-natural-sciences/](file:///c:/Users/charl/Lex-Naturalis/content/04-natural-sciences/_index.md) | Analytical & Continuum Mechanics, Electrodynamics, Relativity, Quantum & Statistical Physics, QFT, Chemistry, Evolutionary/Neuro/Earth Systems |
| **V. Engineering & Control Systems** | [content/05-engineering-and-control/](file:///c:/Users/charl/Lex-Naturalis/content/05-engineering-and-control/_index.md) | Signals & Systems, Optimal/Robust/Stochastic Control, Filtering & Identification, Networks, Thermo-Fluid/Solid Systems, Robotics |
| **VI. Decision, Game Theory & Economics** | [content/06-economics-and-game-theory/](file:///c:/Users/charl/Lex-Naturalis/content/06-economics-and-game-theory/_index.md) | Utility & Decision Theory, Non-Cooperative/Evolutionary/Mean-Field Games, Mechanism Design & Social Choice, Micro/Macro/Econometrics/Finance, Social Networks |
| **VII. Artificial Intelligence** | [content/07-artificial-intelligence/](file:///c:/Users/charl/Lex-Naturalis/content/07-artificial-intelligence/_index.md) | Statistical Learning Theory, Deep Optimization, Probabilistic/Generative Flows, Geometric & Sequence Architectures, Reinforcement Learning, Automated Reasoning, Alignment |

---

## Key Documents & Directories

- **Constitutional Docs**:
  - [docs/ARCHITECTURE.md](file:///c:/Users/charl/Lex-Naturalis/docs/ARCHITECTURE.md) — Specification of the Typed Taxonomic DAG and companion verification policy.
  - [docs/AUTHORING_STANDARD.md](file:///c:/Users/charl/Lex-Naturalis/docs/AUTHORING_STANDARD.md) — `T0`–`T4` rigor rubric, hypothesis-sharpness rules, and unified cross-stratum notation table.
  - [docs/MASTER_SYLLABUS.md](file:///c:/Users/charl/Lex-Naturalis/docs/MASTER_SYLLABUS.md) — Complete 7-stratum volume, part, and module syllabus with DAG prerequisites and verification flags.
  - [docs/CONCEPT_GRAPH.md](file:///c:/Users/charl/Lex-Naturalis/docs/CONCEPT_GRAPH.md) — Auto-compiled corpus statistics, topological reading order, and cross-stratum structural trait index.
- **Type System & Validation Tooling**:
  - `schema/` — Epistemic type registry, structural trait registry, and JSON Schema for module frontmatter.
  - `tools/validate_corpus.py` — Validates YAML schemas, DAG acyclicity, epistemic requirements, trait references, and Lean/compute anchor integrity.
  - `tools/build_graph.py` — Compiles [docs/CONCEPT_GRAPH.md](file:///c:/Users/charl/Lex-Naturalis/docs/CONCEPT_GRAPH.md) from the syllabus and authored chapters.
- **Companion Verification Workspaces**:
  - `formal/` — Selective **Lean 4** formalizations of foundational deductive structures and theorems.
  - `compute/` — Selective reproducible **Python** numerical solvers, dynamical simulations, and reference algorithms.

---

## Quick Verification Commands

```powershell
# Validate schemas, global Concept DAG acyclicity, traits, and Lean/compute anchor links
python tools/validate_corpus.py

# Recompile the corpus concept graph, topological index, and structural trait matrix
python tools/build_graph.py

# (When Lean 4 / elan is installed) Typecheck formal proofs
Push-Location formal; lake build; Pop-Location
```

## License

Released under the [MIT License](file:///c:/Users/charl/Lex-Naturalis/LICENSE).
