import Mathlib

/- Finite algebra only. Analytic IFT, shooting, full Clifford closure and
Floquet arguments are supplied in the report, not certified by this file. -/
namespace GUFormalization.JohnNonlinearFamily

theorem algebraic_jacobian_nonzero : (12 : ℝ)^2 ≠ 0 := by norm_num

theorem noncritical_integer_nonresonance (n : ℕ) (hn : 1 ≤ n) :
    (12 : ℝ) * (n : ℝ)^2 ≠ 1 := by
  have h : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  nlinarith [sq_nonneg ((n : ℝ) - 1)]

theorem reduced_spectrum_identity (x : ℝ) :
    (x^2 + 1) * (x^2 + 1/12) * (x^2 - 1) =
      (x-1)*(x+1)*(x^2+1)*(12*x^2+1)/12 := by ring

theorem shooting_amplitude_normalization :
    (9104 / 235 : ℝ) / 24^2 = 569 / 8460 := by norm_num

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem kernel_derivative_drops (A : V →ₗ[ℝ] V) (v w : V)
    (hw : A w = 0) : A (v+w) = A v := by rw [map_add, hw, add_zero]

end GUFormalization.JohnNonlinearFamily
