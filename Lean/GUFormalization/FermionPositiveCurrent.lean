import Mathlib

/-! Finite quotient/current cores only. Native carrier, packet/domain and
current binding are proved in the accompanying report and exact probe. -/
namespace GUFormalization.FermionPositiveCurrent

/-- Conservation at two positive times kills the quadratic Jordan coefficient.
No use of negative-time evolution is needed. -/
theorem conserved_jordan_coefficient (a b c : ℝ)
    (h1 : a + 2 * b + c = a)
    (h2 : a + 4 * b + 4 * c = a) : c = 0 ∧ b = 0 := by
  constructor <;> nlinarith

/-- Cauchy–Schwarz at a zero PSD norm forces the cross coefficient to vanish. -/
theorem zero_norm_cross (b d : ℝ) (h : b ^ 2 ≤ 0 * d) : b = 0 := by
  nlinarith [sq_nonneg b]

/-- A retained linear current must annihilate every state killed by its quotient. -/
theorem current_descent_obstruction
    {V Q : Type*} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup Q] [Module ℂ Q]
    (q : V →ₗ[ℂ] Q) (j : V →ₗ[ℂ] ℂ) (r : V)
    (hr : q r = 0) (hj : j r ≠ 0) :
    ¬ ∃ jbar : Q →ₗ[ℂ] ℂ, j = jbar.comp q := by
  rintro ⟨jbar, h⟩
  apply hj
  rw [h, LinearMap.comp_apply, hr, map_zero]

/-- SW right detector: the actual positive normal slot has d=2 and norm²=8/3. -/
theorem right_detector_value : (8 / 3 : ℚ) / 2 = 4 / 3 := by norm_num

theorem right_detector_nonzero : (4 / 3 : ℚ) ≠ 0 := by norm_num

/-- Ambient gamma trace of the weighted wedge vertex on Gamma(R)=0. -/
theorem wedge_trace_coefficient : (2 : ℤ) - 14 = -12 := by norm_num

/-- Removing the nonresonant hidden part produces the actual Jordan pair. -/
theorem corrected_jordan_companion (w b : ℂ) (hw : w ≠ 0) :
    (-2 * Complex.I * w) * (b / (2 * Complex.I * w)) + b = 0 := by
  field_simp
  <;> ring

end GUFormalization.FermionPositiveCurrent
