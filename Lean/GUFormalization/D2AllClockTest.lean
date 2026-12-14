import Mathlib
/- Limited scalar controls only, not the full tensor or interpolation proof. -/
namespace GUFormalization.D2AllClockTest
example : (35 : Nat) * 21 = 735 := by norm_num
example : (16 : ℚ) / 21 * (3/8) + (128 : ℚ)/567 * (243/32) - 2 = 0 := by norm_num
example : (16 : ℚ)/21 * (-1/2) + (128 : ℚ)/567 * (-375/16) + 4/3 = -820/189 := by norm_num
example : (128 : ℚ)/567 * (111/20) - 2/15 = 1058/945 := by norm_num
example : -(820 : ℚ)/189*(1/64)+(1058 : ℚ)/945*(1/64)^2 = -14519/215040 := by norm_num
example : -(14519 : ℚ)/215040 ≠ 0 := by norm_num
example : -(39 : ℚ)/2 * (-(14519 : ℚ)/215040) = 188747/143360 := by norm_num
example : (16 : ℚ) < 64 := by norm_num
end GUFormalization.D2AllClockTest
