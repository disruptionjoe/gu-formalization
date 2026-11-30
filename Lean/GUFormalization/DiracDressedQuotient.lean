import Mathlib

/-! Finite algebra and scalar contraction-budget core. Native Clifford identities
and interval eigenpair certificates are external, not proved by this file.
No physical inner product, continuum limit or PDE result is asserted. -/
namespace GUFormalization.DiracDressedQuotient

section Algebra
variable {K E R Q : Type*} [Field K]
variable [AddCommGroup E] [Module K E]
variable [AddCommGroup R] [Module K R]
variable [AddCommGroup Q] [Module K Q]

theorem right_inverse_onto (O : E →ₗ[K] R) (J : R →ₗ[K] E)
    (h : ∀ x, O (J x) = x) : Function.Surjective O := by
  intro x
  exact ⟨J x, h x⟩

theorem closure_iterate (O : E →ₗ[K] R) (M : E →ₗ[K] E)
    (A : R →ₗ[K] R) (h : ∀ x, O (M x) = A (O x)) (n : ℕ) (x : E) :
    O ((M : E → E)^[n] x) = (A : R → R)^[n] (O x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [Function.iterate_succ_apply', h, ih]

theorem hidden_feedback_prevents_descent (q : E →ₗ[K] Q)
    (V : E →ₗ[K] E) (x : E) (hidden : q x = 0) (visible : q (V x) ≠ 0) :
    ¬ ∃ D : Q →ₗ[K] Q, ∀ y, q (V y) = D (q y) := by
  rintro ⟨D, h⟩
  apply visible
  rw [h, hidden, map_zero]

theorem record_readout (O : E →ₗ[K] R) (F : E →ₗ[K] Q)
    (f : R →ₗ[K] Q) (h : ∀ x, f (O x) = F x) (x : E) :
    f (O x) = F x := h x
end Algebra

theorem inverse_error_budget (q b : ℝ) (hq : 0 ≤ q)
    (hqu : q ≤ 1/100000) (hb : b ≤ 1/(10:ℝ)^34) :
    q < 1 ∧ b + q * (1/(10:ℝ)^12) < 1/(10:ℝ)^12 := by
  constructor <;> nlinarith

theorem separated_output_no_cancellation {n : ℕ} (x y : Fin n → ℂ)
    (i : Fin n) (hx : x i ≠ 0) (hy : y i = 0) : x + y ≠ 0 := by
  intro h
  have he := congrFun h i
  simp only [Pi.add_apply, Pi.zero_apply, hy, add_zero] at he
  exact hx he

end GUFormalization.DiracDressedQuotient
