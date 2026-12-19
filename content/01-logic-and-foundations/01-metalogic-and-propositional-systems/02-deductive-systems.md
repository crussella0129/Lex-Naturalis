---
id: logic.deductive-systems
title: "Deductive Calculi: Hilbert, Natural Deduction, and Sequent Systems"
stratum: "01-logic-and-foundations"
part: "01-metalogic-and-propositional-systems"
status: authored
tier_range: [T0, T4]
epistemic_types:
  - Formal::Axiom
  - Formal::Definition
  - Formal::Theorem
  - Frontier::OpenProblem
traits:
  - trait.deductive-consequence
  - trait.boolean-heyting-lattice
requires:
  - logic.syntax-and-induction
lean_decls:
  - LexNaturalis.Foundations.Deduction.ND
  - LexNaturalis.Foundations.Deduction.CND
  - LexNaturalis.Foundations.Deduction.nd_id
  - LexNaturalis.Foundations.Deduction.nd_weaken
  - LexNaturalis.Foundations.Deduction.nd_double_neg_intro
  - LexNaturalis.Foundations.Deduction.nd_not_not_lem
  - LexNaturalis.Foundations.Deduction.cnd_lem_of_dne
  - LexNaturalis.Foundations.Deduction.cnd_peirce
compute_refs: []
summary: "Develops formal consequence relations, Hilbert axiomatics, Gentzen intuitionistic and classical Natural Deduction (NJ/NK), equivalence of classical principles, Curry-Howard proof terms, Prawitz normalization, and substructural logics."
---

# Deductive Calculi: Hilbert, Natural Deduction, and Sequent Systems

## Tier 0 — First Principles & Motivation

In [Metalanguage, Formal Syntax, and Structural Induction](01-syntax-and-induction.md) (`logic.syntax-and-induction`), we constructed formulas $\mathrm{Form}(\mathcal{V})$ as uninterpreted finite trees. Suppose we now want to establish that a conclusion $\varphi$ *follows logically* from a list of assumptions $\Gamma = [\psi_1, \dots, \psi_k]$. Why not simply check truth tables?

Two fundamental barriers force us to invent **syntactic deductive calculi**:

1. **Combinatorial Explosion & Quantifier Infinity**: A propositional formula over $n = 300$ variables has $2^{300} > 10^{90}$ truth-table rows—exceeding the number of protons in the observable universe. Worse, the moment we pass to first-order mathematics (quantifying over all natural numbers $\mathbb{N}$ or all smooth manifolds), a "truth table" requires inspecting *uncountably many infinite models*. No finite observer can verify validity by brute-force semantic enumeration.
2. **Constructive Witness vs. Classical Indirect Existence**: Suppose you wish to prove $\exists x,\,P(x)$. A *constructive* proof produces an explicit algorithm or witness $t$ together with a proof of $P(t)$. A *classical* proof may assume $\forall x,\,\neg P(x)$, derive a contradiction $\bot$, and conclude $\exists x,\,P(x)$ without offering any clue how to compute $x$. Until we isolate individual rules of inference syntactically, we cannot even separate constructive (computational) reasoning from non-constructive classical principles!

A **deductive system** solves both challenges by defining *proofs themselves* as finite inductive syntax trees built from local, mechanically checkable inference rules. Historically and structurally, three complementary architectures dominate logic and computer science, each optimized for a distinct trade-off:

| Deductive Architecture | Core Design Philosophy | Primary Strength | Primary Friction |
| :--- | :--- | :--- | :--- |
| **Hilbert Calculus ($\mathbf{H}$)** | Many axiom schemas + minimal rules (often only *Modus Ponens*). | Very short meta-inductions over proofs (only 1 inference step!). | Atrocious for *writing* concrete proofs; even $A \to A$ is non-trivial. |
| **Natural Deduction ($\mathbf{NJ} / \mathbf{NK}$)** | Zero logical axioms; paired **Introduction / Elimination** rules per connective managing open hypotheses $\Gamma$. | Mirrors actual mathematical reasoning and **isomorphic to typed functional programs** (Curry–Howard). | Proof search can loop via detours until *normalized*. |
| **Sequent Calculus ($\mathbf{LJ} / \mathbf{LK}$)** | Symmetric **Left / Right** rules acting on multi-conclusion judgments $\Gamma \Rightarrow \Delta$. | Analytic **Cut-Elimination** & **Subformula Property**: ideal for automated proof search and consistency proofs. | More bookkeeping of structural context manipulations. |

---

## Tier 1 — Core Formalism

Throughout, we define syntactic negation as the abbreviation $\neg A := (A \to \bot)$ (or equivalently equip $\neg$ with identical introduction/elimination rules via $\bot$). Contexts $\Gamma, \Delta$ are finite lists (or finite sets, once structural rules are verified) of formulas in $\mathrm{Form}(\mathcal{V})$.

### 1.1 Consequence Relations and Gentzen Natural Deduction ($\mathbf{NJ}$ and $\mathbf{NK}$)

**Definition 2.1 (Tarskian Structural Consequence Relation)**:
A binary relation $\vdash \;\subseteq \mathrm{List}(\mathrm{Form}(\mathcal{V})) \times \mathrm{Form}(\mathcal{V})$ satisfies the **standard structural laws** if for all contexts $\Gamma, \Delta$ and formulas $A, B$:
1. (*Reflexivity / Hypothesis*) If $A \in \Gamma$, then $\Gamma \vdash A$;
2. (*Monotonicity / Weakening*) If $\Gamma \vdash B$ and every element of $\Gamma$ belongs to $\Delta$ ($\Gamma \subseteq \Delta$, subsuming *Exchange* and *Contraction*), then $\Delta \vdash B$;
3. (*Transitivity / Cut*) If $\Gamma \vdash A$ and $A :: \Gamma \vdash B$, then $\Gamma \vdash B$.

