import Mathlib

/- Finite arithmetic core only. Native Clifford entries, formal adjoints and
   the all-density implication are separately certified/proved in the note. -/
namespace NativeJohnRealForm

theorem scalar_slot_forced (l : ℝ) (h : l + 1 = 0) : l = -1 := by linarith

theorem density_witness (b0 b1 b2 b3 : ℝ) :
    (-1 / 4 : ℝ) ≠ -(b0 * 0 + b1 * 0 + b2 * 0 + b3 * 0) := by norm_num

theorem primary_minus_grade_one : (-1 : ℤ) ^ (1 * (1 + 1) / 2) = -1 := by norm_num

theorem primary_minus_grade_two : (-1 : ℤ) ^ (2 * (2 + 1) / 2) = -1 := by norm_num

theorem plus_grade_one : (-1 : ℤ) ^ (1 * (1 - 1) / 2) = 1 := by norm_num

#print axioms scalar_slot_forced
#print axioms density_witness
#print axioms primary_minus_grade_one
#print axioms primary_minus_grade_two
#print axioms plus_grade_one
end NativeJohnRealForm
