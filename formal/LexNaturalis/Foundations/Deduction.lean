/-
  Lex-Naturalis — Stratum I Formal Anchor
  Module: `logic.deductive-systems`
  File:   `formal/LexNaturalis/Foundations/Deduction.lean`

  Encodes object-language Intuitionistic (`ND`, NJ) and Classical (`CND`, NK)
  Natural Deduction calculi independently of Lean's ambient meta-logic, and
  proves weakening, constructive double-negated LEM (`¬¬(A ∨ ¬A)`), classical
  LEM from DNE, and Peirce's Law.
-/

import LexNaturalis.Foundations.Syntax

namespace LexNaturalis.Foundations.Deduction

open LexNaturalis.Foundations.Syntax

universe u

/-- Syntactic negation abbreviation `¬A := A → ⊥` (Definition 2.2). -/
abbrev lnot {V : Type u} (A : Form V) : Form V := Form.imp A Form.bot

/-- Intuitionistic Gentzen Natural Deduction judgment (`Γ ⊢_NJ A`). -/
inductive ND {V : Type u} : List (Form V) → Form V → Prop where
  | hyp    {Γ A}     (h : A ∈ Γ) : ND Γ A
  | impI   {Γ A B}   (h : ND (A :: Γ) B) : ND Γ (.imp A B)
  | impE   {Γ A B}   (h1 : ND Γ (.imp A B)) (h2 : ND Γ A) : ND Γ B
  | conjI  {Γ A B}   (h1 : ND Γ A) (h2 : ND Γ B) : ND Γ (.conj A B)
  | conjEL {Γ A B}   (h : ND Γ (.conj A B)) : ND Γ A
  | conjER {Γ A B}   (h : ND Γ (.conj A B)) : ND Γ B
  | disjIL {Γ A B}   (h : ND Γ A) : ND Γ (.disj A B)
  | disjIR {Γ A B}   (h : ND Γ B) : ND Γ (.disj A B)
  | disjE  {Γ A B C} (h : ND Γ (.disj A B)) (hl : ND (A :: Γ) C) (hr : ND (B :: Γ) C) : ND Γ C
  | botE   {Γ A}     (h : ND Γ .bot) : ND Γ A

/-- Classical Gentzen Natural Deduction judgment (`Γ ⊢_NK A`), adjoining `dne`. -/
inductive CND {V : Type u} : List (Form V) → Form V → Prop where
  | hyp    {Γ A}     (h : A ∈ Γ) : CND Γ A
  | impI   {Γ A B}   (h : CND (A :: Γ) B) : CND Γ (.imp A B)
  | impE   {Γ A B}   (h1 : CND Γ (.imp A B)) (h2 : CND Γ A) : CND Γ B
  | conjI  {Γ A B}   (h1 : CND Γ A) (h2 : CND Γ B) : CND Γ (.conj A B)
  | conjEL {Γ A B}   (h : CND Γ (.conj A B)) : CND Γ A
  | conjER {Γ A B}   (h : CND Γ (.conj A B)) : CND Γ B
  | disjIL {Γ A B}   (h : CND Γ A) : CND Γ (.disj A B)
  | disjIR {Γ A B}   (h : CND Γ B) : CND Γ (.disj A B)
  | disjE  {Γ A B C} (h : CND Γ (.disj A B)) (hl : CND (A :: Γ) C) (hr : CND (B :: Γ) C) : CND Γ C
  | botE   {Γ A}     (h : CND Γ .bot) : CND Γ A
  | dne    {Γ A}     (h : CND Γ (lnot (lnot A))) : CND Γ A

/-- Constructive object-level identity theorem: `Γ ⊢_NJ A → A`. -/
theorem nd_id {V : Type u} (Γ : List (Form V)) (A : Form V) : ND Γ (.imp A A) :=
  ND.impI (ND.hyp (.head Γ))