**Definition 2.2 (Intuitionistic Natural Deduction $\mathbf{NJ}$ and Classical Extension $\mathbf{NK}$)**:
The derivability judgment $\Gamma \vdash_{\mathbf{NJ}} A$ is inductively generated by the following rules:

- **Hypothesis**:
  $$\frac{A \in \Gamma}{\Gamma \vdash_{\mathbf{NJ}} A} \; (\mathrm{Hyp})$$
- **Implication** ($\to\mathrm{I}$ discharges hypothesis $A$; $\to\mathrm{E}$ is *Modus Ponens*):
  $$\frac{A :: \Gamma \vdash_{\mathbf{NJ}} B}{\Gamma \vdash_{\mathbf{NJ}} A \to B} \; (\to\mathrm{I}) \qquad\qquad \frac{\Gamma \vdash_{\mathbf{NJ}} A \to B \qquad \Gamma \vdash_{\mathbf{NJ}} A}{\Gamma \vdash_{\mathbf{NJ}} B} \; (\to\mathrm{E})$$
- **Conjunction**:
  $$\frac{\Gamma \vdash_{\mathbf{NJ}} A \qquad \Gamma \vdash_{\mathbf{NJ}} B}{\Gamma \vdash_{\mathbf{NJ}} A \land B} \; (\land\mathrm{I}) \qquad \frac{\Gamma \vdash_{\mathbf{NJ}} A \land B}{\Gamma \vdash_{\mathbf{NJ}} A} \; (\land\mathrm{E}_1) \qquad \frac{\Gamma \vdash_{\mathbf{NJ}} A \land B}{\Gamma \vdash_{\mathbf{NJ}} B} \; (\land\mathrm{E}_2)$$
- **Disjunction**:
  $$\frac{\Gamma \vdash_{\mathbf{NJ}} A}{\Gamma \vdash_{\mathbf{NJ}} A \lor B} \; (\lor\mathrm{I}_1) \qquad \frac{\Gamma \vdash_{\mathbf{NJ}} B}{\Gamma \vdash_{\mathbf{NJ}} A \lor B} \; (\lor\mathrm{I}_2) \qquad \frac{\Gamma \vdash_{\mathbf{NJ}} A \lor B \quad A :: \Gamma \vdash_{\mathbf{NJ}} C \quad B :: \Gamma \vdash_{\mathbf{NJ}} C}{\Gamma \vdash_{\mathbf{NJ}} C} \; (\lor\mathrm{E})$$
- **Falsum (*Ex Falso Quodlibet* / Intuitionistic Explosion)**:
  $$\frac{\Gamma \vdash_{\mathbf{NJ}} \bot}{\Gamma \vdash_{\mathbf{NJ}} A} \; (\bot\mathrm{E})$$

**Classical Natural Deduction ($\mathbf{NK}$)** extends $\mathbf{NJ}$ by adjoining **Double-Negation Elimination ($\mathrm{DNE}$)**:
$$\frac{\Gamma \vdash_{\mathbf{NK}} \neg\neg A}{\Gamma \vdash_{\mathbf{NK}} A} \; (\mathrm{DNE}).$$

**Lemma 2.3 (Admissibility of Weakening and Double-Negation of Excluded Middle in Pure $\mathbf{NJ}$)**:
1. (*Context Weakening*) If $\Gamma \vdash_{\mathbf{NJ}} C$ and $\Gamma \subseteq \Delta$ (every formula in $\Gamma$ occurs in $\Delta$), then $\Delta \vdash_{\mathbf{NJ}} C$. (Same for $\vdash_{\mathbf{NK}}$.)
2. (*Double-Negated $\mathrm{LEM}$ is Constructively Provable!*) Even in pure intuitionistic logic $\mathbf{NJ}$—where $A \lor \neg A$ is *not* provable—its double negation **is** provable for every formula $A$:
   $$\Gamma \vdash_{\mathbf{NJ}} \neg\neg(A \lor \neg A).$$

*Proof.* (1) Proceed by structural induction on the derivation $\mathcal{D}$ of $\Gamma \vdash_{\mathbf{NJ}} C$, quantifying over *all* $\Delta \supseteq \Gamma$ simultaneously. In $(\mathrm{Hyp})$, $C \in \Gamma \subseteq \Delta$ implies $\Delta \vdash_{\mathbf{NJ}} C$. In $(\to\mathrm{I})$, $C = (A \to B)$ from $A :: \Gamma \vdash_{\mathbf{NJ}} B$; since $\Gamma \subseteq \Delta$ implies $A :: \Gamma \subseteq A :: \Delta$, the IH yields $A :: \Delta \vdash_{\mathbf{NJ}} B$, whence $(\to\mathrm{I})$ gives $\Delta \vdash_{\mathbf{NJ}} A \to B$. Every remaining rule ($\to\mathrm{E}, \land\mathrm{I}, \land\mathrm{E}_{1,2}, \lor\mathrm{I}_{1,2}, \lor\mathrm{E}, \bot\mathrm{E}$) follows immediately from the IH.

