# Lex-Naturalis

A comprehensive, machine-validated repository on mathematics, logic, geometry, physical and life sciences, engineering, economics, game theory, language, law, epistemology, computation, and artificial intelligence—from primitive first principles (`T0`) to PhD-level research frontiers (`T4`).

---

## Architecture: The Typed Taxonomic DAG

Rather than organizing human knowledge as an isolated folder tree or an untyped note graph, **Lex-Naturalis** indexes every subject across three orthogonal axes (specified in [docs/ARCHITECTURE.md](file:///c:/Users/charl/Lex-Naturalis/docs/ARCHITECTURE.md)):

1. **Taxonomic Strata (9 Volumes)**: Canonical organization by irreducible ontological emergence—from pure syntax and formal proof up through mathematical structures, computation, inanimate physical law, living & cognitive organisms, engineered cyber-physical systems, strategic/economic agency, human language/law/epistemology, and synthetic intelligence.
2. **Concept Dependency DAG & 5 Depth Tiers (`T0`–`T4`)**: Explicit machine-checked prerequisite links (`requires`) ensuring zero circular definitions, paired with a standardized vertical progression inside every module (`T0` First Principles → `T1` Core Formalism → `T2` Structural Theory → `T3` Graduate Generality → `T4` PhD & Open Frontier).
3. **Epistemic & Structural Type System**:
   - **17 Epistemic Types across 7 Families** ([schema/epistemic-types.yaml](file:///c:/Users/charl/Lex-Naturalis/schema/epistemic-types.yaml)) distinguish deductive mathematical theorems (`Formal::Theorem`) from falsifiable physical models (`Empirical::Model`), biological/cognitive functional mechanisms (`Empirical::FunctionalMechanism`), engineering conservation bounds (`Engineering::Tradeoff`), strategic equilibria (`Normative::Equilibrium`), jurisprudential/ethical obligations (`Normative::Deontic`), and representational measurement principles (`Meta::EpistemicPrinciple`).
   - **25 Structural Traits** ([schema/structural-traits.yaml](file:///c:/Users/charl/Lex-Naturalis/schema/structural-traits.yaml)) capture formal mathematical interfaces—such as `trait.legendre-fenchel-duality`, `trait.symplectic-flow`, `trait.kripke-modal-frame`, `trait.reaction-diffusion-stoichiometry`, `trait.evolutionary-replicator`, `trait.fixed-point-equilibrium`, and `trait.measurement-scale-invariance`—instantiated rigorously across disciplines.

---

## The Nine Ontological Strata

| Stratum | Path | Core Scope |
| :--- | :--- | :--- |
| **I. Logic & Formal Foundations** | [content/01-logic-and-foundations/](file:///c:/Users/charl/Lex-Naturalis/content/01-logic-and-foundations/_index.md) | Metalogic, Propositional/Modal/First-Order Logic, Proof/Model Theory, Incompleteness, ZFC Set Theory, Dependent Type Theory, Category Theory |
| **II. Pure Mathematics & Geometry** | [content/02-mathematics-and-geometry/](file:///c:/Users/charl/Lex-Naturalis/content/02-mathematics-and-geometry/_index.md) | Combinatorics & Matroids, Algebra, Number Theory, Topology, Riemannian/Symplectic/Algebraic Geometry, Analysis, PDEs, Measure Probability & Causality |
| **III. Computation & Information** | [content/03-computation-and-information/](file:///c:/Users/charl/Lex-Naturalis/content/03-computation-and-information/_index.md) | Computability, Complexity, Algorithms & Optimization, PL & Verification, Computer Systems/Databases, Shannon/Kolmogorov Information, Cryptography |
| **IV. Physical, Chemical & Earth Sciences** | [content/04-physical-and-earth-sciences/](file:///c:/Users/charl/Lex-Naturalis/content/04-physical-and-earth-sciences/_index.md) | Analytical/Continuum/Fluid Mechanics, Electrodynamics, Relativity & Cosmology, Quantum/Statistical/Condensed-Matter Physics, QFT, Quantum Chemistry, Climate |
| **V. Life, Ecological & Cognitive Sciences** | [content/05-life-and-cognitive-sciences/](file:///c:/Users/charl/Lex-Naturalis/content/05-life-and-cognitive-sciences/_index.md) | Molecular/Cellular Biophysics, Metabolism & Morphogenesis, Population Genetics & Evolution, Physiology & Medicine, Ecology & Epidemiology, Neuroscience & Psychology |
| **VI. Engineering & Cyber-Physical Systems** | [content/06-engineering-and-control/](file:///c:/Users/charl/Lex-Naturalis/content/06-engineering-and-control/_index.md) | Signals & Systems, Optimal/Robust/Stochastic Control, Filtering & Identification, Communications, Semiconductors, Process/Structural/Energy Systems, Robotics, CPS Safety |
| **VII. Decision, Game Theory & Economics** | [content/07-economics-and-game-theory/](file:///c:/Users/charl/Lex-Naturalis/content/07-economics-and-game-theory/_index.md) | Axiomatic Utility, Non-Cooperative/Epistemic/Evolutionary/Mean-Field Games, Social Choice & Mechanism Design, Micro/Macro/HANK, Econometrics, Asset Pricing |
| **VIII. Human Systems, Language, Law & Epistemology** | [content/08-human-systems-law-and-epistemology/](file:///c:/Users/charl/Lex-Naturalis/content/08-human-systems-law-and-epistemology/_index.md) | Formal Grammars, Montague Semantics & Pragmatics, Social Networks/Demography/Urban Scaling, Political Institutions, Hohfeldian/Deontic Law, Axiomatic Ethics, Measurement & Philosophy of Science |
| **IX. Artificial Intelligence & Synthetic Cognition** | [content/09-artificial-intelligence/](file:///c:/Users/charl/Lex-Naturalis/content/09-artificial-intelligence/_index.md) | Statistical Learning Theory, Deep Optimization, Variational/Diffusion Flows, Geometric & Language Foundation Models, RL & Multi-Agent AI, Automated Proving, Interpretability, Alignment |

---

## Key Documents & Directories

- **Constitutional Docs**:
  - [docs/ARCHITECTURE.md](file:///c:/Users/charl/Lex-Naturalis/docs/ARCHITECTURE.md) — Specification of the Typed Taxonomic DAG, the 9 Ontological Strata, and companion verification policy.
  - [docs/AUTHORING_STANDARD.md](file:///c:/Users/charl/Lex-Naturalis/docs/AUTHORING_STANDARD.md) — `T0`–`T4` rigor rubric, hypothesis-sharpness rules, epistemic hygiene, and unified cross-stratum notation table.
  - [docs/MASTER_SYLLABUS.md](file:///c:/Users/charl/Lex-Naturalis/docs/MASTER_SYLLABUS.md) — Complete 9-stratum volume, part, and module syllabus with DAG prerequisites and verification flags.
  - [docs/CONCEPT_GRAPH.md](file:///c:/Users/charl/Lex-Naturalis/docs/CONCEPT_GRAPH.md) — Auto-compiled corpus statistics, topological reading order, and cross-stratum structural trait matrix.
- **Type System & Validation Tooling**:
  - `schema/` — Epistemic type registry, structural trait registry, module JSON Schema, and canonical 9-stratum syllabus registry.
  - `tools/validate_corpus.py` — Validates YAML schemas, global DAG acyclicity, orphan-directory hygiene, epistemic requirements, trait references, and Lean/compute anchor integrity.
  - `tools/build_graph.py` — Compiles [docs/MASTER_SYLLABUS.md](file:///c:/Users/charl/Lex-Naturalis/docs/MASTER_SYLLABUS.md) and [docs/CONCEPT_GRAPH.md](file:///c:/Users/charl/Lex-Naturalis/docs/CONCEPT_GRAPH.md).
- **Companion Verification Workspaces**:
  - `formal/` — Selective **Lean 4** formalizations of foundational deductive structures and axiomatic theorems.
  - `compute/` — Selective reproducible **Python** numerical solvers, dynamical simulations, and reference algorithms.

---

## Quick Verification Commands

```powershell
# Validate schemas, global Concept DAG acyclicity, traits, and Lean/compute anchor links
python tools/validate_corpus.py

# Recompile the master syllabus, concept graph, and stratum _index.md manifests
python tools/build_graph.py --sync-indices

# (When Lean 4 / elan is installed) Typecheck formal proofs
Push-Location formal; lake build; Pop-Location
```

## License

Released under the [MIT License](file:///c:/Users/charl/Lex-Naturalis/LICENSE).