/-- Admissibility of structural context weakening in `NJ` (Lemma 2.3(1)). -/
theorem nd_weaken {V : Type u} {Γ Δ : List (Form V)} {C : Form V}
    (h : ND Γ C) (hsub : ∀ X, X ∈ Γ → X ∈ Δ) : ND Δ C := by
  induction h generalizing Δ with
  | hyp hmem =>
    exact ND.hyp (hsub _ hmem)
  | @impI Γ₀ A B _ ih =>
    apply ND.impI
    apply ih
    intro X hX
    cases hX with
    | head _ => exact .head Δ
    | tail _ hX' => exact .tail A (hsub X hX')
  | impE _ _ ih1 ih2 =>
    exact ND.impE (ih1 hsub) (ih2 hsub)
  | conjI _ _ ih1 ih2 =>
    exact ND.conjI (ih1 hsub) (ih2 hsub)
  | conjEL _ ih =>
    exact ND.conjEL (ih hsub)
  | conjER _ ih =>
    exact ND.conjER (ih hsub)
  | disjIL _ ih =>
    exact ND.disjIL (ih hsub)
  | disjIR _ ih =>
    exact ND.disjIR (ih hsub)
  | @disjE Γ₀ A B C₀ _ _ _ ih ihl ihr =>
    apply ND.disjE (ih hsub)
    · apply ihl
      intro X hX
      cases hX with
      | head _ => exact .head Δ
      | tail _ hX' => exact .tail A (hsub X hX')
    · apply ihr
      intro X hX
      cases hX with
      | head _ => exact .head Δ
      | tail _ hX' => exact .tail B (hsub X hX')
  | botE _ ih =>
    exact ND.botE (ih hsub)

/-- Double-negation introduction in `NJ`: `Γ ⊢_NJ A → ¬¬A`. -/
theorem nd_double_neg_intro {V : Type u} (Γ : List (Form V)) (A : Form V) :
    ND Γ (.imp A (lnot (lnot A))) :=
  ND.impI (ND.impI (ND.impE
    (ND.hyp (.head (A :: Γ)))
    (ND.hyp (.tail (lnot A) (.head Γ)))))

/-- Double-negated Excluded Middle holds constructively in pure `NJ` (Lemma 2.3(2)):
    `Γ ⊢_NJ ¬¬(A ∨ ¬A)`. -/
theorem nd_not_not_lem {V : Type u} (Γ : List (Form V)) (A : Form V) :
    ND Γ (lnot (lnot (.disj A (lnot A)))) := by
  let M := Form.disj A (lnot A)
  let Γ₁ := lnot M :: Γ
  have h_not_A : ND Γ₁ (lnot A) :=
    ND.impI (ND.impE
      (ND.hyp (.tail A (.head Γ)))
      (ND.disjIL (ND.hyp (.head Γ₁))))
  exact ND.impI (ND.impE (ND.hyp (.head Γ)) (ND.disjIR h_not_A))

/-- Sound inclusion of intuitionistic derivations into classical derivations (`NJ ⊆ NK`). -/
theorem CND.ofND {V : Type u} {Γ : List (Form V)} {A : Form V} (h : ND Γ A) : CND Γ A := by
  induction h with
  | hyp hmem => exact CND.hyp hmem
  | impI _ ih => exact CND.impI ih
  | impE _ _ ih1 ih2 => exact CND.impE ih1 ih2
  | conjI _ _ ih1 ih2 => exact CND.conjI ih1 ih2
  | conjEL _ ih => exact CND.conjEL ih
  | conjER _ ih => exact CND.conjER ih
  | disjIL _ ih => exact CND.disjIL ih
  | disjIR _ ih => exact CND.disjIR ih
  | disjE _ _ _ ih ihl ihr => exact CND.disjE ih ihl ihr
  | botE _ ih => exact CND.botE ih

/-- Derivation of Law of Excluded Middle from DNE in `NK` (Theorem 2.4). -/
theorem cnd_lem_of_dne {V : Type u} (Γ : List (Form V)) (A : Form V) :
    CND Γ (.disj A (lnot A)) :=
  CND.dne (CND.ofND (nd_not_not_lem Γ A))

/-- Derivation of Peirce's Law `((A → B) → A) → A` in `NK` (Theorem 2.4). -/
theorem cnd_peirce {V : Type u} (Γ : List (Form V)) (A B : Form V) :
    CND Γ (.imp (.imp (.imp A B) A) A) := by
  let P := Form.imp (.imp A B) A
  let Γ₁ := P :: Γ
  apply CND.impI
  apply CND.disjE (cnd_lem_of_dne Γ₁ A)
  · exact CND.hyp (.head Γ₁)
  · have h_imp_AB : CND (lnot A :: Γ₁) (.imp A B) :=
      CND.impI (CND.botE (CND.impE
        (CND.hyp (.tail A (.head Γ₁)))
        (CND.hyp (.head (lnot A :: Γ₁)))))
    have hP : CND (lnot A :: Γ₁) P :=
      CND.hyp (.tail (lnot A) (.head Γ))
    exact CND.impE hP h_imp_AB

end LexNaturalis.Foundations.Deduction
