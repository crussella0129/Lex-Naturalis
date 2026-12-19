# Lex-Naturalis Architecture: The Typed Taxonomic DAG

**Lex-Naturalis** organizes human formal, natural, biological, engineered, economic, jurisprudential, and computational knowledge—from primitive pre-formal first principles (`T0`) to PhD research frontiers (`T4`)—within a single machine-validated knowledge kernel: the **Typed Taxonomic DAG**.

---

## 1. Design Motivation: Unifying Three Knowledge Paradigms

Large technical compendia traditionally pick one organizational scheme and suffer its blind spots:

1. **Pure Taxonomies (Trees)** give clean directory hierarchies (*Physics → Mechanics*, *Economics → Microeconomics*), but enforce single-inheritance. Cross-cutting fields such as *Information Geometry*, *Mechanism Design*, *Statistical Mechanics*, *Biophysics*, and *Reinforcement Learning* either get artificially siloed or duplicated.
2. **Pure Dependency Graphs (DAGs)** enforce deductive prerequisite order ($A \to B$ if $B$ uses definitions or theorems from $A$), preventing circularity, yet treat every node as an untyped blob—obscuring deep structural isomorphisms across fields.
3. **Pure Type Systems / Ontological Signatures** distinguish formal theorems from falsifiable physical laws, teleonomic biological mechanisms, and deontic legal norms, while capturing shared mathematical interfaces, but lack linear pedagogical flow and human-browsable volume organization.

**Lex-Naturalis** treats these three structures not as competitors, but as **three orthogonal projections of every module**:

$$\mathcal{M} = \langle \text{Taxonomic Locus},\; \text{Dependency Cone},\; \text{Epistemic \& Structural Type} \rangle$$

| Axis | Role in Lex-Naturalis | Source of Truth | Validated Invariant |
| :--- | :--- | :--- | :--- |
| **1. Taxonomic Stratum** | Canonical filesystem path and book navigation across 9 ontological volumes (`01`–`09`). | Directory path under `content/` & `_index.md` manifests | Every module belongs to exactly one canonical Stratum and Part; zero orphan directories. |
| **2. Concept Dependency DAG** | Explicit prerequisite partial order (`requires`) and vertical depth progression (`T0`–`T4`). | Module YAML frontmatter & `schema/syllabus.yaml` | Strict global acyclicity (zero cycles); all referenced IDs resolve. |
| **3. Epistemic & Structural Type System** | Epistemic truth-status (`epistemic_types`) + implemented mathematical interfaces (`traits`). | `schema/epistemic-types.yaml` & `schema/structural-traits.yaml` | Required epistemic disclosures exist; companion artifacts match epistemic regime. |

---

## 2. Axis I: The Nine Ontological Strata

The repository's top-level taxonomy orders disciplines by **irreducible ontological and epistemic emergence**. A domain forms a distinct Stratum precisely when it introduces new primitive objects and truth-conditions that cannot be collapsed into earlier strata without losing explanatory level:

