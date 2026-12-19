# Lex-Naturalis Architecture: The Typed Taxonomic DAG

**Lex-Naturalis** organizes human formal, natural, engineered, social, and computational knowledge—from primitive pre-formal first principles (`T0`) to PhD research frontiers (`T4`)—within a single machine-validated knowledge kernel: the **Typed Taxonomic DAG**.

---

## 1. Design Motivation: Unifying Three Knowledge Paradigms

Large technical compendia traditionally pick one organizational scheme and suffer its blind spots:

1. **Pure Taxonomies (Trees)** give clean directory hierarchies (*Physics → Mechanics*, *Economics → Microeconomics*), but enforce single-inheritance. Cross-cutting fields such as *Information Geometry*, *Mechanism Design*, *Statistical Mechanics*, and *Reinforcement Learning* either get artificially siloed or duplicated.
2. **Pure Dependency Graphs (DAGs)** enforce deductive prerequisite order ($A \to B$ if $B$ uses definitions or theorems from $A$), preventing circularity, yet treat every node as an untyped blob—obscuring deep structural isomorphisms across fields.
3. **Pure Type Systems / Ontological Signatures** distinguish formal theorems from falsifiable physical laws and capture shared mathematical interfaces, but lack linear pedagogical flow and human-browsable volume organization.

**Lex-Naturalis** treats these three structures not as competitors, but as **three orthogonal projections of every module**:

$$\mathcal{M} = \langle \text{Taxonomic Locus},\; \text{Dependency Cone},\; \text{Epistemic \& Structural Type} \rangle$$

| Axis | Role in Lex-Naturalis | Source of Truth | Validated Invariant |
| :--- | :--- | :--- | :--- |
| **1. Taxonomic Stratum** | Canonical filesystem path and book navigation across 7 ontological volumes (`01`–`07`). | Directory path under `content/` & `_index.md` manifests | Every module belongs to exactly one canonical Stratum and Part. |
| **2. Concept Dependency DAG** | Explicit prerequisite partial order (`requires`) and vertical depth progression (`T0`–`T4`). | Module YAML frontmatter (`id`, `requires`, `tiers`) | Strict global acyclicity (zero cycles); all referenced IDs resolve. |
| **3. Epistemic & Structural Type System** | Epistemic truth-status (`epistemic_types`) + implemented mathematical interfaces (`traits`). | `schema/epistemic-types.yaml` & `schema/structural-traits.yaml` | Required epistemic disclosures exist; companion artifacts match epistemic regime. |

---

## 2. Axis I: The Seven Ontological Strata

The repository's top-level taxonomy orders disciplines by **ontological and formal emergence**. Each subsequent stratum introduces a new class of primitives atop the formal apparatus of earlier strata:

| Stratum | Directory | Ontological Primitives Introduced |
| :--- | :--- | :--- |
| **I. Logic & Formal Foundations** | `content/01-logic-and-foundations/` | Syntax, inductive trees, formal proof ($\vdash$), semantic models ($\models$), sets, dependent types, categories. |
| **II. Pure Mathematics & Geometry** | `content/02-mathematics-and-geometry/` | Algebraic structures, topological & geometric spaces, manifolds, measures, analytic flows, probability measures. |
| **III. Computation & Information** | `content/03-computation-and-information/` | Effective procedures, asymptotic resource bounds, computational state transitions, entropy, channels, cryptographic hardness. |
| **IV. Physical & Natural Sciences** | `content/04-natural-sciences/` | Physical observables, spacetime, action/symmetries, quantum states, thermodynamic ensembles, chemical/biological replicators. |
| **V. Engineering & Control Systems** | `content/05-engineering-and-control/` | Actuated plants, feedback loops, observers, stability/robustness margins, physical & thermodynamic design constraints. |
| **VI. Decision, Game Theory, Economics & Human Systems** | `content/06-economics-and-game-theory/` | Preferences, beliefs, strategic incentives, institutional mechanisms, markets, prices, collective human networks. |
| **VII. Artificial Intelligence & Cognitive Systems** | `content/07-artificial-intelligence/` | Statistical generalization from data, learned representations, world models, sequential decision policies, multi-agent alignment. |

---

## 3. Axis II: The Concept Dependency DAG & Five Depth Tiers

### 3.1 Global Prerequisite Graph
Every content module declares a globally unique identifier (e.g., `logic.syntax-and-induction`, `math.measure-theoretic-probability`, `econ.arrow-impossibility`) and an explicit list of prerequisite module IDs in `requires`.

- Cross-stratum edges are first-class citizens: a module in Stratum VII (*Diffusion Generative Models*) directly `requires` modules in Stratum II (*Itô Stochastic Differential Equations*), Stratum III (*KL Divergence & Rate-Distortion*), and Stratum IV (*Fokker–Planck Dynamics*).
- `tools/validate_corpus.py` verifies topological sortability across the entire corpus (`planned` syllabus nodes and `authored` chapters alike).

### 3.2 Vertical Depth Tiers (`T0`–`T4`)
Within each module, exposition ascends monotonically across five standardized tiers:

- **`T0` — First Principles & Motivation**: Pre-formal problem statement, concrete motivating puzzles, failure of naive approaches. Assumes zero domain jargon beyond declared prerequisites.
- **`T1` — Core Formalism**: Exact definitions, core propositions, complete self-contained proofs, canonical examples, and *sharpness counterexamples* showing why each hypothesis is indispensable.
- **`T2` — Structural & Constructive Theory**: Structural theorems, dualities, algorithmic constructions, and explicit cross-stratum **Structural Trait** linkages.
- **`T3` — Graduate Theory**: Full mathematical or empirical generality (infinite-dimensional, measure-theoretic, manifold, or incomplete-information regimes), technical proof machinery, edge pathologies, and validity boundaries.
- **`T4` — PhD & Research Frontier**: Modern landmark theorems, active open problems and conjectures, known proof or computational obstructions, and curated primary literature.

---

## 4. Axis III: The Lex-Naturalis Type System

Because `Lex-Naturalis` spans pure mathematics *and* empirical, engineered, and social worlds, conflating a deductive theorem with an idealized physical model or an economic rationality postulate is a fatal category error. The type system enforces epistemic hygiene via two registries in `schema/`.

### 4.1 Epistemic Types (`schema/epistemic-types.yaml`)
Every module declares its primary and secondary epistemic judgments, each carrying mandatory structural obligations:

1. **`Formal::Axiom` & `Formal::Definition`** — Primitive postulates and syntactic/semantic constructions within an explicitly named foundational system (`ZFC`, `MLTT`, `FirstOrderLogic`, `CategoryTheory`).
2. **`Formal::Theorem`** — Deductively proven consequence of declared axioms and definitions. Requires explicit hypotheses, full proof, and hypothesis-sharpness analysis.
3. **`Empirical::Law` & `Empirical::Model`** — Mathematical descriptors of natural phenomena over measurable observables. **Mandatory disclosures**:
   - *Observables & State Space*
   - *Invariances & Symmetries*
   - *Regime of Validity* (characteristic length/time/energy/population scales, continuum or mean-field limits)
   - *Breakdown Boundary* (where and why the model fails, and which deeper model supersedes it)
4. **`Computational::Algorithm` & `Computational::Complexity`** — Constructive procedures or hardness bounds. **Mandatory disclosures**: input/output specification, correctness invariant, time/space/communication complexity, and numerical/approximation behavior.
5. **`Engineering::SystemSpec` & `Engineering::Tradeoff`** — Synthesized architectures under physical and informational constraints. **Mandatory disclosures**: objective functional, disturbance/uncertainty model, stability/robustness margins, and fundamental conservation or trade-off limits (e.g., Bode sensitivity integral, Shannon capacity, Carnot efficiency).
6. **`Normative::Decision`, `Normative::Equilibrium`, & `Normative::Mechanism`** — Formal models of agency and strategic interaction. **Mandatory disclosures**: explicit *Agent Signature* (preference axioms, epistemic/information partition, computational/rationality assumptions, commitment & institutional enforcement rules).
7. **`Frontier::Conjecture` & `Frontier::OpenProblem`** — Unresolved research boundaries with precise formulation, known special cases, and technical barriers.

### 4.2 Structural Traits / Typeclasses (`schema/structural-traits.yaml`)
Mathematical structures defined in Strata I–III expose **Structural Traits** (analogous to Lean 4 `class` declarations or category-theoretic functors) that downstream modules declare in `traits: [...]`:

- When *Hamiltonian Mechanics*, *Symplectic Integrators*, and *Conservative Dynamical Systems* all implement `trait.symplectic-flow`, or when *Thermodynamics*, *Convex Optimization*, *Microeconomic Consumer Theory*, and *Variational Inference* all implement `trait.legendre-fenchel-duality`, `tools/build_graph.py` indexes them into a cross-stratum isomorphism table.
- Downstream chapters can therefore invoke general theorems proven once at the trait definition rather than re-deriving special cases in incompatible notation.

---

## 5. Selective Companion Verification Policy

Companion code and formal proof files are driven strictly by epistemic leverage—never added as ceremonial boilerplate:

1. **Machine-Checked Formal Proofs (`formal/` — Lean 4)**:
   - Used for foundational logic, set/type/category foundations (Stratum I), core algebraic/topological/analytic structures (Stratum II), computability & program semantics (Stratum III), and discrete axiomatic theorems in decision/social choice/game theory (Stratum VI, e.g., Arrow's theorem, VCG truthfulness).
   - Linked from prose frontmatter via `lean_decls`, validated statically by `tools/validate_corpus.py` and checked by `lake build` when Lean 4 is present.
2. **Reproducible Computational Models (`compute/` — Python / NumPy / SciPy)**:
   - Used selectively where non-integrable dynamics, numerical PDEs, stochastic simulation, control synthesis, equilibrium computation, or learning dynamics illuminate behavior beyond closed-form derivation.
   - Linked from prose frontmatter via `compute_refs` and verified by `tools/validate_corpus.py`.
