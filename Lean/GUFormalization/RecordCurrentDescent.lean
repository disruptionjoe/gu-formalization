import Mathlib

/-! Conditional algebraic current factorization only. Native Clifford matrices,
physical states and PDE boundary domains are certified elsewhere or remain open. -/
namespace GUFormalization.RecordCurrentDescent
variable {E V : Type*} [AddCommGroup E] [Module ℂ E]
  [AddCommGroup V] [Module ℂ V]

/-- Cotangent pullback gives the temporal current without selecting an adjoint. -/
theorem temporal_current (O : E →ₗ[ℂ] V) (eta : V →ₗ[ℂ] ℂ) (u : E) :
    (eta.comp O) u = eta (O u) := rfl

/-- Vanishing hidden-input response supplies a current decoder for every dual. -/
theorem flux_descent (O : E →ₗ[ℂ] V) (J : V →ₗ[ℂ] E)
    (A : E →ₗ[ℂ] E) (eta : V →ₗ[ℂ] ℂ)
    (h : ∀ u, O (A (u - J (O u))) = 0) (u : E) :
    eta (O (A u)) = eta (O (A (J (O u)))) := by
  have hh := h u
  simp only [map_sub] at hh
  exact congrArg eta (sub_eq_zero.mp hh)

/-- One exact hidden-current witness excludes any decoder, linear or nonlinear. -/
theorem hidden_current_obstruction (O : E →ₗ[ℂ] V)
    (A : E →ₗ[ℂ] E) (eta : V →ₗ[ℂ] ℂ) (w : E)
    (hw : O w = 0) (hc : eta (O (A w)) ≠ 0) :
    ¬ ∃ f : V → ℂ, ∀ u, eta (O (A u)) = f (O u) := by
  rintro ⟨f, hf⟩
  have hz := hf (0 : E)
  simp only [map_zero] at hz
  apply hc
  rw [hf w, hw, ← hz]
end GUFormalization.RecordCurrentDescent
