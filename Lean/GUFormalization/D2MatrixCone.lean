import Mathlib

/-! Limited cone fragment. Native matrices, Haar/full-support argument and the
21-dimensional rational span certificate are not formalized in this file. -/
namespace GUFormalization.D2MatrixCone

theorem balance_alpha :
    (16 / 21 : ℚ) * (1 / 8) + (128 / 567) * (1053 / 640) - 7 / 15 = 0 := by
  norm_num

theorem balance_beta :
    (16 / 21 : ℚ) * 0 + (128 / 567) * (189 / 640) - 1 / 15 = 0 := by
  norm_num

theorem weights_positive : (0 : ℚ) < 16 / 21 ∧ (0 : ℚ) < 128 / 567 := by
  norm_num

theorem balanced_nonnegative_vanish (a b c : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : (16 / 21 : ℝ) * a + (128 / 567) * b + c = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  constructor
  · linarith
  constructor <;> linarith

theorem invariant_functional_zero (x y : ℝ)
    (h0 : (1 / 8 : ℝ) * x = 0)
    (h1 : (1053 / 640 : ℝ) * x + (189 / 640) * y = 0) :
    x = 0 ∧ y = 0 := by
  constructor <;> linarith

end GUFormalization.D2MatrixCone
