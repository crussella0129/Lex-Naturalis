# Lex-Naturalis Authoring & Notation Standard

Every authored module in `Lex-Naturalis` must read with the clarity of a master teacher at `T0–T1` and the precision of a research monograph at `T3–T4`. This document specifies the required chapter anatomy, proof and empirical hygiene rules, and cross-stratum notation conventions.

---

## 1. Module Frontmatter Specification

Every content module (`content/<stratum>/<part>/<slug>.md`) begins with YAML frontmatter conforming to [module.schema.json](file:///c:/Users/charl/Lex-Naturalis/schema/module.schema.json):

```yaml
---
id: logic.syntax-and-induction
title: "Metalanguage, Formal Syntax, and Structural Induction"
stratum: "01-logic-and-foundations"
part: "01-metalogic-and-propositional-systems"
status: authored          # planned | draft | authored | verified
tier_range: [T0, T4]
epistemic_types:
  - Formal::Definition
  - Formal::Theorem
  - Frontier::OpenProblem
traits:
  - trait.inductive-algebra
  - trait.initial-semantics
requires: []              # Root node of the global Concept DAG
lean_decls:
  - LexNaturalis.Foundations.Syntax.Formula
  - LexNaturalis.Foundations.Syntax.eval
  - LexNaturalis.Foundations.Syntax.subformula_size_pos
  - LexNaturalis.Foundations.Syntax.unique_prefix_arity
compute_refs: []
summary: "Establishes the distinction between metalanguage and object language, freely generated inductive syntax trees, unique readability, and structural induction/recursion."
---
```

---

## 2. Mandatory Five-Tier Section Anatomy

Every `authored` or `verified` module must organize its body into the following explicit progression:

1. **`## Tier 0 — First Principles & Motivation`**
   - Open with the *problem* before the *definition*. Show concretely what breaks—paradox, ambiguity, divergence, strategic manipulation, or instability—when one relies on informal intuition.
   - Use zero unintroduced technical vocabulary beyond modules listed in `requires`.
2. **`## Tier 1 — Core Formalism`**
   - Numbered definitions (`**Definition 1.1 (...)**:`), lemmas, and theorems (`**Theorem 1.3 (...)**:`).
   - Complete, self-contained proofs (`*Proof.* ... $\blacksquare$`). Never write *"it is trivial to see"* or *"left as an easy check"* inside a main proof; if a routine verification is delegated, point to a specific numbered exercise in the Exercise Set.
   - **Hypothesis Sharpness**: For major theorems, exhibit explicit *counterexamples* demonstrating what fails when key assumptions are dropped.
3. **`## Tier 2 — Structural Theory & Cross-Stratum Bridges`**
   - Deeper structural properties (dualities, normal forms, universal properties, invariants, constructive algorithms).
   - Explicit discussion of the **Structural Traits** (`traits`) instantiated or defined by the module, pointing forward to how downstream strata realize the same mathematical structure.
4. **`## Tier 3 — Graduate Theory`**
   - Full generality, limit/infinite-dimensional/measure-theoretic/epistemic extensions, meta-theorems, subtle pathologies, and (for `Empirical::*`, `Engineering::*`, or `Normative::*` modules) a dedicated **Regime of Validity & Breakdown Boundary** block.
5. **`## Tier 4 — PhD & Research Frontier`**
   - State-of-the-art results, active research directions, formally stated open problems/conjectures (`Frontier::OpenProblem`), known proof/computational obstructions, and a curated **Primary Literature & Seminar Guide**.
6. **`## Exercises & Research Problems`**
   - Graded problem set spanning `[T1]` (foundational verification & counterexample construction), `[T2]` (structural derivations & cross-domain reductions), `[T3]` (graduate qualifying-exam & proof-technique problems), and `[T4-Open]` / `[T4-Research]` (literature synthesis & open frontier investigations).
7. **`## Formal & Computational Anchors`** *(when `lean_decls` or `compute_refs` is non-empty)*
   - Concise mapping table explaining how the prose definitions and theorems correspond to their machine-checked Lean 4 declarations in `formal/` or reproducible implementations in `compute/`.

---

## 3. Epistemic Hygiene Rules

1. **Object Language vs. Metalanguage**: Always distinguish formal object symbols (e.g., $\to, \neg, \vdash$) from meta-level English assertions ("implies", "not", "is derivable").
2. **Deductive vs. Empirical & Functional Separation**:
   - Never call an empirical postulate a "theorem" unless explicitly phrased conditionally: *"Under the postulates of non-relativistic quantum mechanics, any observable..."*
   - Every `Empirical::Law` or `Empirical::Model` module **must** include an explicit callout or subsection titled **Observables, Symmetries, and Regime of Validity** (including its Breakdown Boundary).
   - Every `Empirical::FunctionalMechanism` module (in biological, medical, and cognitive systems) **must** distinguish physical/molecular causal realization from adaptive or homeostatic function—explicitly stating the non-adaptive/neutral baseline and pathology/dysregulation modes.
3. **Normative, Deontic & Meta-Epistemic Transparency**:
   - Every `Normative::Decision`, `Normative::Equilibrium`, or `Normative::Mechanism` module **must** declare an explicit **Agent & Institutional Signature** (utility representation, common-knowledge/belief assumptions, computational constraints, commitment mechanism).
   - Every `Normative::Deontic` module (law, constitutional rules, ethics, AI safety constraints) **must** specify its **Normative Primitives & Priority Hierarchy** (e.g., Hohfeldian bearers/counterparties, defeasible conflict resolution, and known axiomatic impossibilities).
   - Every `Meta::EpistemicPrinciple` module **must** specify its **Scale Invariance Group & Identifiability Boundary** (separating observable invariants from gauge/representation conventions and underdetermined parameters).

---

## 4. Unified Cross-Stratum Notation Standard

Disciplinary silos notoriously use conflicting symbols for identical mathematical objects. `Lex-Naturalis` enforces a unified baseline across all seven strata (whenever domain tradition strongly requires an alias, explicitly introduce both on first use):

| Concept | Standard Notation | Convention & Disambiguation Notes |
| :--- | :--- | :--- |
| **Definitional Equality** | $A := B$ or $P :\iff Q$ | Left-hand side is being defined by the right-hand side. Reserve $=$ for equality assertions and $\equiv$ for congruence/syntactic identity. |
| **Natural Numbers** | $\mathbb{N} := \{0, 1, 2, \dots\}$ | Includes $0$ (matching type theory, Lean 4, set theory, and computer science). Use $\mathbb{N}_{>0}$ or $\mathbb{Z}^+$ for strictly positive integers. |
| **Syntactic vs. Semantic Entailment** | $\Gamma \vdash \varphi$ vs. $\Gamma \models \varphi$ | $\vdash$ denotes syntactic derivability in a named proof system ($\vdash_{\mathrm{ND}}, \vdash_{\mathrm{LK}}$); $\models$ denotes semantic truth across models. |
| **Type Judgment** | $\Gamma \vdash t : A$ | Term $t$ has type $A$ in typing context $\Gamma$. |
| **Vectors, Matrices, Tensors** | $x \in \mathbb{R}^d$, $A \in \mathbb{R}^{m \times n}$, $\mathcal{T}$ | Vectors are column vectors by default. Avoid boldface requirements where context and type declarations ($x \in V$) already disambiguate cleanly. |
| **Transpose, Adjoint, Dual** | $A^\top$, $A^*$, $V^*$ | $A^\top$ real/algebraic transpose; $A^*$ Hermitian adjoint (complex conjugate transpose or Hilbert adjoint); $V^*$ dual vector space. Never use $A'$ for transpose. |
| **Inner Product & Pairing** | $\langle u, v \rangle$, $\langle \ell, v \rangle$ | State linearity convention explicitly in complex Hilbert spaces: linear in the *second* argument (physics/quantum/Lean-friendly) or specify $\langle \cdot, \cdot \rangle_{\mathcal{H}}$. |
| **Gradient & Jacobian** | $\nabla f(x) \in \mathbb{R}^d$, $Df(x) \in \mathbb{R}^{m \times d}$ | $\nabla f(x)$ is a column vector (Riesz representative of $Df(x)$ under Euclidean inner product); Jacobian $Df(x)$ has rows $(\nabla f_i(x))^\top$ so chain rule is $D(g \circ f)(x) = Dg(f(x))\,Df(x)$. |
| **Probability & Expectation** | $\mathbb{P}(E)$, $\mathbb{E}_{X \sim P}[g(X)]$ | Capital letters ($X, Y$) for random variables/measurable maps; lowercase ($x, y$) for realizations. |
| **Information Measures** | $H(P)$, $I(X; Y)$, $D_{\mathrm{KL}}(P \parallel Q)$ | Specify logarithm base: nats ($\ln$, default in analysis/physics/ML theory) vs. bits ($\log_2$, default in coding/complexity). Reserve $S$ for physical thermodynamic entropy ($S = k_{\mathrm{B}} H_{\ln}$). |
| **Legendre–Fenchel Conjugate** | $f^*(y) := \sup_{x} \{\langle y, x \rangle - f(x)\}$ | Standard convex-analytic convention linking Mechanics ($H = \mathcal{L}^*$), Thermodynamics, Optimization, Flux-Balance Metabolism, and Microeconomics. |
| **Modal, Epistemic & Deontic Operators** | $\square \varphi, \lozenge \varphi$, $K_i \varphi, C_G \varphi$, $\mathcal{O}\varphi, \mathcal{P}\varphi$ | Always subscript or specify the frame modality: alethic/temporal ($\square, \lozenge$), agent $i$ knowledge/common knowledge ($K_i, C_G$), and deontic obligation/permission ($\mathcal{O}, \mathcal{P}$). |
| **Causal Intervention** | $\mathbb{P}(Y \mid \mathrm{do}(X = x))$ | Strictly distinguish interventional distribution $\mathrm{do}(X=x)$ (graph surgery) from observational conditioning $\mathbb{P}(Y \mid X = x)$. |
| **Asymptotic Bounds** | $O(\cdot), \Omega(\cdot), \Theta(\cdot), o(\cdot), \omega(\cdot)$ | Always specify the limiting regime ($n \to \infty$ vs. $h \to 0^+$) and any suppressed parameter dependencies (e.g., $O_d(n \log n)$). |
