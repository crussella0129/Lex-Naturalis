/-
  Lex-Naturalis — Stratum I Formal Anchor
  Module: `logic.syntax-and-induction`
  File:   `formal/LexNaturalis/Foundations/Syntax.lean`

  Formalizes freely generated propositional formula syntax trees, structural
  catamorphisms (`size`, `depth`), and simultaneous variable substitution
  together with its monadic identity and composition invariants.
-/

namespace LexNaturalis.Foundations.Syntax

universe u v w

/-- Propositional object-language formula syntax parameterized by variable type `V`. -/
inductive Form (V : Type u) : Type u where
  | bot  : Form V
  | var  : V → Form V
  | neg  : Form V → Form V
  | conj : Form V → Form V → Form V
  | disj : Form V → Form V → Form V
  | imp  : Form V → Form V → Form V
  deriving Repr, DecidableEq

/-- Total AST node count (`size(φ) ≥ 1`). -/
def size {V : Type u} : Form V → Nat
  | .bot      => 1
  | .var _    => 1
  | .neg φ    => 1 + size φ
  | .conj φ ψ => 1 + size φ + size ψ
  | .disj φ ψ => 1 + size φ + size ψ
  | .imp φ ψ  => 1 + size φ + size ψ

/-- Parse-tree height (`depth(φ)`). -/
def depth {V : Type u} : Form V → Nat
  | .bot      => 0
  | .var _    => 0
  | .neg φ    => 1 + depth φ
  | .conj φ ψ => 1 + max (depth φ) (depth ψ)
  | .disj φ ψ => 1 + max (depth φ) (depth ψ)
  | .imp φ ψ  => 1 + max (depth φ) (depth ψ)

/-- Simultaneous variable substitution homomorphism (`σ̂ : Form V → Form W`). -/
def subst {V : Type u} {W : Type v} (σ : V → Form W) : Form V → Form W
  | .bot      => .bot
  | .var p    => σ p
  | .neg φ    => .neg (subst σ φ)
  | .conj φ ψ => .conj (subst σ φ) (subst σ ψ)
  | .disj φ ψ => .disj (subst σ φ) (subst σ ψ)
  | .imp φ ψ  => .imp (subst σ φ) (subst σ ψ)

/-- Every formula syntax tree contains at least one node. -/
theorem size_pos {V : Type u} (φ : Form V) : 1 ≤ size φ := by
  cases φ with
  | bot => exact Nat.le_refl 1
  | var _ => exact Nat.le_refl 1
  | neg a => exact Nat.le_add_right 1 (size a)
  | conj a b =>
    exact Nat.le_trans (Nat.le_add_right 1 (size a)) (Nat.le_add_right (1 + size a) (size b))
  | disj a b =>
    exact Nat.le_trans (Nat.le_add_right 1 (size a)) (Nat.le_add_right (1 + size a) (size b))
  | imp a b =>
    exact Nat.le_trans (Nat.le_add_right 1 (size a)) (Nat.le_add_right (1 + size a) (size b))

/-- Parse-tree depth is strictly bounded by total syntactic size (`depth φ + 1 ≤ size φ`). -/
theorem depth_le_size {V : Type u} (φ : Form V) : depth φ + 1 ≤ size φ := by
  induction φ with
  | bot => exact Nat.le_refl 1
  | var _ => exact Nat.le_refl 1
  | neg a ih =>
    simp [depth, size]
    omega
  | conj a b iha ihb =>
    simp [depth, size]
    omega
  | disj a b iha ihb =>
    simp [depth, size]
    omega
  | imp a b iha ihb =>
    simp [depth, size]
    omega

/-- Monad identity law for simultaneous substitution: `subst Form.var φ = φ`. -/
theorem subst_var_id {V : Type u} (φ : Form V) : subst Form.var φ = φ := by
  induction φ with
  | bot => rfl
  | var _ => rfl
  | neg a ih => simp [subst, ih]
  | conj a b iha ihb => simp [subst, iha, ihb]
  | disj a b iha ihb => simp [subst, iha, ihb]
  | imp a b iha ihb => simp [subst, iha, ihb]

/-- Monad associativity / composition law for simultaneous substitution. -/
theorem subst_comp {V : Type u} {W : Type v} {U : Type w}
    (σ : V → Form W) (τ : W → Form U) (φ : Form V) :
    subst τ (subst σ φ) = subst (fun v => subst τ (σ v)) φ := by
  induction φ with
  | bot => rfl
  | var _ => rfl
  | neg a ih => simp [subst, ih]
  | conj a b iha ihb => simp [subst, iha, ihb]
  | disj a b iha ihb => simp [subst, iha, ihb]
  | imp a b iha ihb => simp [subst, iha, ihb]

end LexNaturalis.Foundations.Syntax
