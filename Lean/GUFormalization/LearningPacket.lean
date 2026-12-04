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

-- Geometry coefficient checks only; Koszul geometry is not formalized here.
theorem bending_coefficient_nonzero (sigma a : ℝ) (hs : sigma ≠ 0) (ha : a ≠ 0) :
    -(1 : ℝ) / (2 * sigma * a) ≠ 0 := by
  exact div_ne_zero (by norm_num) (mul_ne_zero (mul_ne_zero (by norm_num) hs) ha)

theorem dilation_character (n : ℤ) : (n + 1) - n = 1 := by omega

-- Scalar end of the standard positive-symmetrizer contradiction.
theorem negative_square_no_positive (x y c : ℝ) (hx : 0 ≤ x)
    (hy : 0 < y) (hc : 0 < c) (he : x = -c * y) : False := by
  have hcy : 0 < c * y := mul_pos hc hy
  nlinarith

end LearningPacket