| Stratum | Directory & Prefix | Ontological Transition & Primitives Introduced |
| :--- | :--- | :--- |
| **I. Logic & Formal Foundations** | `content/01-logic-and-foundations/` (`logic.*`) | Syntax, inductive trees, formal proof ($\vdash$), semantic models ($\models$), modal frames, sets, dependent types, categories. |
| **II. Pure Mathematics & Geometry** | `content/02-mathematics-and-geometry/` (`math.*`) | Combinatorial complexes, algebraic structures, topological & geometric spaces, manifolds, measures, analytic flows, probability. |
| **III. Computation & Information** | `content/03-computation-and-information/` (`comp.*`) | Effective algorithms, asymptotic resource bounds, computer systems, program semantics, entropy, channels, cryptographic hardness. |
| **IV. Physical, Chemical & Earth Sciences** | `content/04-physical-and-earth-sciences/` (`phys.*`) | Inanimate observables, spacetime, gauge symmetries, quantum states, condensed-matter phases, chemical bonds, planetary/climate dynamics. |
| **V. Life, Ecological & Cognitive Sciences** | `content/05-life-and-cognitive-sciences/` (`bio.*`) | Genetic coding, Darwinian selection, teleonomic function, metabolism & homeostasis, pathology/medicine, ecosystems, neural circuits, biological mind. |
| **VI. Engineering & Cyber-Physical Systems** | `content/06-engineering-and-control/` (`eng.*`) | Purposeful physical synthesis: feedback loops, observers, robustness margins, semiconductors, chemical/bio processes, robotics, safety verification. |
| **VII. Decision, Game Theory & Economics** | `content/07-economics-and-game-theory/` (`econ.*`) | Utility preferences, strategic incentives, equilibria, social-choice mechanisms, markets, prices, macroeconomic & financial dynamics. |
| **VIII. Human Systems, Language, Law & Epistemology** | `content/08-human-systems-law-and-epistemology/` (`hum.*`) | Compositional human language, social/demographic networks, political institutions, Hohfeldian/deontic law, axiomatic ethics, scientific measurement & epistemology. |
| **IX. Artificial Intelligence & Synthetic Cognition** | `content/09-artificial-intelligence/` (`ai.*`) | Statistical generalization, learned representations, generative flows, language/multimodal foundation architectures, RL agency, reasoning, interpretability, alignment. |

### Why Strata IV/V and VII/VIII Are Separated

1. **Inanimate Physics (`IV`) vs. Living & Cognitive Systems (`V`)**: Abiotic physics and chemistry are governed purely by ahistorical symmetries, conservation laws, and variational/thermodynamic potentials (`Empirical::Law`). Living and cognitive systems introduce *heritable genetic information*, *Darwinian selection*, *homeostatic setpoints*, and *functional/dysfunctional organization* (`Empirical::FunctionalMechanism`)—providing the biological bridge from physical matter to human perception/cognition (`VII`–`VIII`) and AI (`IX`).
2. **Strategic Economics (`VII`) vs. Language, Law & Epistemology (`VIII`)**: Game theory and economics analyze incentive equilibria and resource allocation (`Normative::Equilibrium`, `Normative::Mechanism`). Human civilization additionally rests on compositional symbolic language, deontic rights/obligations (`Normative::Deontic`), axiomatic welfare/population ethics, and representational measurement & scientific methodology (`Meta::EpistemicPrinciple`)—completing the literal *Lex Naturalis* arc and supplying the formal prerequisites for Foundation Language Models and Constitutional AI Alignment in Stratum IX.

---

## 3. Axis II: The Concept Dependency DAG & Five Depth Tiers

### 3.1 Global Prerequisite Graph
Every content module declares a globally unique namespaced identifier (e.g., `logic.syntax-and-induction`, `bio.evolutionary-dynamics-and-population-genetics`, `hum.formal-jurisprudence-and-constitutional-systems`) and an explicit list of prerequisite module IDs in `requires`.

- Cross-stratum edges are first-class citizens: `ai.formal-safety-alignment-and-ai-governance` (`IX`) simultaneously `requires` `eng.cyber-physical-and-fault-tolerant-systems` (`VI`), `hum.axiomatic-ethics-welfare-and-population-axiology` (`VIII`), `ai.multi-agent-learning-and-strategic-ai` (`IX`), and `ai.automated-reasoning-sat-smt-and-neural-proving` (`IX`).
- `tools/validate_corpus.py` verifies topological sortability across all 108 canonical modules (`planned` syllabus nodes and `authored` chapters alike).

### 3.2 Vertical Depth Tiers (`T0`–`T4`)
Within each module, exposition ascends monotonically across five standardized tiers:

- **`T0` — First Principles & Motivation**: Pre-formal problem statement, concrete motivating puzzles, failure of naive approaches. Assumes zero domain jargon beyond declared prerequisites.
- **`T1` — Core Formalism**: Exact definitions, core propositions, complete self-contained proofs, canonical examples, and *sharpness counterexamples* showing why each hypothesis is indispensable.
- **`T2` — Structural & Constructive Theory**: Structural theorems, dualities, algorithmic constructions, and explicit cross-stratum **Structural Trait** linkages.
- **`T3` — Graduate Theory**: Full mathematical or empirical generality, technical proof machinery, edge pathologies, and explicit validity/identifiability boundaries.
- **`T4` — PhD & Research Frontier**: Modern landmark theorems, active open problems and conjectures, known proof or empirical obstructions, and curated primary literature.