(2) Recall $\neg X \equiv (X \to \bot)$, so we must derive $((A \lor (A \to \bot)) \to \bot) \to \bot$ in $\Gamma$.
1. Let $\Gamma_1 := [\neg(A \lor \neg A)] :: \Gamma$. We aim to show $\Gamma_1 \vdash_{\mathbf{NJ}} \bot$.
2. First we derive $\Gamma_1 \vdash_{\mathbf{NJ}} \neg A$ (i.e., $A \to \bot$). Extend to $\Gamma_2 := A :: \Gamma_1$:
   - From $A \in \Gamma_2$, rule $(\lor\mathrm{I}_1)$ gives $\Gamma_2 \vdash_{\mathbf{NJ}} A \lor \neg A$.
   - Since $\neg(A \lor \neg A) \in \Gamma_2$, rule $(\to\mathrm{E})$ yields $\Gamma_2 \vdash_{\mathbf{NJ}} \bot$.
   - Discharging $A$ via $(\to\mathrm{I})$ gives $\Gamma_1 \vdash_{\mathbf{NJ}} A \to \bot$, i.e., $\Gamma_1 \vdash_{\mathbf{NJ}} \neg A$.
3. Applying $(\lor\mathrm{I}_2)$ to step (2) yields $\Gamma_1 \vdash_{\mathbf{NJ}} A \lor \neg A$.
4. Applying $(\to\mathrm{E})$ to $\neg(A \lor \neg A) \in \Gamma_1$ and step (3) yields $\Gamma_1 \vdash_{\mathbf{NJ}} \bot$.
5. Discharging $\neg(A \lor \neg A)$ via $(\to\mathrm{I})$ yields $\Gamma \vdash_{\mathbf{NJ}} \neg\neg(A \lor \neg A)$. $\blacksquare$

*(Machine-checked in `LexNaturalis.Foundations.Deduction.nd_not_not_lem`.)*

---

### 1.2 Equivalence of Classical Principles and the Hilbert Bridge

**Theorem 2.4 (Equivalence of Classical Postulates over $\mathbf{NJ}$)**:
When adjoined as axiom schemas (for all formulas $A, B$) to Intuitionistic Natural Deduction $\mathbf{NJ}$, the following three classical principles derive the exact same theorems:
1. **Double-Negation Elimination ($\mathrm{DNE}$)**: $\neg\neg A \to A$;
2. **Law of Excluded Middle ($\mathrm{LEM}$)**: $A \lor \neg A$;
3. **Peirce's Law ($\mathrm{Peirce}$)**: $((A \to B) \to A) \to A$ (note that Peirce's Law uses *only* $\to$, not even $\bot$!).

*Proof.*
- $(1 \implies 2)$: By Lemma 2.3(2), $\vdash_{\mathbf{NJ}} \neg\neg(A \lor \neg A)$. One application of $\mathrm{DNE}$ instantiated at $A \lor \neg A$ immediately yields $A \lor \neg A$.
- $(2 \implies 3)$: Assume $\mathrm{LEM}$ for $A$, so $\vdash A \lor (A \to \bot)$. Let $\Gamma := [(A \to B) \to A]$. We show $\Gamma \vdash A$ by $(\lor\mathrm{E})$ on $A \lor (A \to \bot)$:
  - *Left branch ($A :: \Gamma$)*: Immediate by $(\mathrm{Hyp})$, giving $A :: \Gamma \vdash A$.
  - *Right branch ($(A \to \bot) :: \Gamma$)*: Inside $A :: (A \to \bot) :: \Gamma$, applying $(\to\mathrm{E})$ gives $\bot$, and $(\bot\mathrm{E})$ gives $B$! Discharging $A$ via $(\to\mathrm{I})$ yields $(A \to \bot) :: \Gamma \vdash A \to B$. Applying $(\to\mathrm{E})$ with $(A \to B) \to A \in \Gamma$ yields $(A \to \bot) :: \Gamma \vdash A$.
  Hence $(\lor\mathrm{E})$ yields $\Gamma \vdash A$, and $(\to\mathrm{I})$ gives $\vdash ((A \to B) \to A) \to A$.
- $(3 \implies 1)$: Instantiate Peirce's Law with $B := \bot$ to obtain $\vdash ((A \to \bot) \to A) \to A$. Assume $\neg\neg A \equiv ((A \to \bot) \to \bot)$ in context $\Gamma_1$. Inside $(A \to \bot) :: \Gamma_1$, applying $(\to\mathrm{E})$ gives $\bot$, and $(\bot\mathrm{E})$ gives $A$; thus $(\to\mathrm{I})$ yields $\Gamma_1 \vdash (A \to \bot) \to A$. Applying $(\to\mathrm{E})$ with Peirce's instance yields $\Gamma_1 \vdash A$, and $(\to\mathrm{I})$ gives $\vdash \neg\neg A \to A$. $\blacksquare$

**Theorem 2.5 (Hilbert Calculus $\mathbf{H}$ and the Deduction Meta-Theorem)**:
Define the Intuitionistic Implications-Only Hilbert System $\mathbf{H}_{\to}$ by a single inference rule—*Modus Ponens* ($\mathrm{MP}$: from $A \to B$ and $A$ infer $B$)—and two axiom schemas (the combinators $\mathbf{K}$ and $\mathbf{S}$):
- $(\mathbf{K})\quad A \to (B \to A)$
- $(\mathbf{S})\quad (A \to (B \to C)) \to ((A \to B) \to (A \to C))$.

