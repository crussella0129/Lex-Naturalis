# Stratum I: Logic & Formal Foundations

Establishes the primitive syntactic, proof-theoretic, model-theoretic, modal, set-theoretic, type-theoretic, and categorical bedrock upon which all mathematical, empirical, normative, and computational descriptions of reality rest.

## Parts & Canonical Modules

### Part 01 — Metalogic, Syntax & Propositional Systems (`01-metalogic-and-propositional-systems`)

- **[Metalanguage, Formal Syntax, and Structural Induction](01-metalogic-and-propositional-systems/01-syntax-and-induction.md)** (`logic.syntax-and-induction`, `D0`, status: `authored`, `prose + lean4`) — Metalanguage vs. object language, alphabets, freely generated inductive trees, unique readability (Polish & infix), structural induction/recursion, and initial algebra semantics up to Higher-Order Abstract Syntax (HOAS) and QIITs.
- **[Deductive Calculi: Hilbert, Natural Deduction, and Sequent Systems](01-metalogic-and-propositional-systems/02-deductive-systems.md)** (`logic.deductive-systems`, `D1`, status: `authored`, `prose + lean4`) — Consequence relations, Hilbert axiomatics, Gentzen Natural Deduction (NJ/NK), intuitionistic vs. classical principles, proof normalization, Curry-Howard proof terms, and substructural logics (linear, affine, relevant).
- **Truth Valuations, Algebraic Semantics, and Propositional Completeness** (`logic.propositional-semantics-and-completeness`, `D2`, status: `planned`, `prose + lean4`) — Boolean and Heyting valuations, Lindenbaum-Tarski quotient algebras, soundness and strong completeness, compactness, Kripke intuitionistic semantics, and proof-size / resolution lower bounds.
- **Modal, Temporal, Epistemic, and Deontic Logics over Kripke Frames** (`logic.modal-temporal-and-epistemic-logics`, `D3`, status: `planned`, `prose + lean4`) — Normal modal systems (K, T, S4, S5), Kripke relational & neighborhood semantics, bisimulation, Sahlqvist correspondence, Linear/Computation Tree Temporal Logics (LTL, CTL*), multi-agent epistemic/common-knowledge logic, and standard/dyadic deontic logic.

### Part 02 — First-Order Logic, Proof Theory & Model Theory (`02-first-order-proof-and-model-theory`)

- **First-Order Languages, Tarskian Structures, and Gödel Completeness** (`logic.first-order-quantification-and-models`, `D3`, status: `planned`, `prose + lean4`) — Signatures, variable binding, capture-avoiding substitution, Tarskian satisfaction, Henkin canonical model construction, Gödel Completeness Theorem, and expressive limits of first-order logic.
- **Structural Proof Theory, Sequent Calculus, and Cut Elimination** (`logic.proof-theory-and-cut-elimination`, `D4`, status: `planned`, `prose + lean4`) — Gentzen LK/LJ sequent calculi, Hauptsatz (cut elimination), subformula property, Craig interpolation, Beth definability, and ordinal proof-theoretic strength.
- **Model Theory: Compactness, Ultraproducts, and Stability** (`logic.model-theory-and-ultraproducts`, `D5`, status: `planned`, `prose`) — Compactness, Upward/Downward Löwenheim-Skolem, Łoś ultraproduct theorem, quantifier elimination, o-minimality, and Shelah classification/stability theory.
- **Arithmetization of Syntax, Gödel Incompleteness, and Provability Logic** (`logic.incompleteness-and-arithmetization`, `D4`, status: `planned`, `prose + lean4`) — Peano and Robinson arithmetic, Gödel numbering, diagonal lemma, First and Second Incompleteness Theorems, Tarski undefinability of truth, Löb's theorem, and Solovay completeness of provability logic GL.

### Part 03 — Set Theory, Dependent Type Theory & Categorical Foundations (`03-sets-types-and-categories`)

- **Axiomatic Set Theory (ZFC), Transfinite Ordinals, and Forcing** (`logic.axiomatic-set-theory-and-forcing`, `D4`, status: `planned`, `prose + lean4`) — Russell's paradox, Zermelo-Fraenkel axioms, Axiom of Choice equivalences, ordinals, cardinals, cumulative hierarchy V, Gödel constructible universe L, Cohen forcing, independence of CH, and large cardinals.
- **Dependent Type Theory, Calculus of Constructions, and Univalence** (`logic.dependent-type-theory-and-hott`, `D2`, status: `planned`, `prose + lean4`) — Simple to polymorphic and dependent types (lambda cube), Martin-Löf Type Theory, inductive families, universes, Calculus of Inductive Constructions (Lean 4 kernel), identity types, and Homotopy Type Theory / Univalence.
- **Category Theory, Adjunctions, Monads, and Topoi** (`logic.category-theory-foundations`, `D5`, status: `planned`, `prose + lean4`) — Categories, functors, natural transformations, Yoneda lemma, limits/colimits, adjoint functor theorems, monads, Cartesian closed categories, elementary topoi, and higher/infinity-categories.