---

## 4. Axis III: The Lex-Naturalis Type System

The type system enforces epistemic discipline via two machine-checked registries in `schema/`.

### 4.1 Seven Epistemic Families / 17 Epistemic Types (`schema/epistemic-types.yaml`)

1. **`Formal` (`Axiom`, `Definition`, `Theorem`)** — Deductive constructions within an explicitly named foundational system (`ZFC`, `MLTT`, `FirstOrderLogic`, `CategoryTheory`), requiring full proofs and hypothesis-sharpness counterexamples.
2. **`Empirical` (`Law`, `Model`, `FunctionalMechanism`)** — Falsifiable descriptors of natural, biological, and cognitive phenomena:
   - `Law` & `Model` require *Observables*, *Symmetries*, *Regime of Validity*, and *Breakdown Boundary*.
   - `FunctionalMechanism` (Stratum V & IX cognitive models) additionally requires *Biophysical Substrate*, *Homeostatic/Selective Function tested against neutral-drift nulls*, and *Pathology/Dysregulation Regime*.
3. **`Computational` (`Algorithm`, `Complexity`)** — Effective procedures and resource bounds requiring input/output specs, correctness invariants, complexity bounds, and conditional vs. unconditional hardness disclosures.
4. **`Engineering` (`SystemSpec`, `Tradeoff`)** — Synthesized architectures under uncertainty and conservation limits (Bode, Shannon, Carnot, Landauer, CAP).
5. **`Normative` (`Decision`, `Equilibrium`, `Mechanism`, `Deontic`)**:
   - `Decision`, `Equilibrium`, & `Mechanism` require explicit *Agent & Institutional Signatures* (preferences, information partitions, compute bounds, commitment power).
   - `Deontic` (jurisprudence, constitutional rules, welfare/population ethics, formal safety guardrails) requires explicit *Normative Primitives* (e.g., Hohfeldian right/duty/power/immunity), *Defeasibility/Priority Rules* for conflicting duties, and *Axiomatic Impossibility Boundaries*.
6. **`Meta` (`EpistemicPrinciple`)** — Representational measurement, scale invariance, identifiability vs. observational equivalence (underdetermination), and formal confirmation/falsification boundaries.
7. **`Frontier` (`Conjecture`, `OpenProblem`)** — Active research boundaries with exact barriers and primary literature.

### 4.2 Twenty-Five Structural Traits / Typeclasses (`schema/structural-traits.yaml`)
Mathematical structures defined at their canonical `origin_module` expose **Structural Traits** implemented across downstream strata—including `trait.inductive-algebra`, `trait.kripke-modal-frame`, `trait.combinatorial-matroid-graph`, `trait.group-symmetry`, `trait.symplectic-flow`, `trait.variational-principle`, `trait.legendre-fenchel-duality`, `trait.reaction-diffusion-stoichiometry`, `trait.evolutionary-replicator`, `trait.markov-kernel`, `trait.fixed-point-equilibrium`, `trait.causal-structural-graph`, and `trait.measurement-scale-invariance`.

---

## 5. Selective Companion Verification Policy

1. **Machine-Checked Formal Proofs (`formal/` — Lean 4)**:
   - Used for foundational logic, modal systems, set/type/category foundations (Stratum I), core combinatorics/algebra/topology/analysis/probability (Stratum II), computability & program verification (Stratum III), safety-critical cyber-physical logic (Stratum VI), discrete axiomatic game/social-choice theorems (Stratum VII), and formal grammars, Hohfeldian/deontic jurisprudence, and welfare/population impossibility theorems (Stratum VIII).
2. **Reproducible Computational Models (`compute/` — Python / NumPy / SciPy)**:
   - Used selectively where non-integrable dynamics, numerical PDEs, reaction-diffusion/evolutionary/neural dynamics, control synthesis, equilibrium solvers, econometric identification, or deep learning dynamics illuminate behavior beyond closed-form derivation.
