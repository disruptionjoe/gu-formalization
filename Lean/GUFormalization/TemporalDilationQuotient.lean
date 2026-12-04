import Mathlib
/-! Finite algebra supporting the orbit/measure report. Properness, action
 variation, phase space and physical gauge interpretation are not formalized. -/
namespace GUFormalization.TemporalDilationQuotient

theorem determinant_freeness (r d : ℝ) (hr : 0 < r) (hd : d ≠ 0)
    (h : r^2 * d = d) : r = 1 := by
  have hq : r^2 = 1 := mul_right_cancel₀ hd (by simpa using h)
  nlinarith

theorem relative_density_not_invariant (r m : ℝ) (hr : r ≠ 1) (hm : m ≠ 0) :
    r * m ≠ m := by
  intro h
  apply hr
  exact mul_right_cancel₀ hm (by simpa using h)

theorem gram_discrepancy (q : ℝ) :
    (2-q^4)^2-(2-q^2)^4 = 4*(q^2-1)^2*(2*q^2-3) := by ring

theorem leading_weight_residual (h : ℝ) (hh : h ≠ 0) :
    h / 2 * (-99 : ℝ) ≠ 0 := by
  exact mul_ne_zero (div_ne_zero hh (by norm_num)) (by norm_num)

theorem joint_base_character_cancellation (r : ℝ) (hr : r ≠ 0) :
    r * (1/r) = 1 := by field_simp

end GUFormalization.TemporalDilationQuotient