Then:
1. (*Identity*) $\vdash_{\mathbf{H}_\to} A \to A$ for every $A$;
2. (*Deduction Meta-Theorem*) $\Gamma, A \vdash_{\mathbf{H}_\to} B \iff \Gamma \vdash_{\mathbf{H}_\to} A \to B$;
3. Consequently, $\mathbf{H}_\to$ and the $\{\to\}$-fragment of $\mathbf{NJ}$ prove the exact same judgments!

*Proof.*
(1) Instantiate $(\mathbf{S})$ with $B := (A \to A)$ and $C := A$:
$$\vdash (A \to ((A \to A) \to A)) \to ((A \to (A \to A)) \to (A \to A)).$$
The antecedent $A \to ((A \to A) \to A)$ is an instance of $(\mathbf{K})$, so $\mathrm{MP}$ leaves $(A \to (A \to A)) \to (A \to A)$. That new antecedent $A \to (A \to A)$ is *also* an instance of $(\mathbf{K})$, so a second $\mathrm{MP}$ yields $\vdash A \to A$!

(2) $(\Leftarrow)$ If $\Gamma \vdash_{\mathbf{H}_\to} A \to B$, weakening to $\Gamma, A$ and applying $\mathrm{MP}$ with hypothesis $A$ gives $\Gamma, A \vdash_{\mathbf{H}_\to} B$.
$(\Rightarrow)$ Proceed by induction on the Hilbert derivation $D_1, \dots, D_n = B$ from $\Gamma \cup \{A\}$:
- *Case 1 ($B = A$)*: By (1), $\Gamma \vdash_{\mathbf{H}_\to} A \to A$.
- *Case 2 ($B \in \Gamma$ or $B$ is an axiom instance)*: Then $\Gamma \vdash_{\mathbf{H}_\to} B$; using $(\mathbf{K})$ instance $B \to (A \to B)$ and $\mathrm{MP}$ yields $\Gamma \vdash_{\mathbf{H}_\to} A \to B$.
- *Case 3 ($B$ follows by $\mathrm{MP}$ from earlier lines $C \to B$ and $C$)*: By the induction hypothesis, $\Gamma \vdash_{\mathbf{H}_\to} A \to (C \to B)$ and $\Gamma \vdash_{\mathbf{H}_\to} A \to C$. Applying $(\mathbf{S})$ and $\mathrm{MP}$ twice yields $\Gamma \vdash_{\mathbf{H}_\to} A \to B$.

(3) By (2), $\vdash_{\mathbf{H}_\to}$ closes under $(\mathrm{Hyp})$, $(\to\mathrm{I})$, and $(\to\mathrm{E})$, so every $\mathbf{NJ}_{\to}$-derivation translates into $\mathbf{H}_\to$; conversely, $(\mathbf{K})$ and $(\mathbf{S})$ are routine 3-line and 6-line derivations in $\mathbf{NJ}_{\to}$. $\blacksquare$

> **Sharpness Counterexample 2.6 (Strict Weakness of Intuitionistic Logic $\mathbf{NJ}$ vs. Classical $\mathbf{NK}$)**:
> Could $\mathrm{LEM}$ ($p \lor \neg p$) or Peirce's Law ($((p \to \bot) \to p) \to p$) secretly be derivable in $\mathbf{NJ}$ by a cleverer proof than Lemma 2.3(2)? **No.**
> Define the three-element totally ordered Heyting algebra $\mathcal{H}_3 := \{0 < \tfrac{1}{2} < 1\}$ with operations:
> $$x \sqcap y := \min(x, y), \qquad x \sqcup y := \max(x, y), \qquad (x \Rightarrow y) := \begin{cases} 1 & \text{if } x \le y, \\ y & \text{if } x > y, \end{cases}$$
> interpreting $\bot$ as $0$. A routine structural induction over the rules of Definition 2.2 shows **Soundness for $\mathcal{H}_3$**: whenever $\Gamma \vdash_{\mathbf{NJ}} \varphi$, for every assignment $v : \mathcal{V} \to \mathcal{H}_3$, we have $\prod_{\psi \in \Gamma} \llbracket \psi \rrbracket_v \le \llbracket \varphi \rrbracket_v$ (in particular, if $\vdash_{\mathbf{NJ}} \varphi$, then $\llbracket \varphi \rrbracket_v = 1$).
> Now set $v(p) := \tfrac{1}{2}$:
> - $\llbracket \neg p \rrbracket_v = (\tfrac{1}{2} \Rightarrow 0) = 0$ (since $\tfrac{1}{2} > 0$).
> - $\llbracket p \lor \neg p \rrbracket_v = \max(\tfrac{1}{2}, 0) = \tfrac{1}{2} \neq 1$!
> - $\llbracket ((p \to \bot) \to p) \to p \rrbracket_v = ((0 \Rightarrow \tfrac{1}{2}) \Rightarrow \tfrac{1}{2}) = (1 \Rightarrow \tfrac{1}{2}) = \tfrac{1}{2} \neq 1$!
> - Meanwhile, $\llbracket \neg\neg(p \lor \neg p) \rrbracket_v = ((\tfrac{1}{2} \Rightarrow 0) \Rightarrow 0) = (0 \Rightarrow 0) = 1$, confirming Lemma 2.3(2)!
>
> Thus neither $\mathrm{LEM}$, $\mathrm{DNE}$, nor Peirce's Law is derivable in $\mathbf{NJ}$.

---

## Tier 2 — Structural Theory & Cross-Stratum Bridges

### 2.1 The Curry–Howard Correspondence (Proofs as Programs)

