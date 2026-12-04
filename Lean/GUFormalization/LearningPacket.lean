import Mathlib

namespace LearningPacket
-- Finite algebra only: not a formalization of the action or boundary PDE.
theorem coefficient_nonzero (x : ℝ) (h : x ≠ 0) : (102 : ℝ) * x ≠ 0 :=
  mul_ne_zero (by norm_num) h

theorem trace_coefficient_nonzero (x : ℝ) (h : x ≠ 0) : (99 : ℝ) * x ≠ 0 :=
  mul_ne_zero (by norm_num) h

theorem conormal_determinant_positive : (0 : ℝ) < 99 * 102 ^ 9 := by norm_num

theorem compatibility_not_identity (c : ℝ) : ∃ p : ℝ, -p + c ≠ 0 := by
  refine ⟨c + 1, ?_⟩
  linarith

end LearningPacket
