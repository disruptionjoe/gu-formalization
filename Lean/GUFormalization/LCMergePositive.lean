import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Limited scalar core. The Python certificate supplies C²v=v/8 and the
Hermitian identity. This file does not formalize the Clifford matrices. -/
namespace GUFormalization.LCMergePositive

theorem positive_square_obstruction (a b : ℝ)
    (ha : 0 < a) (hb : 0 ≤ b) (h : 8 * b + a = 0) : False := by
  linarith

theorem skew_square_contradiction (a b : ℝ)
    (ha : 0 < a) (hb : 0 ≤ b) (h : b = -(1 / 8 : ℝ) * a) : False := by
  linarith

theorem quotient_dimension : 6 * 128 = 768 := by decide
theorem real_square_rank : 2 * 128 = 256 := by decide
theorem due_slot : 415 % 4 = 3 := by decide
end GUFormalization.LCMergePositive