Inspect the rules of $\mathbf{NJ}$ in Definition 2.2 alongside the typing judgments $\Gamma \vdash t : A$ of the Simply Typed $\lambda$-Calculus with product ($A \times B$), coproduct ($A + B$), and empty ($\mathbf{0}$) types:

| Logical Concept ($\mathbf{NJ}$) | Computational Type Concept ($\lambda^{\to,\times,+,\mathbf{0}}$) |
| :--- | :--- |
| Proposition $A$ | Type $A$ |
| Proof derivation $\mathcal{D}$ of $\Gamma \vdash_{\mathbf{NJ}} A$ | Well-typed program term $\Gamma \vdash t_{\mathcal{D}} : A$ |
| Implication $A \to B$ ($(\to\mathrm{I}) / (\to\mathrm{E})$) | Function type $A \to B$ ($\lambda x\!:\!A.\,u$ / application $f\;a$) |
| Conjunction $A \land B$ ($(\land\mathrm{I}) / (\land\mathrm{E}_{1,2})$) | Product type $A \times B$ (pair $(u, v)$ / projections $\pi_1, \pi_2$) |
| Disjunction $A \lor B$ ($(\lor\mathrm{I}_{1,2}) / (\lor\mathrm{E})$) | Sum type $A + B$ (injections $\mathrm{inl}, \mathrm{inr}$ / pattern `match`) |
| Falsum $\bot$ ($(\bot\mathrm{E})$) | Empty type $\mathbf{0}$ (absurd eliminator `nomatch`) |
| Logical Detour Elimination (Proof Normalization) | Program Execution ($\beta$-reduction $(\lambda x.\,u)\,a \leadsto u[x := a]$) |

Notice what happens even to classical rules under Curry–Howard: Griffin (1990) discovered that **Peirce's Law** $((A \to B) \to A) \to A$ is precisely the type of Scheme/ML's **first-class continuation operator `call/cc`**! Classical proofs have computational content too—they correspond to programs with control jumps / backtracking continuations!

### 2.2 Glivenko's Theorem and Double-Negation Embeddings

Even though $\mathbf{NK}$ is strictly stronger than $\mathbf{NJ}$ (Counterexample 2.6), classical truth does not float free of constructive control:

