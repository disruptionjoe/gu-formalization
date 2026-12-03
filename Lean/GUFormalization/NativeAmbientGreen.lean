import Mathlib

/- Finite arithmetic core of the ambient Green obstruction only.
   Geometry, native Clifford matrices and integration by parts are NOT
   formalized here; see the exact probe and written differential proof. -/
namespace NativeAmbientGreen

theorem weighted_trace_cancellation : (2 : ℚ) + (-2) = 0 := by norm_num

theorem mean_coordinate : (-2 : ℚ) / (-4) = 1 / 2 := by norm_num

theorem general_trace_cancellation (t : ℝ) : -t + t = 0 := by ring

theorem retained_defect : (0 : ℚ) - 1 / 4 + (2 + (-2)) * 0 = -1 / 4 := by norm_num

theorem retained_defect_nonzero : (-1 / 4 : ℚ) ≠ 0 := by norm_num

#print axioms weighted_trace_cancellation
#print axioms mean_coordinate
#print axioms general_trace_cancellation
#print axioms retained_defect
#print axioms retained_defect_nonzero
end NativeAmbientGreen
