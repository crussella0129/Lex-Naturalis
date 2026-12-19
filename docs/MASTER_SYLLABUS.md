# Lex-Naturalis — Master Seven-Stratum Syllabus

This document is compiled from [schema/syllabus.yaml](file:///c:/Users/charl/Lex-Naturalis/schema/syllabus.yaml) and synchronized with authored chapters under `content/`. Every module listed below participates in the global **Typed Taxonomic DAG** validated by `tools/validate_corpus.py`.

## Verification & Status Legend
- **Status**: `authored` / `verified` (full `T0`–`T4` prose live in `content/`), `planned` (registered in global DAG awaiting prose).
- **Verification Mode**:
  - `prose + lean4`: Rigorous exposition paired with machine-checked **Lean 4** formalization in `formal/`.
  - `prose + compute`: Rigorous derivations paired with reproducible numerical simulation / solver in `compute/`.
  - `prose + lean4 + compute`: Both machine-checked deductive core and computational realization.
  - `prose`: Complete deductive proofs or analytical derivations, sharpness counterexamples, and `T1`–`T4` exercises.

---

## Stratum I: Logic & Formal Foundations (`01-logic-and-foundations`)

Establishes the primitive syntactic, proof-theoretic, model-theoretic, set-theoretic, type-theoretic, and categorical bedrock upon which all mathematical and empirical descriptions of reality rest.

### Part 01 — Metalogic, Syntax & Propositional Systems (`01-metalogic-and-propositional-systems`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `logic.syntax-and-induction` | [Metalanguage, Formal Syntax, and Structural Induction](file:///c:/Users/charl/Lex-Naturalis/content/01-logic-and-foundations/01-metalogic-and-propositional-systems/01-syntax-and-induction.md) | `D0` | **authored** | `prose + lean4` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.inductive-algebra`, `trait.initial-semantics` | *(Root)* |
| `logic.deductive-systems` | [Deductive Calculi: Hilbert, Natural Deduction, and Sequent Systems](file:///c:/Users/charl/Lex-Naturalis/content/01-logic-and-foundations/01-metalogic-and-propositional-systems/02-deductive-systems.md) | `D1` | **authored** | `prose + lean4` | `Formal::Axiom`, `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.deductive-consequence`, `trait.boolean-heyting-lattice` | `logic.syntax-and-induction` |
| `logic.propositional-semantics-and-completeness` | Truth Valuations, Algebraic Semantics, and Propositional Completeness | `D2` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.initial-semantics`, `trait.boolean-heyting-lattice` | `logic.deductive-systems` |

- **`logic.syntax-and-induction`** (*T0–T4 Scope*): Metalanguage vs. object language, alphabets, freely generated inductive trees, unique readability (Polish & infix), structural induction/recursion, and initial algebra semantics up to Higher-Order Abstract Syntax (HOAS) and nominal binding.
- **`logic.deductive-systems`** (*T0–T4 Scope*): Consequence relations, Hilbert axiomatics, Gentzen Natural Deduction (NJ/NK), intuitionistic vs. classical principles, proof normalization, Curry-Howard proof terms, and substructural logics (linear, affine, relevant).
- **`logic.propositional-semantics-and-completeness`** (*T0–T4 Scope*): Boolean and Heyting valuations, Lindenbaum-Tarski quotient algebras, soundness and strong completeness, compactness, Kripke intuitionistic semantics, and proof-size / resolution lower bounds.

### Part 02 — First-Order Logic, Proof Theory & Model Theory (`02-first-order-proof-and-model-theory`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `logic.first-order-quantification-and-models` | First-Order Languages, Tarskian Structures, and Gödel Completeness | `D3` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.initial-semantics`, `trait.deductive-consequence` | `logic.propositional-semantics-and-completeness` |
| `logic.proof-theory-and-cut-elimination` | Structural Proof Theory, Sequent Calculus, and Cut Elimination | `D4` | planned | `prose + lean4` | `Formal::Theorem`, `Frontier::OpenProblem` | `trait.deductive-consequence`, `trait.inductive-algebra` | `logic.first-order-quantification-and-models` |
| `logic.model-theory-and-ultraproducts` | Model Theory: Compactness, Ultraproducts, and Stability | `D5` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.initial-semantics`, `trait.galois-adjunction` | `logic.first-order-quantification-and-models`, `logic.axiomatic-set-theory-and-forcing` |
| `logic.incompleteness-and-arithmetization` | Arithmetization of Syntax, Gödel Incompleteness, and Provability Logic | `D4` | planned | `prose + lean4` | `Formal::Axiom`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.inductive-algebra`, `trait.computational-reduction` | `logic.first-order-quantification-and-models` |

- **`logic.first-order-quantification-and-models`** (*T0–T4 Scope*): Signatures, variable binding, capture-avoiding substitution, Tarskian satisfaction, Henkin canonical model construction, Gödel Completeness Theorem, and expressive limits of first-order logic.
- **`logic.proof-theory-and-cut-elimination`** (*T0–T4 Scope*): Gentzen LK/LJ sequent calculi, Hauptsatz (cut elimination), subformula property, Craig interpolation, Beth definability, and ordinal proof-theoretic strength.
- **`logic.model-theory-and-ultraproducts`** (*T0–T4 Scope*): Compactness, Upward/Downward Löwenheim-Skolem, Łoś ultraproduct theorem, quantifier elimination, o-minimality, and Shelah classification/stability theory.
- **`logic.incompleteness-and-arithmetization`** (*T0–T4 Scope*): Peano and Robinson arithmetic, Gödel numbering, diagonal lemma, First and Second Incompleteness Theorems, Tarski undefinability of truth, Löb's theorem, and modal provability logic GL.

### Part 03 — Set Theory, Dependent Type Theory & Categorical Foundations (`03-sets-types-and-categories`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `logic.axiomatic-set-theory-and-forcing` | Axiomatic Set Theory (ZFC), Transfinite Ordinals, and Forcing | `D4` | planned | `prose + lean4` | `Formal::Axiom`, `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.inductive-algebra`, `trait.boolean-heyting-lattice` | `logic.first-order-quantification-and-models` |
| `logic.dependent-type-theory-and-hott` | Dependent Type Theory, Calculus of Constructions, and Univalence | `D2` | planned | `prose + lean4` | `Formal::Axiom`, `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.inductive-algebra`, `trait.deductive-consequence` | `logic.deductive-systems` |
| `logic.category-theory-foundations` | Category Theory, Adjunctions, Monads, and Topoi | `D5` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.galois-adjunction`, `trait.initial-semantics`, `trait.boolean-heyting-lattice` | `logic.axiomatic-set-theory-and-forcing`, `logic.dependent-type-theory-and-hott` |

- **`logic.axiomatic-set-theory-and-forcing`** (*T0–T4 Scope*): Russell's paradox, Zermelo-Fraenkel axioms, Axiom of Choice equivalences, ordinals, cardinals, cumulative hierarchy V, Gödel constructible universe L, Cohen forcing, independence of CH, and large cardinals.
- **`logic.dependent-type-theory-and-hott`** (*T0–T4 Scope*): Simple to polymorphic and dependent types (lambda cube), Martin-Löf Type Theory, inductive families, universes, Calculus of Inductive Constructions (Lean 4 kernel), identity types, and Homotopy Type Theory / Univalence.
- **`logic.category-theory-foundations`** (*T0–T4 Scope*): Categories, functors, natural transformations, Yoneda lemma, limits/colimits, adjoint functor theorems, monads, Cartesian closed categories, elementary topoi, and higher/infinity-categories.

## Stratum II: Pure Mathematics & Geometry (`02-mathematics-and-geometry`)

Constructs the core structural interfaces of algebra, geometry, topology, analysis, dynamical systems, and probability that serve as the universal typeclasses of science, computation, engineering, economics, and intelligence.

### Part 01 — Algebra, Representations & Number Theory (`01-algebra-and-number-theory`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `math.linear-and-multilinear-algebra` | Linear, Bilinear, and Multilinear Tensor Algebra | `D5` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem` | `trait.linear-operator-spectrum`, `trait.galois-adjunction` | `logic.axiomatic-set-theory-and-forcing` |
| `math.groups-and-representations` | Group Theory, Lie Algebras, and Representation Theory | `D6` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.group-symmetry`, `trait.linear-operator-spectrum` | `math.linear-and-multilinear-algebra`, `logic.category-theory-foundations` |
| `math.rings-modules-and-galois-theory` | Rings, Modules, Fields, and Galois Theory | `D7` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem` | `trait.galois-adjunction`, `trait.group-symmetry` | `math.groups-and-representations` |
| `math.commutative-and-homological-algebra` | Commutative Algebra, Chain Complexes, and Homological Algebra | `D8` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.galois-adjunction` | `math.rings-modules-and-galois-theory` |
| `math.number-theory-algebraic-and-analytic` | Number Theory: Elementary, Algebraic, Analytic, and Langlands Horizons | `D8` | planned | `prose + lean4` | `Formal::Theorem`, `Frontier::Conjecture`, `Frontier::OpenProblem` | `trait.group-symmetry` | `math.rings-modules-and-galois-theory`, `math.real-and-complex-analysis` |

- **`math.linear-and-multilinear-algebra`** (*T0–T4 Scope*): Vector spaces, duality, canonical forms (Jordan, rational, SVD), inner product spaces, spectral theorem in finite dimensions, tensor products, exterior and Clifford algebras.
- **`math.groups-and-representations`** (*T0–T4 Scope*): Group actions, Sylow theory, solvable/nilpotent groups, character theory, Schur's lemma, Maschke's theorem, Peter-Weyl intuition, and finite/Lie representation theory.
- **`math.rings-modules-and-galois-theory`** (*T0–T4 Scope*): PIDs, UFDs, structure theorem for finitely generated modules, field extensions, Fundamental Theorem of Galois Theory, solvability by radicals, and infinite Galois theory.
- **`math.commutative-and-homological-algebra`** (*T0–T4 Scope*): Localization, Noetherian/Artinian rings, primary decomposition, Hilbert Nullstellensatz, Krull dimension, abelian categories, derived functors (Ext, Tor), and spectral sequences.
- **`math.number-theory-algebraic-and-analytic`** (*T0–T4 Scope*): Congruences, quadratic reciprocity, Dedekind domains, class numbers, p-adics, Riemann zeta and L-functions, Prime Number Theorem, modular forms, and Langlands program overview.

### Part 02 — Topology & Geometry (`02-topology-and-geometry`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `math.euclidean-and-projective-geometry` | Axiomatic, Affine, Projective, and Non-Euclidean Geometries | `D7` | planned | `prose` | `Formal::Axiom`, `Formal::Theorem` | `trait.group-symmetry` | `math.linear-and-multilinear-algebra`, `math.groups-and-representations` |
| `math.point-set-topology` | Point-Set Topology, Metric Spaces, and Compactness | `D5` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem` | `trait.metric-topological-space`, `trait.boolean-heyting-lattice` | `logic.axiomatic-set-theory-and-forcing` |
| `math.algebraic-topology-homotopy-homology` | Algebraic Topology: Homotopy, Homology, and Cohomology | `D9` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.metric-topological-space`, `trait.galois-adjunction` | `math.point-set-topology`, `math.commutative-and-homological-algebra` |
| `math.smooth-manifolds-and-differential-geometry` | Smooth Manifolds, Vector Bundles, Differential Forms, and Lie Groups | `D7` | planned | `prose` | `Formal::Definition`, `Formal::Theorem` | `trait.group-symmetry`, `trait.metric-topological-space` | `math.point-set-topology`, `math.real-and-complex-analysis`, `math.linear-and-multilinear-algebra` |
| `math.riemannian-geometry` | Riemannian & Pseudo-Riemannian Geometry, Curvature, and Geodesics | `D8` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.riemannian-manifold`, `trait.variational-principle` | `math.smooth-manifolds-and-differential-geometry` |
| `math.symplectic-and-contact-geometry` | Symplectic Geometry, Contact Manifolds, and Moment Maps | `D8` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.symplectic-flow`, `trait.group-symmetry` | `math.smooth-manifolds-and-differential-geometry` |
| `math.algebraic-geometry-schemes-and-sheaves` | Algebraic Geometry: Varieties, Sheaves, Schemes, and Cohomology | `D10` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::Conjecture` | `trait.galois-adjunction`, `trait.metric-topological-space` | `math.commutative-and-homological-algebra`, `math.algebraic-topology-homotopy-homology` |

- **`math.euclidean-and-projective-geometry`** (*T0–T4 Scope*): Hilbert/Tarski axioms, affine and projective spaces, cross-ratio, conic duality, hyperbolic/elliptic geometries, and Klein's Erlangen Program.
- **`math.point-set-topology`** (*T0–T4 Scope*): Open sets, bases, filters/nets, separation axioms, Tychonoff compactness, completeness, Baire category theorem, Urysohn/Tietze theorems, and locale/frame duality.
- **`math.algebraic-topology-homotopy-homology`** (*T0–T4 Scope*): Fundamental group, covering spaces, singular/cellular homology, de Rham and singular cohomology, cup product, Poincaré duality, higher homotopy groups, and persistent homology.
- **`math.smooth-manifolds-and-differential-geometry`** (*T0–T4 Scope*): Charts, tangent/cotangent bundles, Frobenius integrability, exterior calculus, Stokes' theorem on manifolds, Lie groups and Lie group-algebra correspondence, principal bundles, and connections.
- **`math.riemannian-geometry`** (*T0–T4 Scope*): Metric tensors, Levi-Civita connection, geodesic flow, Riemann/Ricci/scalar curvature, Gauss-Bonnet, Jacobi fields, comparison theorems, and Ricci flow / geometrization.
- **`math.symplectic-and-contact-geometry`** (*T0–T4 Scope*): Symplectic forms, Darboux theorem, cotangent bundles, Hamiltonian vector fields, Poisson manifolds, Marsden-Weinstein symplectic reduction, Gromov non-squeezing, and Floer homology horizons.
- **`math.algebraic-geometry-schemes-and-sheaves`** (*T0–T4 Scope*): Affine/projective varieties, Zariski topology, sheaves, Grothendieck schemes, morphisms, sheaf cohomology, Riemann-Roch, Hodge theory, and Weil/motives vista.

### Part 03 — Analysis, Operator Theory & Dynamical Systems (`03-analysis-and-dynamical-systems`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `math.real-and-complex-analysis` | Real Analysis, Multivariable Calculus, and Complex Function Theory | `D6` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem` | `trait.metric-topological-space` | `math.point-set-topology`, `math.linear-and-multilinear-algebra` |
| `math.measure-and-integration` | Measure Theory, Lebesgue Integration, and Lp Spaces | `D7` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem` | `trait.measure-integration` | `math.real-and-complex-analysis` |
| `math.functional-analysis-and-operators` | Functional Analysis, Hilbert/Banach Spaces, and Spectral Theory | `D8` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.linear-operator-spectrum`, `trait.fixed-point-equilibrium`, `trait.metric-topological-space` | `math.measure-and-integration` |
| `math.harmonic-and-fourier-analysis` | Harmonic Analysis, Distributions, Wavelets, and Singular Integrals | `D9` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.linear-operator-spectrum`, `trait.group-symmetry` | `math.functional-analysis-and-operators`, `math.groups-and-representations` |
| `math.odes-ergodic-theory-and-chaos` | ODEs, Dynamical Systems, Ergodic Theory, and Bifurcations | `D8` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Frontier::OpenProblem` | `trait.fixed-point-equilibrium`, `trait.measure-integration` | `math.smooth-manifolds-and-differential-geometry`, `math.measure-and-integration` |
| `math.pde-and-calculus-of-variations` | Partial Differential Equations, Sobolev Spaces, and Calculus of Variations | `D10` | planned | `prose + compute` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.variational-principle`, `trait.linear-operator-spectrum` | `math.functional-analysis-and-operators`, `math.harmonic-and-fourier-analysis` |

- **`math.real-and-complex-analysis`** (*T0–T4 Scope*): Dedekind/Cauchy construction of R, differentiation, inverse/implicit function theorems, holomorphic functions, Cauchy integral formula, residue calculus, conformal mappings, and analytic continuation.
- **`math.measure-and-integration`** (*T0–T4 Scope*): Sigma-algebras, Carathéodory extension, Lebesgue measure, MCT/Fatou/DCT convergence theorems, product measures (Fubini-Tonelli), signed measures, Radon-Nikodym theorem, and Lp completeness/duality.
- **`math.functional-analysis-and-operators`** (*T0–T4 Scope*): Hahn-Banach, Baire consequences (Open Mapping, Closed Graph, Uniform Boundedness), weak/weak-* topologies, Banach/Schauder/Brouwer/Kakutani fixed-point theorems, compact/self-adjoint/unbounded spectral theory, and C*-algebras.
- **`math.harmonic-and-fourier-analysis`** (*T0–T4 Scope*): Fourier series and transforms on R^d and locally compact abelian groups, Plancherel theorem, Schwartz distributions, Calderón-Zygmund singular integrals, Littlewood-Paley theory, and restriction conjectures.
- **`math.odes-ergodic-theory-and-chaos`** (*T0–T4 Scope*): Picard-Lindelöf well-posedness, flows, Hartman-Grobman, stable/center manifolds, Poincaré-Bendixson, KAM theory, Lyapunov exponents, strange attractors, and Birkhoff/Kingman ergodic theorems.
- **`math.pde-and-calculus-of-variations`** (*T0–T4 Scope*): Elliptic, parabolic, and hyperbolic PDEs, Sobolev spaces, Lax-Milgram, weak solutions, elliptic regularity, Euler-Lagrange variational methods, direct method, viscosity solutions, and dispersive/nonlinear PDE frontiers.

### Part 04 — Measure Probability, Stochastics, Statistics & Information Geometry (`04-probability-stochastics-and-statistics`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `math.measure-theoretic-probability` | Measure-Theoretic Probability, Concentration, and Martingales | `D8` | planned | `prose + lean4` | `Formal::Axiom`, `Formal::Theorem` | `trait.measure-integration`, `trait.martingale-filtration` | `math.measure-and-integration` |
| `math.stochastic-processes-and-ito` | Continuous-Time Stochastic Processes, Brownian Motion, and Itô Calculus | `D9` | planned | `prose + compute` | `Formal::Definition`, `Formal::Theorem`, `Computational::Algorithm` | `trait.markov-kernel`, `trait.martingale-filtration` | `math.measure-theoretic-probability`, `math.functional-analysis-and-operators` |
| `math.mathematical-statistics-and-causality` | Mathematical Statistics, Asymptotic Decision Theory, and Causal Inference | `D9` | planned | `prose + compute` | `Formal::Theorem`, `Normative::Decision`, `Frontier::OpenProblem` | `trait.measure-integration`, `trait.causal-structural-graph` | `math.measure-theoretic-probability` |
| `math.information-geometry` | Information Geometry: Statistical Manifolds, Fisher Metric, and Dual Connections | `D11` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.riemannian-manifold`, `trait.information-divergence`, `trait.legendre-fenchel-duality` | `math.riemannian-geometry`, `math.mathematical-statistics-and-causality`, `comp.shannon-information-theory` |

- **`math.measure-theoretic-probability`** (*T0–T4 Scope*): Kolmogorov axioms, conditional expectation as L2 projection/Radon-Nikodym, LLN, CLT, Berry-Esseen, sub-Gaussian concentration, discrete-time martingales, optional stopping, and large deviations (Cramér/Sanov).
- **`math.stochastic-processes-and-ito`** (*T0–T4 Scope*): Markov chains and continuous-time semigroups, Wiener construction, quadratic variation, Itô vs. Stratonovich integration, Itô's lemma, Girsanov theorem, SDEs, Kolmogorov forward/backward equations, and rough paths.
- **`math.mathematical-statistics-and-causality`** (*T0–T4 Scope*): Sufficiency, exponential families, Cramér-Rao/Le Cam minimax lower bounds, MLE/Bayesian asymptotics (Bernstein-von Mises), high-dimensional inference, potential outcomes, and Pearl structural causal models / do-calculus.
- **`math.information-geometry`** (*T0–T4 Scope*): Statistical manifolds, Fisher-Rao metric, Chentsov invariance theorem, Amari alpha-connections, dually flat Bregman geometry, generalized Pythagorean theorem, and quantum information geometry.

## Stratum III: Computation & Information (`03-computation-and-information`)

Formalizes what can be computed, communicated, verified, and optimized under bounded physical and abstract resources—bridging pure logical syntax with algorithms, complexity barriers, entropy, and cryptographic security.

### Part 01 — Computability & Computational Complexity (`01-computability-and-complexity`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `comp.computability-and-turing` | Automata, Turing Machines, Lambda Calculus, and Undecidability | `D5` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem`, `Computational::Complexity` | `trait.computational-reduction`, `trait.inductive-algebra` | `logic.incompleteness-and-arithmetization`, `logic.dependent-type-theory-and-hott` |
| `comp.complexity-classes-and-reductions` | Computational Complexity: Time, Space, Hierarchy, and Completeness | `D9` | planned | `prose` | `Formal::Theorem`, `Computational::Complexity`, `Frontier::Conjecture` | `trait.computational-reduction` | `comp.computability-and-turing`, `math.measure-theoretic-probability` |
| `comp.circuit-communication-and-proof-complexity` | Circuit Complexity, Communication Complexity, and Proof Complexity | `D10` | planned | `prose` | `Formal::Theorem`, `Computational::Complexity`, `Frontier::OpenProblem` | `trait.computational-reduction`, `trait.boolean-heyting-lattice` | `comp.complexity-classes-and-reductions` |
| `comp.quantum-computation-and-complexity` | Quantum Computation, Quantum Algorithms, and BQP/QMA Complexity | `D10` | planned | `prose` | `Formal::Theorem`, `Computational::Algorithm`, `Computational::Complexity`, `Frontier::OpenProblem` | `trait.linear-operator-spectrum`, `trait.computational-reduction` | `comp.complexity-classes-and-reductions`, `math.functional-analysis-and-operators` |

- **`comp.computability-and-turing`** (*T0–T4 Scope*): Chomsky hierarchy, finite/pushdown automata, Turing machines, untyped lambda calculus, Church-Turing thesis, halting problem, Rice's theorem, Turing degrees, and oracle relativization.
- **`comp.complexity-classes-and-reductions`** (*T0–T4 Scope*): Time/space hierarchy theorems, P, NP, coNP, Cook-Levin, PSPACE, polynomial hierarchy, BPP/derandomization, PCP theorem, inapproximability, TFNP/PPAD, and P vs. NP barriers (relativization, natural proofs, algebrization).
- **`comp.circuit-communication-and-proof-complexity`** (*T0–T4 Scope*): AC0/TC0/NC/P-poly lower bounds, Razborov-Smolensky, Yao communication model, discrepancy/rank/information complexity, resolution/Frege/SOS proof complexity, and meta-complexity.
- **`comp.quantum-computation-and-complexity`** (*T0–T4 Scope*): Qubits, unitary circuits, quantum channels, Deutsch-Jozsa, Shor factoring, Grover optimality, Hamiltonian simulation, quantum error correction, stabilizer codes, BQP, QMA, and MIP* = RE overview.

### Part 02 — Algorithms, Optimization & Programming Languages (`02-algorithms-optimization-and-languages`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `comp.discrete-algorithms-and-combinatorics` | Combinatorics, Graph Theory, and Discrete Algorithm Design | `D10` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Computational::Complexity` | `trait.inductive-algebra`, `trait.computational-reduction` | `comp.complexity-classes-and-reductions`, `math.linear-and-multilinear-algebra` |
| `comp.convex-and-continuous-optimization` | Convex Analysis, Duality, and Continuous Optimization Algorithms | `D9` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Computational::Complexity` | `trait.legendre-fenchel-duality`, `trait.variational-principle`, `trait.feedback-lyapunov-stability` | `math.functional-analysis-and-operators`, `math.linear-and-multilinear-algebra` |
| `comp.randomized-and-distributed-algorithms` | Randomized, Streaming, and Consensus/Distributed Algorithms | `D11` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Engineering::Tradeoff` | `trait.martingale-filtration`, `trait.markov-kernel` | `comp.discrete-algorithms-and-combinatorics`, `math.measure-theoretic-probability` |
| `comp.programming-languages-and-verification` | Programming Language Semantics, Type Systems, and Formal Verification | `D6` | planned | `prose + lean4` | `Formal::Definition`, `Formal::Theorem`, `Computational::Algorithm` | `trait.initial-semantics`, `trait.deductive-consequence`, `trait.galois-adjunction` | `logic.dependent-type-theory-and-hott`, `logic.category-theory-foundations`, `comp.computability-and-turing` |

- **`comp.discrete-algorithms-and-combinatorics`** (*T0–T4 Scope*): Enumerative/extremal combinatorics, matroids, dynamic programming, network flows/min-cut duality, matchings, spectral graph algorithms, and parameterized/approximation algorithms.
- **`comp.convex-and-continuous-optimization`** (*T0–T4 Scope*): Convex sets/functions, subgradients, Legendre-Fenchel conjugacy, Slater & KKT duality, conic/SDP programming, Nesterov accelerated first-order methods, interior-point methods, mirror descent, and non-convex saddle-escape.
- **`comp.randomized-and-distributed-algorithms`** (*T0–T4 Scope*): Hashing, sketching, streaming lower bounds, Markov chain Monte Carlo mixing, FLP impossibility, Paxos/Raft/Byzantine consensus, logical clocks, and distributed graph bounds.
- **`comp.programming-languages-and-verification`** (*T0–T4 Scope*): Small/big-step operational semantics, Scott domain denotational semantics, progress & preservation, linear/effect/refinement types, Hoare & separation logic, abstract interpretation, and LTL/CTL model checking.

### Part 03 — Information Theory, Coding & Cryptography (`03-information-coding-and-cryptography`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `comp.shannon-information-theory` | Shannon Information Theory: Entropy, Mutual Information, and Capacity | `D10` | planned | `prose + compute` | `Formal::Definition`, `Formal::Theorem`, `Engineering::Tradeoff` | `trait.information-divergence`, `trait.measure-integration` | `math.measure-theoretic-probability`, `comp.convex-and-continuous-optimization` |
| `comp.coding-theory-and-rate-distortion` | Error-Correcting Codes, Rate-Distortion, and Modern Capacity-Achieving Codes | `D11` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Engineering::Tradeoff` | `trait.information-divergence`, `trait.legendre-fenchel-duality` | `comp.shannon-information-theory`, `math.rings-modules-and-galois-theory` |
| `comp.kolmogorov-and-algorithmic-information` | Kolmogorov Complexity, Algorithmic Randomness, and Minimum Description Length | `D11` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.information-divergence`, `trait.computational-reduction` | `comp.computability-and-turing`, `comp.shannon-information-theory` |
| `comp.cryptography-and-zero-knowledge` | Modern Cryptography, Lattice Hardness, and Zero-Knowledge Proofs | `D11` | planned | `prose` | `Formal::Definition`, `Formal::Theorem`, `Computational::Complexity`, `Frontier::OpenProblem` | `trait.computational-reduction`, `trait.group-symmetry` | `comp.complexity-classes-and-reductions`, `comp.shannon-information-theory`, `math.number-theory-algebraic-and-analytic` |

- **`comp.shannon-information-theory`** (*T0–T4 Scope*): Entropy, KL divergence, mutual information, Fano and data-processing inequalities, Asymptotic Equipartition Property, noisy-channel coding theorem, Gaussian water-filling, and network information theory.
- **`comp.coding-theory-and-rate-distortion`** (*T0–T4 Scope*): Hamming/Singleton/Gilbert-Varshamov bounds, Reed-Solomon algebraic codes, LDPC belief propagation, Arikan polar codes, and lossy rate-distortion variational bounds.
- **`comp.kolmogorov-and-algorithmic-information`** (*T0–T4 Scope*): Invariance theorem, uncomputability of K(x), Martin-Löf randomness, Solomonoff universal induction, Levin search, and MDL statistical inference.
- **`comp.cryptography-and-zero-knowledge`** (*T0–T4 Scope*): One-way functions, pseudorandomness, semantic security, signatures, LWE/post-quantum lattice cryptography, fully homomorphic encryption, MPC, and interactive/SNARK zero-knowledge proof systems.

## Stratum IV: Physical & Natural Sciences (`04-natural-sciences`)

Models the empirical universe—from classical action principles, continuum fields, relativity, quantum theory, and statistical mechanics to chemistry, evolutionary biology, neuroscience, and planetary dynamics—with explicit symmetries and breakdown regimes.

### Part 01 — Classical, Continuum & Electrodynamic Physics (`01-classical-continuum-and-electrodynamics`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `sci.analytical-mechanics-lagrangian-hamiltonian` | Analytical Mechanics: Action Principles, Noether Symmetries, and Hamiltonian Flows | `D10` | planned | `prose + compute` | `Empirical::Law`, `Formal::Theorem` | `trait.variational-principle`, `trait.symplectic-flow`, `trait.legendre-fenchel-duality`, `trait.group-symmetry` | `math.symplectic-and-contact-geometry`, `math.odes-ergodic-theory-and-chaos`, `comp.convex-and-continuous-optimization` |
| `sci.continuum-mechanics-and-elasticity` | Continuum Mechanics, Tensor Elasticity, and Material Constitutive Laws | `D11` | planned | `prose + compute` | `Empirical::Law`, `Empirical::Model` | `trait.variational-principle`, `trait.riemannian-manifold`, `trait.group-symmetry` | `sci.analytical-mechanics-lagrangian-hamiltonian`, `math.pde-and-calculus-of-variations` |
| `sci.fluid-dynamics-and-turbulence` | Fluid Dynamics: Euler, Navier-Stokes, Compressible Flows, and Turbulence | `D12` | planned | `prose + compute` | `Empirical::Law`, `Empirical::Model`, `Frontier::OpenProblem` | `trait.group-symmetry`, `trait.variational-principle` | `sci.continuum-mechanics-and-elasticity` |
| `sci.classical-electrodynamics-and-gauge` | Classical Electrodynamics, Differential Forms, Radiation, and Gauge Structure | `D11` | planned | `prose` | `Empirical::Law`, `Formal::Theorem` | `trait.variational-principle`, `trait.group-symmetry` | `sci.analytical-mechanics-lagrangian-hamiltonian`, `math.pde-and-calculus-of-variations` |

- **`sci.analytical-mechanics-lagrangian-hamiltonian`** (*T0–T4 Scope*): Galilean invariance, d'Alembert and Hamilton stationary action, Euler-Lagrange equations, Noether's theorem, Legendre transform to phase space, Hamilton-Jacobi equation, canonical transformations, and KAM integrability breakdown.
- **`sci.continuum-mechanics-and-elasticity`** (*T0–T4 Scope*): Lagrangian vs. Eulerian kinematics, deformation gradient, Cauchy/Piola-Kirchhoff stress tensors, frame indifference, hyperelastic stored-energy functionals, plasticity, fracture, and breakdown at atomic lattice scales.
- **`sci.fluid-dynamics-and-turbulence`** (*T0–T4 Scope*): Conservation of mass/momentum/energy, Euler & Navier-Stokes equations, vorticity/Kelvin circulation, boundary layers, shock waves, magnetohydrodynamics, Kolmogorov K41 cascade, and Navier-Stokes regularity open problem.
- **`sci.classical-electrodynamics-and-gauge`** (*T0–T4 Scope*): Maxwell equations in vector and exterior-form U(1) bundle formulation, Green's functions, multipole radiation, waveguides, covariant electromagnetic field tensor, radiation reaction, and classical self-energy breakdown.

### Part 02 — Relativity, Gravitation & Cosmology (`02-relativity-gravitation-and-cosmology`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `sci.special-relativity-and-minkowski-spacetime` | Special Relativity, Minkowski Geometry, and Poincaré Invariance | `D12` | planned | `prose` | `Empirical::Law`, `Formal::Theorem` | `trait.group-symmetry`, `trait.riemannian-manifold` | `sci.classical-electrodynamics-and-gauge`, `math.riemannian-geometry` |
| `sci.general-relativity-and-gravitation` | General Relativity: Einstein Field Equations, Black Holes, and Gravitational Waves | `D13` | planned | `prose` | `Empirical::Law`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.riemannian-manifold`, `trait.variational-principle`, `trait.group-symmetry` | `sci.special-relativity-and-minkowski-spacetime` |
| `sci.cosmology-and-astrophysical-dynamics` | Relativistic Cosmology, Early-Universe Physics, and Structure Formation | `D14` | planned | `prose + compute` | `Empirical::Model`, `Frontier::OpenProblem` | `trait.riemannian-manifold` | `sci.general-relativity-and-gravitation`, `sci.thermodynamics-and-equilibrium-stat-mech` |

- **`sci.special-relativity-and-minkowski-spacetime`** (*T0–T4 Scope*): Einstein postulates, Minkowski metric, causal cones, Lorentz and Poincaré groups, spinor representations, relativistic kinematics, and stress-energy conservation.
- **`sci.general-relativity-and-gravitation`** (*T0–T4 Scope*): Equivalence principle, Einstein-Hilbert action, ADM 3+1 Hamiltonian formulation, Schwarzschild/Kerr solutions, Penrose-Hawking singularity theorems, gravitational waves, cosmic censorship, and Planck-scale breakdown.
- **`sci.cosmology-and-astrophysical-dynamics`** (*T0–T4 Scope*): FLRW metrics, Friedmann dynamics, thermal history, nucleosynthesis, CMB perturbations, inflation, Lambda-CDM parameters, dark matter/energy phenomenology, and Hubble tension.

### Part 03 — Quantum Mechanics, Statistical Physics & Quantum Fields (`03-quantum-and-statistical-physics`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `sci.quantum-mechanics-hilbert-and-path-integrals` | Quantum Mechanics: Hilbert-Space Operators, Path Integrals, and Entanglement | `D11` | planned | `prose` | `Empirical::Law`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.linear-operator-spectrum`, `trait.group-symmetry`, `trait.symplectic-flow` | `sci.analytical-mechanics-lagrangian-hamiltonian`, `math.functional-analysis-and-operators`, `comp.quantum-computation-and-complexity` |
| `sci.thermodynamics-and-equilibrium-stat-mech` | Thermodynamics, Legendre Potentials, and Equilibrium Statistical Mechanics | `D12` | planned | `prose + compute` | `Empirical::Law`, `Empirical::Model`, `Formal::Theorem` | `trait.legendre-fenchel-duality`, `trait.information-divergence`, `trait.measure-integration` | `sci.quantum-mechanics-hilbert-and-path-integrals`, `comp.shannon-information-theory` |
| `sci.non-equilibrium-stat-mech-and-renormalization` | Non-Equilibrium Statistical Mechanics, Kinetic Theory, and Renormalization Group | `D13` | planned | `prose + compute` | `Empirical::Model`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.markov-kernel`, `trait.information-divergence`, `trait.feedback-lyapunov-stability` | `sci.thermodynamics-and-equilibrium-stat-mech`, `math.stochastic-processes-and-ito` |
| `sci.quantum-field-theory-and-standard-model` | Quantum Field Theory, Non-Abelian Gauge Theories, and Standard Model Structure | `D14` | planned | `prose` | `Empirical::Law`, `Empirical::Model`, `Frontier::OpenProblem` | `trait.group-symmetry`, `trait.variational-principle`, `trait.linear-operator-spectrum` | `sci.special-relativity-and-minkowski-spacetime`, `sci.non-equilibrium-stat-mech-and-renormalization` |

- **`sci.quantum-mechanics-hilbert-and-path-integrals`** (*T0–T4 Scope*): Dirac-von Neumann axioms, self-adjoint observables, Stone's theorem, canonical commutation, WKB/semiclassical limit, Feynman path integral, angular momentum/spin, Bell inequalities, Lindblad open dynamics, and measurement problem.
- **`sci.thermodynamics-and-equilibrium-stat-mech`** (*T0–T4 Scope*): Carathéodory axiomatic thermodynamics, Legendre transformations (U, F, H, G), Maxwell relations, microcanonical/canonical/grand-canonical ensembles, Jaynes MaxEnt, quantum Bose/Fermi gases, Ising models, and Landau phase transitions.
- **`sci.non-equilibrium-stat-mech-and-renormalization`** (*T0–T4 Scope*): Boltzmann transport and H-theorem, Langevin/Fokker-Planck equations, fluctuation-dissipation, Jarzynski & Crooks fluctuation theorems, Kadanoff/Wilson renormalization group, critical exponents, and conformal invariance.
- **`sci.quantum-field-theory-and-standard-model`** (*T0–T4 Scope*): Wightman/Osterwalder-Schrader axioms vs. effective field theory, canonical & functional quantization, Feynman perturbation, renormalization & beta functions, Yang-Mills SU(3)xSU(2)xU(1), Higgs mechanism, anomalies, and Yang-Mills mass gap open problem.

### Part 04 — Chemistry, Biophysics, Evolution, Neuroscience & Earth Systems (`04-chemical-biological-and-earth-systems`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `sci.quantum-chemistry-and-reaction-kinetics` | Electronic Structure, Molecular Thermodynamics, and Chemical Reaction Networks | `D13` | planned | `prose + compute` | `Empirical::Model`, `Computational::Algorithm` | `trait.variational-principle`, `trait.markov-kernel` | `sci.thermodynamics-and-equilibrium-stat-mech` |
| `sci.biophysics-and-molecular-systems` | Molecular Biophysics, Cellular Energetics, and Systems Biology | `D14` | planned | `prose + compute` | `Empirical::Model`, `Engineering::Tradeoff` | `trait.information-divergence`, `trait.markov-kernel`, `trait.feedback-lyapunov-stability` | `sci.non-equilibrium-stat-mech-and-renormalization`, `sci.quantum-chemistry-and-reaction-kinetics` |
| `sci.evolutionary-dynamics-and-population-genetics` | Population Genetics, Stochastic Coalescence, and Mathematical Evolution | `D15` | planned | `prose + compute` | `Empirical::Model`, `Formal::Theorem` | `trait.markov-kernel`, `trait.fixed-point-equilibrium`, `trait.information-divergence` | `math.stochastic-processes-and-ito`, `sci.biophysics-and-molecular-systems` |
| `sci.computational-neuroscience-and-earth-climate` | Biophysical Neural Dynamics and Planetary/Climate Dynamical Systems | `D15` | planned | `prose + compute` | `Empirical::Model`, `Frontier::OpenProblem` | `trait.feedback-lyapunov-stability`, `trait.information-divergence` | `sci.fluid-dynamics-and-turbulence`, `sci.biophysics-and-molecular-systems`, `math.odes-ergodic-theory-and-chaos` |

- **`sci.quantum-chemistry-and-reaction-kinetics`** (*T0–T4 Scope*): Born-Oppenheimer approximation, Hartree-Fock, Hohenberg-Kohn DFT, transition-state theory, Chemical Master Equation, mass-action deficiency theory (Feinberg), and oscillatory/autocatalytic networks.
- **`sci.biophysics-and-molecular-systems`** (*T0–T4 Scope*): Low-Reynolds cellular physics, polymer mechanics, conformational energy landscapes, molecular motors, kinetic proofreading thermodynamic-error bounds, gene regulatory dynamics, and morphogenesis.
- **`sci.evolutionary-dynamics-and-population-genetics`** (*T0–T4 Scope*): Wright-Fisher and Moran processes, Kimura diffusion approximation, Kingman coalescent, Price equation, Fisher Fundamental Theorem, quasispecies error thresholds, and adaptive landscapes.
- **`sci.computational-neuroscience-and-earth-climate`** (*T0–T4 Scope*): Hodgkin-Huxley membrane excitability, neural population mean-field dynamics, efficient sensory coding; geophysical rotating Navier-Stokes, radiative-convective balance, climate bifurcation tipping points, and predictability horizons.

## Stratum V: Engineering & Control Systems (`05-engineering-and-control`)

Synthesizes mathematical dynamics, information bounds, and physical conservation laws into stable, robust, optimal, and physically realizable feedback, communication, energy, structural, robotic, and cyber-physical architectures.

### Part 01 — Signals, Stability & Optimal/Robust Control (`01-signals-dynamics-and-control`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `eng.signals-systems-and-spectral-design` | Signals, Linear Systems, Sampling Theory, and Spectral Processing | `D11` | planned | `prose + compute` | `Formal::Theorem`, `Engineering::SystemSpec`, `Engineering::Tradeoff` | `trait.linear-operator-spectrum` | `math.harmonic-and-fourier-analysis`, `comp.shannon-information-theory` |
| `eng.state-space-and-lyapunov-stability` | Linear & Nonlinear State-Space Systems, Controllability, and Lyapunov Stability | `D12` | planned | `prose + compute` | `Formal::Theorem`, `Engineering::SystemSpec`, `Engineering::Tradeoff` | `trait.feedback-lyapunov-stability`, `trait.linear-operator-spectrum` | `eng.signals-systems-and-spectral-design`, `math.odes-ergodic-theory-and-chaos` |
| `eng.optimal-control-pontryagin-and-hjb` | Optimal Control: LQR, Pontryagin Maximum Principle, and Hamilton-Jacobi-Bellman | `D13` | planned | `prose + compute` | `Formal::Theorem`, `Engineering::SystemSpec`, `Computational::Algorithm` | `trait.variational-principle`, `trait.symplectic-flow`, `trait.legendre-fenchel-duality` | `eng.state-space-and-lyapunov-stability`, `sci.analytical-mechanics-lagrangian-hamiltonian`, `comp.convex-and-continuous-optimization` |
| `eng.robust-adaptive-and-stochastic-control` | Robust H-Infinity Control, Stochastic LQG, and Adaptive System Synthesis | `D14` | planned | `prose + compute` | `Formal::Theorem`, `Engineering::SystemSpec`, `Engineering::Tradeoff` | `trait.feedback-lyapunov-stability`, `trait.markov-kernel` | `eng.optimal-control-pontryagin-and-hjb`, `math.stochastic-processes-and-ito` |

- **`eng.signals-systems-and-spectral-design`** (*T0–T4 Scope*): Continuous/discrete convolution, Laplace and Z transforms, Nyquist-Shannon sampling, uncertainty principles, filter synthesis, multirate wavelets, and compressed sensing recovery.
- **`eng.state-space-and-lyapunov-stability`** (*T0–T4 Scope*): Kalman controllability/observability decomposition, pole placement, Bode sensitivity waterbed integral, Lyapunov direct/indirect methods, LaSalle invariance, passivity/dissipativity, input-to-state stability, and control barrier functions.
- **`eng.optimal-control-pontryagin-and-hjb`** (*T0–T4 Scope*): Dynamic programming principle, HJB PDE and viscosity solutions, Riccati LQR synthesis, Pontryagin symplectic costate equations, bang-bang/singular arcs, and receding-horizon Model Predictive Control (MPC).
- **`eng.robust-adaptive-and-stochastic-control`** (*T0–T4 Scope*): Small-gain theorem, H2/H-infinity norm minimization, structured singular value mu, LQG separation principle and LQG robustness failure (Doyle), stochastic HJB, adaptive Lyapunov control, and online regret-optimal control.

### Part 02 — Filtering, System Identification & Communication Networks (`02-estimation-identification-and-communications`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `eng.kalman-nonlinear-filtering-and-identification` | State Estimation, Kalman/Particle Filtering, and System Identification | `D13` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Engineering::SystemSpec` | `trait.markov-kernel`, `trait.martingale-filtration`, `trait.legendre-fenchel-duality` | `eng.state-space-and-lyapunov-stability`, `math.mathematical-statistics-and-causality`, `math.stochastic-processes-and-ito` |
| `eng.communication-systems-and-network-engineering` | Wireless/Optical Physical Layer, Queuing Theory, and Network Control | `D12` | planned | `prose + compute` | `Engineering::SystemSpec`, `Engineering::Tradeoff` | `trait.information-divergence`, `trait.markov-kernel`, `trait.legendre-fenchel-duality` | `comp.coding-theory-and-rate-distortion`, `eng.signals-systems-and-spectral-design` |

- **`eng.kalman-nonlinear-filtering-and-identification`** (*T0–T4 Scope*): Kalman-Bucy filter & control-estimation duality, Kushner-Stratonovich/Zakai nonlinear filtering SPDEs, EKF/UKF, sequential Monte Carlo particle filters, persistent excitation, and subspace/non-asymptotic system identification.
- **`eng.communication-systems-and-network-engineering`** (*T0–T4 Scope*): Modulation, MIMO fading channels, queuing Markov networks (Jackson, Little, Kingman), max-weight backpressure routing, and Kelly primal-dual congestion control.

### Part 03 — Physical Engineering, Robotics & Cyber-Physical Verification (`03-physical-robotic-and-cyber-physical-systems`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `eng.electrical-and-semiconductor-systems` | Circuit Network Topology, Electromagnetics, and Semiconductor Device Physics | `D13` | planned | `prose` | `Empirical::Model`, `Engineering::SystemSpec`, `Engineering::Tradeoff` | `trait.variational-principle`, `trait.feedback-lyapunov-stability` | `sci.classical-electrodynamics-and-gauge`, `sci.thermodynamics-and-equilibrium-stat-mech`, `eng.signals-systems-and-spectral-design` |
| `eng.thermo-fluid-energy-and-structural-design` | Structural Optimization, Finite Elements, and Energy Conversion Engineering | `D13` | planned | `prose + compute` | `Engineering::SystemSpec`, `Engineering::Tradeoff`, `Computational::Algorithm` | `trait.variational-principle`, `trait.legendre-fenchel-duality` | `sci.continuum-mechanics-and-elasticity`, `sci.fluid-dynamics-and-turbulence`, `sci.thermodynamics-and-equilibrium-stat-mech` |
| `eng.robotics-kinematics-dynamics-and-planning` | Robotics: SE(3) Lie Kinematics, Multi-Body Contact Dynamics, and Motion Planning | `D14` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Engineering::SystemSpec` | `trait.group-symmetry`, `trait.symplectic-flow`, `trait.riemannian-manifold` | `eng.optimal-control-pontryagin-and-hjb`, `eng.kalman-nonlinear-filtering-and-identification` |
| `eng.cyber-physical-and-fault-tolerant-systems` | Hybrid Cyber-Physical Systems, Formal Safety Synthesis, and Fault Tolerance | `D15` | planned | `prose + lean4` | `Formal::Theorem`, `Engineering::SystemSpec` | `trait.deductive-consequence`, `trait.feedback-lyapunov-stability` | `comp.programming-languages-and-verification`, `comp.randomized-and-distributed-algorithms`, `eng.robust-adaptive-and-stochastic-control` |

- **`eng.electrical-and-semiconductor-systems`** (*T0–T4 Scope*): Tellegen's graph-theoretic power theorem, port-Hamiltonian physical networks, transmission lines, solid-state band structure, drift-diffusion/quantum transport, CMOS energy-delay scaling, and Landauer thermodynamic computing bounds.
- **`eng.thermo-fluid-energy-and-structural-design`** (*T0–T4 Scope*): Galerkin Finite Element Method (Céa's lemma), structural buckling and topology optimization, exergy destruction analysis, heat/mass transfer correlations, turbomachinery, and electrochemical energy systems.
- **`eng.robotics-kinematics-dynamics-and-planning`** (*T0–T4 Scope*): Product-of-exponentials screw kinematics on SE(3), Newton-Euler/Lagrangian Featherstone O(n) algorithms, hybrid contact/complementarity dynamics, SLAM factor graphs, and sampling/trajectory optimization planning.
- **`eng.cyber-physical-and-fault-tolerant-systems`** (*T0–T4 Scope*): Hybrid automata, differential dynamic logic, reachability & barrier-certificate synthesis, temporal-logic reactive synthesis, real-time scheduling, and Byzantine/physical fault resilience.

## Stratum VI: Decision, Game Theory, Economics & Human Systems (`06-economics-and-game-theory`)

Formalizes rational and bounded agency, strategic interaction, incentive-compatible institutions, markets, macroeconomic dynamics, financial pricing, social networks, and formal human language—with explicit agent and institutional type signatures.

### Part 01 — Decision Theory & Game Theory (`01-decision-and-game-theory`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `econ.axiomatic-utility-and-decision-theory` | Preference Orders, Expected Utility, Subjective Probability, and Bounded Choice | `D10` | planned | `prose + lean4` | `Normative::Decision`, `Formal::Theorem` | `trait.boolean-heyting-lattice`, `trait.legendre-fenchel-duality` | `math.measure-theoretic-probability`, `comp.convex-and-continuous-optimization` |
| `econ.non-cooperative-and-dynamic-games` | Strategic & Extensive-Form Games, Nash Equilibrium, and Sequential Refinements | `D11` | planned | `prose + lean4 + compute` | `Normative::Equilibrium`, `Formal::Theorem`, `Computational::Complexity` | `trait.fixed-point-equilibrium`, `trait.computational-reduction` | `econ.axiomatic-utility-and-decision-theory`, `math.functional-analysis-and-operators`, `comp.complexity-classes-and-reductions` |
| `econ.bayesian-repeated-and-epistemic-games` | Incomplete Information, Repeated Games, Folk Theorems, and Epistemic Foundations | `D12` | planned | `prose` | `Normative::Equilibrium`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.initial-semantics`, `trait.martingale-filtration`, `trait.fixed-point-equilibrium` | `econ.non-cooperative-and-dynamic-games`, `logic.propositional-semantics-and-completeness` |
| `econ.cooperative-evolutionary-and-mean-field-games` | Cooperative Coalitions, Evolutionary Game Dynamics, and Mean-Field Games | `D16` | planned | `prose + compute` | `Normative::Equilibrium`, `Formal::Theorem`, `Empirical::Model` | `trait.fixed-point-equilibrium`, `trait.feedback-lyapunov-stability`, `trait.variational-principle` | `econ.non-cooperative-and-dynamic-games`, `sci.evolutionary-dynamics-and-population-genetics`, `eng.optimal-control-pontryagin-and-hjb` |

- **`econ.axiomatic-utility-and-decision-theory`** (*T0–T4 Scope*): Debreu ordinal representation, von Neumann-Morgenstern expected utility, Savage subjective probability, Anscombe-Aumann, Allais/Ellsberg ambiguity (maxmin expected utility), prospect theory, and rational inattention.
- **`econ.non-cooperative-and-dynamic-games`** (*T0–T4 Scope*): Minimax duality (LP), Nash existence via Kakutani, PPAD-completeness of Nash computation, backward induction, subgame perfection, sequential/perfect-Bayesian refinements, and correlated equilibrium.
- **`econ.bayesian-repeated-and-epistemic-games`** (*T0–T4 Scope*): Harsanyi universal type spaces, Bayesian Nash equilibrium, infinitely repeated games, Abreu-Pearce-Stacchetti dynamic programming, Folk theorems under imperfect monitoring, Aumann common knowledge ('no agreeing to disagree'), and epistemic conditions for Nash.
- **`econ.cooperative-evolutionary-and-mean-field-games`** (*T0–T4 Scope*): Core, Shapley value axiomatization, Nash bargaining, replicator and adaptive learning dynamics, ESS, potential/supermodular games, and Lasry-Lions coupled HJB/Fokker-Planck Mean-Field Games.

### Part 02 — Social Choice, Mechanism Design & Information Design (`02-social-choice-and-mechanism-design`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `econ.social-choice-and-impossibility-theorems` | Social Choice Theory: Arrow, Gibbard-Satterthwaite, and Judgment Aggregation | `D11` | planned | `prose + lean4` | `Normative::Mechanism`, `Formal::Theorem` | `trait.boolean-heyting-lattice`, `trait.deductive-consequence` | `econ.axiomatic-utility-and-decision-theory`, `logic.first-order-quantification-and-models` |
| `econ.mechanism-design-auctions-and-contracts` | Mechanism Design, Auctions, Matching, and Principal-Agent Contract Theory | `D13` | planned | `prose + lean4 + compute` | `Normative::Mechanism`, `Formal::Theorem`, `Computational::Algorithm` | `trait.legendre-fenchel-duality`, `trait.fixed-point-equilibrium` | `econ.bayesian-repeated-and-epistemic-games`, `econ.social-choice-and-impossibility-theorems` |
| `econ.information-design-and-persuasion` | Bayesian Persuasion, Information Design, and Strategic Communication | `D14` | planned | `prose` | `Normative::Mechanism`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.martingale-filtration`, `trait.information-divergence`, `trait.legendre-fenchel-duality` | `econ.mechanism-design-auctions-and-contracts`, `comp.shannon-information-theory` |

- **`econ.social-choice-and-impossibility-theorems`** (*T0–T4 Scope*): Preference aggregation, Condorcet paradoxes, Arrow's Impossibility Theorem (ultrafilter & pivotal proofs), Gibbard-Satterthwaite manipulation theorem, Sen's liberal paradox, single-peaked median-voter escapes, and computational social choice.
- **`econ.mechanism-design-auctions-and-contracts`** (*T0–T4 Scope*): Revelation principle, VCG truthfulness & Green-Laffont uniqueness, Myerson optimal auctions, Myerson-Satterthwaite bilateral-trade impossibility, Gale-Shapley stable matching, moral hazard, adverse selection, and dynamic contracts.
- **`econ.information-design-and-persuasion`** (*T0–T4 Scope*): Crawford-Sobel cheap talk, Kamenica-Gentzkow concavification, Blackwell sufficiency ordering, multi-receiver Bayes correlated equilibria, and dynamic information disclosure.

### Part 03 — Microeconomics, Macroeconomics, Econometrics & Mathematical Finance (`03-micro-macro-econometrics-and-finance`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `econ.microeconomic-duality-and-general-equilibrium` | Consumer/Producer Convex Duality, Arrow-Debreu General Equilibrium, and Welfare | `D12` | planned | `prose + compute` | `Normative::Equilibrium`, `Formal::Theorem` | `trait.legendre-fenchel-duality`, `trait.fixed-point-equilibrium` | `econ.axiomatic-utility-and-decision-theory`, `econ.non-cooperative-and-dynamic-games` |
| `econ.industrial-organization-and-market-design` | Industrial Organization, Imperfect Competition, Platforms, and Market Microstructure | `D14` | planned | `prose` | `Normative::Equilibrium`, `Empirical::Model` | `trait.fixed-point-equilibrium` | `econ.microeconomic-duality-and-general-equilibrium`, `econ.mechanism-design-auctions-and-contracts` |
| `econ.macroeconomic-dynamics-and-heterogeneous-agents` | Macroeconomic Growth, Recursive Dynamic Equilibria, and Heterogeneous-Agent (HANK) Systems | `D14` | planned | `prose + compute` | `Empirical::Model`, `Normative::Equilibrium`, `Frontier::OpenProblem` | `trait.variational-principle`, `trait.markov-kernel`, `trait.fixed-point-equilibrium` | `econ.microeconomic-duality-and-general-equilibrium`, `eng.optimal-control-pontryagin-and-hjb`, `math.stochastic-processes-and-ito` |
| `econ.structural-econometrics-and-causal-policy` | Econometrics: Identification, GMM, Semiparametrics, and Structural Policy Counterfactuals | `D13` | planned | `prose + compute` | `Formal::Theorem`, `Empirical::Model`, `Computational::Algorithm` | `trait.causal-structural-graph`, `trait.measure-integration` | `math.mathematical-statistics-and-causality`, `econ.microeconomic-duality-and-general-equilibrium` |
| `econ.mathematical-finance-and-asset-pricing` | Arbitrage Pricing, Equivalent Martingale Measures, Stochastic Control, and Microstructure | `D13` | planned | `prose + compute` | `Formal::Theorem`, `Normative::Equilibrium`, `Empirical::Model` | `trait.martingale-filtration`, `trait.markov-kernel`, `trait.legendre-fenchel-duality` | `math.stochastic-processes-and-ito`, `econ.microeconomic-duality-and-general-equilibrium` |

- **`econ.microeconomic-duality-and-general-equilibrium`** (*T0–T4 Scope*): Slutsky/Roy/Shephard convex duality, Arrow-Debreu-McKenzie Walrasian existence, First and Second Welfare Theorems, Sonnenschein-Mantel-Debreu excess-demand arbitrariness, incomplete markets, externalities, and public goods.
- **`econ.industrial-organization-and-market-design`** (*T0–T4 Scope*): Cournot/Bertrand/Stackelberg oligopoly, dynamic entry (Ericson-Pakes), price discrimination, two-sided platforms & network effects, antitrust welfare metrics, and kidney/spectrum market engineering.
- **`econ.macroeconomic-dynamics-and-heterogeneous-agents`** (*T0–T4 Scope*): Ramsey-Cass-Koopmans optimal growth, Bellman recursive competitive equilibrium, Lucas critique, New Keynesian nominal rigidities, Bewley-Huggett-Aiyagari & continuous-time HJB/KFE HANK models, and fiscal/monetary stability.
- **`econ.structural-econometrics-and-causal-policy`** (*T0–T4 Scope*): Partial/point identification, instrumental variables, local average treatment effects, DiD/synthetic controls, Hansen GMM, BLP demand estimation, dynamic discrete-choice identification (Rust/Magnac-Thesmar), and double/debiased machine learning.
- **`econ.mathematical-finance-and-asset-pricing`** (*T0–T4 Scope*): Stochastic discount factors, First & Second Fundamental Theorems of Asset Pricing (Delbaen-Schachermayer), Black-Scholes-Merton PDE/martingale duality, term-structure models, Merton portfolio control, Kyle/Glosten-Milgrom microstructure, and systemic tail risk.

### Part 04 — Complex Human Networks, Institutions, Language & Epistemology (`04-human-networks-institutions-and-language`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `econ.complex-networks-and-institutional-dynamics` | Social & Economic Networks, Contagion, Collective Action, and Institutional Evolution | `D17` | planned | `prose + compute` | `Empirical::Model`, `Normative::Equilibrium`, `Frontier::OpenProblem` | `trait.linear-operator-spectrum`, `trait.markov-kernel`, `trait.fixed-point-equilibrium` | `comp.discrete-algorithms-and-combinatorics`, `econ.cooperative-evolutionary-and-mean-field-games` |
| `econ.formal-linguistics-and-epistemology` | Formal Syntax, Montague Compositional Semantics, Pragmatics, and Formal Epistemology | `D15` | planned | `prose` | `Formal::Definition`, `Empirical::Model`, `Normative::Decision` | `trait.inductive-algebra`, `trait.initial-semantics`, `trait.information-divergence` | `logic.dependent-type-theory-and-hott`, `comp.computability-and-turing`, `econ.information-design-and-persuasion` |

- **`econ.complex-networks-and-institutional-dynamics`** (*T0–T4 Scope*): Random graph ensembles, spectral centrality, network games, DeGroot vs. Bayesian social learning, cascades/percolation, Ostrom/Acemoglu-Robinson institutional equilibria, and cultural evolution.
- **`econ.formal-linguistics-and-epistemology`** (*T0–T4 Scope*): Categorial and minimalist grammars, Mildly Context-Sensitive formalisms, lambda-typed Montague compositional semantics, Rational Speech Act (RSA) game-theoretic pragmatics, Bayesian epistemology, and formal philosophy of scientific falsification/simplicity.

## Stratum VII: Artificial Intelligence & Cognitive Systems (`07-artificial-intelligence`)

Unifies statistical generalization, high-dimensional optimization, probabilistic and generative dynamics, geometric representations, sequential agency, automated deductive reasoning, and multi-agent alignment.

### Part 01 — Statistical Learning, Deep Optimization & Generative Inference (`01-learning-theory-and-probabilistic-inference`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `ai.statistical-learning-and-generalization-theory` | Statistical Learning Theory: Empirical Processes, PAC-Bayes, Kernels, and Scaling Regimes | `D11` | planned | `prose` | `Formal::Theorem`, `Computational::Complexity`, `Frontier::OpenProblem` | `trait.measure-integration`, `trait.information-divergence`, `trait.linear-operator-spectrum` | `math.mathematical-statistics-and-causality`, `comp.shannon-information-theory`, `comp.complexity-classes-and-reductions` |
| `ai.deep-learning-optimization-and-feature-dynamics` | Optimization Landscapes, Implicit Regularization, and Infinite-Width Feature Learning | `D12` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Empirical::Model`, `Frontier::OpenProblem` | `trait.feedback-lyapunov-stability`, `trait.riemannian-manifold`, `trait.linear-operator-spectrum` | `ai.statistical-learning-and-generalization-theory`, `comp.convex-and-continuous-optimization`, `math.information-geometry` |
| `ai.probabilistic-graphical-models-and-variational-inference` | Graphical Models, Variational Free Energy (ELBO), and Geometric MCMC | `D13` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm` | `trait.variational-principle`, `trait.legendre-fenchel-duality`, `trait.information-divergence`, `trait.symplectic-flow` | `math.information-geometry`, `sci.thermodynamics-and-equilibrium-stat-mech`, `comp.randomized-and-distributed-algorithms` |
| `ai.diffusion-flow-matching-and-generative-dynamics` | Score-Based Diffusion SDEs, Optimal Transport, and Continuous Flow Matching | `D14` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Frontier::OpenProblem` | `trait.markov-kernel`, `trait.variational-principle`, `trait.information-divergence` | `ai.probabilistic-graphical-models-and-variational-inference`, `sci.non-equilibrium-stat-mech-and-renormalization` |

- **`ai.statistical-learning-and-generalization-theory`** (*T0–T4 Scope*): PAC learning, VC dimension, Rademacher complexity, uniform convergence, RKHS kernel theory, PAC-Bayes & information-theoretic generalization bounds, benign overfitting, double descent, and neural scaling law theory.
- **`ai.deep-learning-optimization-and-feature-dynamics`** (*T0–T4 Scope*): Reverse-mode autodiff, SGD noise SDEs, adaptive/natural-gradient preconditioning, implicit bias (max-margin/rank), Neural Tangent Kernel vs. muP mean-field feature-learning limits, and loss-landscape geometry.
- **`ai.probabilistic-graphical-models-and-variational-inference`** (*T0–T4 Scope*): Directed/undirected factorizations, belief propagation & Bethe/Kikuchi free energy, exponential-family conjugate duality, amortized variational inference (VAE/ELBO), Langevin and symplectic Hamiltonian Monte Carlo.
- **`ai.diffusion-flow-matching-and-generative-dynamics`** (*T0–T4 Scope*): Anderson time-reversal of SDEs, score matching, probability-flow ODEs, Wasserstein Optimal Transport (Monge-Kantorovich duality & Benamou-Brenier), Schrödinger bridges, and flow matching.

### Part 02 — Architectures, Sequential Decision Making & Automated Reasoning (`02-architectures-reasoning-and-agency`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `ai.geometric-equivariant-and-sequence-architectures` | Geometric Deep Learning, Attention Transformers, and State-Space Sequence Models | `D13` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Empirical::Model` | `trait.group-symmetry`, `trait.linear-operator-spectrum` | `ai.deep-learning-optimization-and-feature-dynamics`, `math.groups-and-representations`, `eng.state-space-and-lyapunov-stability` |
| `ai.reinforcement-learning-and-sequential-control` | Reinforcement Learning: MDPs, POMDPs, Exploration Regret, and Policy Optimization | `D15` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Normative::Decision` | `trait.markov-kernel`, `trait.fixed-point-equilibrium`, `trait.variational-principle` | `ai.statistical-learning-and-generalization-theory`, `eng.robust-adaptive-and-stochastic-control`, `econ.axiomatic-utility-and-decision-theory` |
| `ai.multi-agent-learning-and-strategic-ai` | Multi-Agent Learning, Regret Minimization, Correlated Equilibria, and Strategic Search | `D17` | planned | `prose + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Normative::Equilibrium` | `trait.fixed-point-equilibrium`, `trait.information-divergence` | `ai.reinforcement-learning-and-sequential-control`, `econ.cooperative-evolutionary-and-mean-field-games`, `econ.mechanism-design-auctions-and-contracts` |
| `ai.automated-reasoning-sat-smt-and-neural-proving` | Automated Reasoning: CDCL SAT, SMT Theories, and Neuro-Symbolic Theorem Proving | `D16` | planned | `prose + lean4 + compute` | `Formal::Theorem`, `Computational::Algorithm`, `Frontier::OpenProblem` | `trait.deductive-consequence`, `trait.initial-semantics`, `trait.computational-reduction` | `logic.proof-theory-and-cut-elimination`, `comp.programming-languages-and-verification`, `ai.reinforcement-learning-and-sequential-control` |

- **`ai.geometric-equivariant-and-sequence-architectures`** (*T0–T4 Scope*): Group/gauge equivariant convolutions, message-passing & Weisfeiler-Leman graph expressivity, attention mechanisms as interacting-particle systems, circuit-complexity expressivity of Transformers, structured State-Space Models, and in-context meta-learning.
- **`ai.reinforcement-learning-and-sequential-control`** (*T0–T4 Scope*): Bellman contraction operators, TD/Q-learning stochastic approximation, natural policy gradient/mirror descent, optimism/Thompson regret bounds, offline RL pessimism, POMDP belief states, and learned world-model planning.
- **`ai.multi-agent-learning-and-strategic-ai`** (*T0–T4 Scope*): External/swap no-regret learning (Hannan/Blackwell) converging to coarse/correlated equilibria, counterfactual regret minimization (CFR), Markov games, non-stationarity pathologies, and cooperative/competitive multi-agent architectures.
- **`ai.automated-reasoning-sat-smt-and-neural-proving`** (*T0–T4 Scope*): DPLL/CDCL clause learning, Nelson-Oppen SMT combination, superposition/saturation first-order provers, dependent-type kernel verification (Lean 4), autoformalization, and neural tree-search proof synthesis.

### Part 03 — Active Inference, Mechanistic Interpretability & Alignment (`03-cognition-interpretability-and-alignment`)

| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `ai.information-theoretic-cognition-and-active-inference` | Bayesian Brain, Predictive Coding, Bounded Rationality, and Free-Energy Agency | `D16` | planned | `prose` | `Empirical::Model`, `Normative::Decision`, `Frontier::OpenProblem` | `trait.variational-principle`, `trait.information-divergence`, `trait.markov-kernel` | `ai.probabilistic-graphical-models-and-variational-inference`, `sci.computational-neuroscience-and-earth-climate`, `econ.information-design-and-persuasion` |
| `ai.mechanistic-interpretability-and-representation-geometry` | Mechanistic Interpretability, Superposition, Causal Scrubbing, and Singular Learning | `D14` | planned | `prose + compute` | `Empirical::Model`, `Formal::Theorem`, `Frontier::OpenProblem` | `trait.causal-structural-graph`, `trait.riemannian-manifold` | `ai.geometric-equivariant-and-sequence-architectures`, `math.algebraic-geometry-schemes-and-sheaves`, `math.mathematical-statistics-and-causality` |
| `ai.formal-safety-alignment-and-ai-governance` | AI Alignment, Specification Gaming, Formal Verification, and Multi-Agent Governance | `D18` | planned | `prose` | `Normative::Mechanism`, `Engineering::SystemSpec`, `Frontier::OpenProblem` | `trait.deductive-consequence`, `trait.feedback-lyapunov-stability`, `trait.fixed-point-equilibrium` | `ai.multi-agent-learning-and-strategic-ai`, `ai.automated-reasoning-sat-smt-and-neural-proving`, `eng.cyber-physical-and-fault-tolerant-systems` |

- **`ai.information-theoretic-cognition-and-active-inference`** (*T0–T4 Scope*): Information bottleneck, predictive coding dynamics, thermodynamic/informational bounded rationality, variational free-energy & active inference formulations, and critiques/falsifiability limits.
- **`ai.mechanistic-interpretability-and-representation-geometry`** (*T0–T4 Scope*): Compressed-sensing superposition geometry, sparse dictionary/SAE decompositions, causal abstraction & activation patching, algorithmic circuit reverse-engineering, and Watanabe Singular Learning Theory (RLCT phase transitions).
- **`ai.formal-safety-alignment-and-ai-governance`** (*T0–T4 Scope*): Goodhart's law & reward tampering, inverse RL unidentifiability, causal incentives, scalable oversight/debate games, proof-carrying safety shields, and mechanism design for multi-agent AI governance.