**Theorem 2.7 (Glivenko's Theorem, 1929)**:
For any propositional formula $A \in \mathrm{Form}(\mathcal{V})$ and context $\Gamma$:
1. $\Gamma \vdash_{\mathbf{NK}} A \iff \Gamma \vdash_{\mathbf{NJ}} \neg\neg A$;
2. In particular, $\Gamma \vdash_{\mathbf{NK}} \bot \iff \Gamma \vdash_{\mathbf{NJ}} \bot$: **Classical and Intuitionistic Propositional Logic are equiconsistent!**

*Proof.* $(\Leftarrow)$ Since $\mathbf{NJ} \subseteq \mathbf{NK}$ and $\mathbf{NK}$ has $\mathrm{DNE}$, $\Gamma \vdash_{\mathbf{NJ}} \neg\neg A \implies \Gamma \vdash_{\mathbf{NK}} A$. For $(\Rightarrow)$, apply structural induction on the $\mathbf{NK}$-derivation of $\Gamma \vdash_{\mathbf{NK}} A$. Every rule of $\mathbf{NJ}$ lifts directly through double negation using the $\mathbf{NJ}$-derivable monadic bind $\neg\neg(X \to Y) \to (\neg\neg X \to \neg\neg Y)$ and unit $X \to \neg\neg X$ (Exercise 2.3), while for $(\mathrm{DNE})$, the premise IH gives $\Gamma \vdash_{\mathbf{NJ}} \neg\neg(\neg\neg A)$, and triple-negation collapse $\neg\neg\neg B \to \neg B$ instantiated at $B := \neg A$ yields $\Gamma \vdash_{\mathbf{NJ}} \neg\neg A$ directly! Setting $A := \bot$ and noting $\neg\neg\bot \equiv ((\bot \to \bot) \to \bot)$ reduces immediately via $\bot \to \bot$ to $\bot$, establishing (2). $\blacksquare$

### 2.3 Cross-Stratum Instantiations (`trait.deductive-consequence`, `trait.boolean-heyting-lattice`)

- **Stratum II (`math.point-set-topology`)**: The open sets $\mathcal{O}(X)$ of any topological space $X$ form a complete **Heyting algebra** (`trait.boolean-heyting-lattice`) where implication is $U \Rightarrow V := \mathrm{int}((X \setminus U) \cup V)$ and $\neg U = \mathrm{int}(X \setminus U)$. Because $\mathcal{O}(\mathbb{R})$ satisfies $U \cup \mathrm{int}(\mathbb{R} \setminus U) \neq \mathbb{R}$ for $U = (0, \infty)$ (the boundary point $0$ is missing!), spatial topology obeys *intuitionistic* logic naturally!
- **Stratum III & VI (`comp.programming-languages-and-verification`, `eng.cyber-physical-and-fault-tolerant-systems`)**: Type checkers, Hoare/separation logic verifiers, and proof-carrying safety controllers for autonomous aircraft implement `trait.deductive-consequence`.
- **Stratum VII & VIII (`econ.social-choice-and-impossibility-theorems`, `hum.formal-jurisprudence-and-constitutional-systems`)**: Doctrinal Paradoxes, **Judgment Aggregation**, and defeasible legal deduction generalize Arrow's Impossibility Theorem and formal consequence to multi-agent institutional and jurisprudential systems.
- **Stratum IX (`ai.automated-reasoning-sat-smt-and-neural-proving`)**: Sequent and resolution calculi power SAT/SMT solvers and Lean 4 neural proof search.

---

## Tier 3 — Graduate Theory

### 3.1 Prawitz Normalization and Tait–Girard Reducibility Candidates

A proof in $\mathbf{NJ}$ contains a **detour (redex)** whenever an Introduction rule is *immediately* undone by the corresponding Elimination rule—for example, introducing $A \to B$ via $(\to\mathrm{I})$ and immediately applying $(\to\mathrm{E})$ to an argument proof of $A$, or introducing $A \lor B$ and immediately case-splitting via $(\lor\mathrm{E})$.

- **Proof Normalization**: Eliminating all detours (plus *permutative conversions* pushing eliminations across $(\lor\mathrm{E})$ and $(\bot\mathrm{E})$) transforms any $\mathbf{NJ}$-proof into a **normal proof**.
- **Consequences of Normal Form**:
  1. **Subformula Property**: Every formula occurring anywhere in a normal proof of $\Gamma \vdash_{\mathbf{NJ}} A$ is a subformula of $\Gamma$ or $A$!
  2. **Syntactic Consistency**: There is no closed normal proof of $\vdash_{\mathbf{NJ}} \bot$: with $\Gamma = \varnothing$, no introduction rule produces $\bot$, and any elimination rule in a minimal-height normal proof would leave an uneliminated main premise in the empty context!
  3. **Disjunction Property**: If $\vdash_{\mathbf{NJ}} A \lor B$, then *either* $\vdash_{\mathbf{NJ}} A$ *or* $\vdash_{\mathbf{NJ}} B$ (simply inspect the last rule of the normal proof—it must be $(\lor\mathrm{I}_1)$ or $(\lor\mathrm{I}_2)$!). Note how blatantly this fails in classical $\mathbf{NK}$: $\vdash_{\mathbf{NK}} p \lor \neg p$, yet neither $\vdash_{\mathbf{NK}} p$ nor $\vdash_{\mathbf{NK}} \neg p$!

Why is **Strong Normalization** (every sequence of $\beta$-reductions terminates) mathematically hard to prove? Because substituting a proof $\mathcal{D}_1$ of $A$ into *multiple* occurrences of hypothesis $A$ inside $\mathcal{D}_2$ can **strictly increase** total proof size! Naive induction on proof size fails. Tait (1967) and Girard (1972) solved this via **Logical Relations / Reducibility Candidates**: one defines an inductively stratified predicate $\mathrm{SN}_A(\mathcal{D})$ by structural recursion on the *formula type* $A$ (e.g., $\mathcal{D} \in \mathrm{SN}_{A \to B} :\iff \forall \mathcal{E} \in \mathrm{SN}_A,\; \mathrm{app}(\mathcal{D}, \mathcal{E}) \in \mathrm{SN}_B$), strengthening the induction hypothesis enough for termination to go through cleanly.

### 3.2 Substructural Logics: Dropping Weakening, Contraction, and Exchange

When we represent context $\Gamma$ as a list or multiset rather than a set, the hidden **structural assumptions** of classical/intuitionistic reasoning come into sharp relief:

1. **Weakening** ($\Gamma \vdash B \implies A, \Gamma \vdash B$): Assumptions may be *discarded unused*.
2. **Contraction** ($A, A, \Gamma \vdash B \implies A, \Gamma \vdash B$): An assumption may be *duplicated and used arbitrarily many times*.
3. **Exchange** ($\Gamma_1, A, B, \Gamma_2 \vdash C \implies \Gamma_1, B, A, \Gamma_2 \vdash C$): Order of assumptions does not matter.

Dropping subsets of these structural rules transforms logic from a theory of *eternal mathematical truths* into a **conservation-law calculus of physical, computational, and economic resources**:

- **Girard's Linear Logic** (drops *both* Weakening and Contraction): Every hypothesis $A$ must be consumed **exactly once**! Conjunction splits into multiplicative tensor $A \otimes B$ ("have *both* simultaneously") and additive with $A \mathbin{\&} B$ ("choose *one* to extract"), linked to linear implication $A \multimap B$. Classical unrestricted reuse is recovered locally via the explicit exponential modality $!A$ ("of course $A$"). Notice how directly Linear Logic models quantum no-cloning ($|\psi\rangle$ cannot be contracted!), chemical reaction stoichiometry, and money/asset conservation!
- **Affine Logic** (keeps Weakening, drops Contraction — each resource used *at most once*): The logical backbone of **Rust's ownership and move type system**!
- **Relevant Logic** (drops Weakening, keeps Contraction — every hypothesis must actually be *used at least once* to deduce the conclusion, outlawing vacuous implications like $\bot \to B$ or $A \to (B \to B)$).
- **Lambek Calculus** (drops Weakening, Contraction, *and* Exchange): Non-commutative directional implications $A \backslash B$ and $B / A$, forming the exact algebraic foundation of **Categorial Grammar** in linguistics (`hum.formal-syntax-and-computational-grammars`).

---

## Tier 4 — PhD & Research Frontier

### 4.1 Focusing, Deep Inference, and Hilbert's 24th Problem (Identity of Proofs)

1. **Andreoli Focusing & Polarity**: Unconstrained backward sequent search suffers massive non-determinism over which rule to apply next. Andreoli (1992) partitioned connectives into **asynchronous (negative)** rules (invertible without losing provability; apply eagerly!) and **synchronous (positive)** rules (require commitment/choice; lock focus onto a formula until positive decomposition finishes). Polarized focused logic unifies call-by-value and call-by-name evaluation (Zeilberger, Munch-Maccagnoni) and shrinks the search branching factor of automated theorem provers by orders of magnitude.
2. **Deep Inference & Calculus of Structures (Guglielmi, Brünnler)**: Standard Gentzen sequent rules only rewrite at the *root* connective of a formula. Deep inference permits inference rules to rewrite *arbitrarily deep inside nested contexts* (just like algebraic rewriting), enabling strictly local symmetry (e.g., turning Contraction and Cut into strictly atomic rules) and yielding analytic cut-free systems for modal and bunched logics (like `S5` and `BV`) that *provably admit no cut-free standard Gentzen sequent calculus*!
3. **Proof Nets & Hilbert's Discovered 24th Problem**: In 2000, Rüdiger Thiele uncovered David Hilbert's unpublished notes for a **24th Problem**: *Develop a theory of the simplicity and identity of mathematical proofs—when do two syntactic derivations represent the exact same mathematical argument?* In Sequent Calculus, two derivations differing only by commuting independent Left/Right rule orderings are syntactically distinct trees for the same underlying proof. Girard's **Proof Nets** (for Multiplicative Linear Logic) quotient away bureaucratic rule-ordering permutations geometrically, representing proofs as graph-theoretic wiring diagrams satisfying the Danos–Regnier switching acyclicity/connectedness criterion.

### 4.2 Active Open Problems (`Frontier::OpenProblem`)

- **Open Problem 4.1 (Canonical Proof Nets for Full Intuitionistic/Classical Logic with Disjunction & Exponentials)**: Construct a canonical graphical/combinatorial representation of propositional proofs (extending MLL proof nets to full $\mathbf{NJ}$ or $\mathbf{LK}$ with units $\top, \bot$ and disjunctions/exponentials) having **polynomial-time correctness checking**, confluent cut-elimination, and exact correspondence with free bicartesian closed categories—circumventing the collapse phenomena identified by Joyal's paradox (where naïve classical categorical semantics degenerates to a preorder!).
- **Open Problem 4.2 (Proof-Size Separation Between Frege, Extended Frege, and Deep Inference)**: Determine whether Deep Inference (Calculus of Structures) or Extended Frege systems admit super-polynomial proof-size separations over standard Gentzen/Frege systems—a central frontier bridging Structural Proof Theory with Computational Complexity (`comp.circuit-communication-and-proof-complexity`, Cook–Reckhow program towards $\mathbf{NP} \neq \mathbf{coNP}$).

### 4.3 Primary Literature & Seminar Guide

- G. Gentzen (1935), *"Untersuchungen über das logische Schließen"* (*Mathematische Zeitschrift*) — Birth of Natural Deduction ($\mathbf{NJ}/\mathbf{NK}$), Sequent Calculus ($\mathbf{LJ}/\mathbf{LK}$), and Cut-Elimination.
- D. Prawitz (1965), *Natural Deduction: A Proof-Theoretical Study* — Definitive treatment of normalization, normal-form structure, and the subformula property.
- W. A. Howard (1969/1980), *"The Formulae-as-Types Notion of Construction"* — The foundational manuscript establishing the Curry–Howard isomorphism.
- J.-Y. Girard (1987), *"Linear Logic"* (*Theoretical Computer Science*) — Substructural resource logic, exponentials, and proof nets.
- J.-M. Andreoli (1992), *"Logic Programming with Focusing Proofs in Linear Logic"* (*Journal of Logic and Computation*) — Polarity and focused proof search.

---

## Exercises & Research Problems

1. **`[T1]` (Constructive vs. Classical De Morgan Laws)**: Among the four De Morgan implications between $\neg(A \land B) \leftrightarrow (\neg A \lor \neg B)$ and $\neg(A \lor B) \leftrightarrow (\neg A \land \neg B)$, three are provable in pure Intuitionistic Natural Deduction $\mathbf{NJ}$ and **exactly one** fails in $\mathbf{NJ}$. Identify which three hold constructively (giving explicit $\mathbf{NJ}$ derivations), and use the 3-element Heyting algebra $\mathcal{H}_3$ from Counterexample 2.6 to refute the remaining one in $\mathbf{NJ}$ (then prove it in $\mathbf{NK}$).
2. **`[T1]` (Combinatory Completeness of $\mathbf{S}$ and $\mathbf{K}$)**: Without invoking the Deduction Meta-Theorem, exhibit explicit step-by-step Hilbert derivations in $\mathbf{H}_\to$ (using only $\mathbf{K}$, $\mathbf{S}$, and $\mathrm{MP}$) for: (a) $(B \to C) \to ((A \to B) \to (A \to C))$ (composition combinator $\mathbf{B}$), and (b) $A \to ((A \to B) \to B)$ (evaluation combinator $\mathbf{T}$).
3. **`[T2]` (Double-Negation Monad & Glivenko Induction)**: Prove in pure $\mathbf{NJ}$: (a) $A \vdash_{\mathbf{NJ}} \neg\neg A$, (b) $\neg\neg\neg A \vdash_{\mathbf{NJ}} \neg A$, (c) $\neg\neg(A \to B), \neg\neg A \vdash_{\mathbf{NJ}} \neg\neg B$, and (d) $\neg\neg A, \neg\neg B \vdash_{\mathbf{NJ}} \neg\neg(A \land B)$. Use these to complete every case of the inductive proof of Glivenko's Theorem 2.7.
4. **`[T2]` (Failure of Glivenko's Theorem in First-Order Logic & Gödel–Gentzen Translation)**: Explain why naive outer double-negation ($\vdash_{\mathbf{NK}} \varphi \implies \vdash_{\mathbf{NJ}} \neg\neg\varphi$) **fails** once universal quantifiers $\forall x$ are added (consider the Drinker's / Markov-shift formula $\neg\neg \forall x\,(P(x) \lor \neg P(x))$), and prove that recursively double-negating subformulas (the Gödel–Gentzen negative translation $\varphi^g$) restores $\Gamma \vdash_{\mathbf{NK}} \varphi \iff \Gamma^g \vdash_{\mathbf{NJ}} \varphi^g$.
5. **`[T2]` (Curry–Howard Normalization Trace)**: Write out the typed $\lambda$-term corresponding to your derivation of $\neg\neg(A \lor \neg A)$ in Lemma 2.3(2), verify it is already in $\beta$-normal form, and construct a *non-normal* proof by composing two lemmas via $(\to\mathrm{I})/(\to\mathrm{E})$ before normalizing it step-by-step.
6. **`[T3]` (Joyal's Paradox on Classical Proof Collapse)**: Suppose a category $\mathcal{C}$ is bicartesian closed (modeling $\top, \bot, \land, \lor, \to$ of $\mathbf{NJ}$ proofs) and we adjoin a natural isomorphism $d_A : \neg\neg A \xrightarrow{\sim} A$ to model classical $\mathrm{DNE}$. Prove that for every pair of objects $A, B$, $|\mathrm{Hom}_{\mathcal{C}}(A, B)| \le 1$—so $\mathcal{C}$ degenerates into a mere Boolean preorder, collapsing *all* classical proofs of the same theorem together! (Hint: use the initiality of $\mathbf{0} = \bot$ to show $\mathrm{Hom}(X, \mathbf{0})$ has at most one morphism.)
7. **`[T3]` (Affine vs. Linear Resource Separation)**: Formulate the Multiplicative-Implicational Linear Sequent Calculus ($\otimes, \multimap$ without Weakening or Contraction) and prove that $A \otimes (A \multimap B) \vdash B$ is derivable, whereas $A \otimes B \vdash A$ fails in Linear Logic yet succeeds in Affine Logic, and $A \vdash A \otimes A$ fails in both Linear and Affine Logic.
8. **`[T4-Open]` (Focused Polarized Proof Search & Subexponential Complexity)**: Investigate how Andreoli's polarity assignment ($+$ vs. $-$ shifts on atomics) alters the minimal cut-free proof size of the Pigeonhole Principle $\mathrm{PHP}_n^{n+1}$, and identify open bounds separating polarized focused calculi with analytic cuts from unrestricted Frege systems.

---

## Formal & Computational Anchors

The intuitionistic ($\mathbf{NJ}$) and classical ($\mathbf{NK}$) deductive calculi and core meta-theorems of this module are formalized as inductive judgment families in pure **Lean 4** inside [formal/LexNaturalis/Foundations/Deduction.lean](file:///c:/Users/charl/Lex-Naturalis/formal/LexNaturalis/Foundations/Deduction.lean). Crucially, we encode object-level proofs `ND Γ A` and `CND Γ A` as explicit data types *distinct* from Lean's ambient `Prop`, keeping metalanguage and object language cleanly separated:

| Prose Construct / Theorem | Lean 4 Declaration | Verification Role |
| :--- | :--- | :--- |
| Definition 2.2 ($\Gamma \vdash_{\mathbf{NJ}} A$) | `LexNaturalis.Foundations.Deduction.ND` | Inductive Natural Deduction judgment over `List (Form V)`. |
| Definition 2.2 ($\Gamma \vdash_{\mathbf{NK}} A$) | `LexNaturalis.Foundations.Deduction.CND` | Classical Natural Deduction judgment extending `ND` with `dne`. |
| Theorem 2.5(1) ($\Gamma \vdash_{\mathbf{NJ}} A \to A$) | `LexNaturalis.Foundations.Deduction.nd_id` | Constructive object-level identity derivation. |
| Lemma 2.3(1) (Context Weakening) | `LexNaturalis.Foundations.Deduction.nd_weaken` | Structural induction proving monotonicity $\Gamma \subseteq \Delta \implies (\Gamma \vdash A \to \Delta \vdash A)$. |
| Exercise 3(a) ($\Gamma \vdash_{\mathbf{NJ}} A \to \neg\neg A$) | `LexNaturalis.Foundations.Deduction.nd_double_neg_intro` | Intuitionistic double-negation unit derivation. |
| Lemma 2.3(2) ($\Gamma \vdash_{\mathbf{NJ}} \neg\neg(A \lor \neg A)$) | `LexNaturalis.Foundations.Deduction.nd_not_not_lem` | Machine-checked constructive proof of double-negated Excluded Middle. |
| Theorem 2.4 ($\mathrm{DNE} \implies \mathrm{LEM}$ in $\mathbf{NK}$) | `LexNaturalis.Foundations.Deduction.cnd_lem_of_dne` | Derives $A \lor \neg A$ in `CND` from lifted `nd_not_not_lem` + `CND.dne`. |
| Theorem 2.4 (Peirce's Law in $\mathbf{NK}$) | `LexNaturalis.Foundations.Deduction.cnd_peirce` | Derives $((A \to B) \to A) \to A$ inside `CND`. |
