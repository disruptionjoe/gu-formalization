-- Limited exact arithmetic, not a formalization of connectedness or full D2.
namespace GUFormalization.D2SignClosure
theorem strip_constant : (15 : Int)^2 - 8^2 * 3 = 33 := by decide
theorem lower_above_one_control : (14 : Int)^2 > 8^2 * 3 := by decide
theorem parameter_sum : (11 : Int) + 10 + 1 = 22 := by decide
theorem strip_control : (22 : Int)^2 - 30*22 + 33 = -143 := by decide
theorem determinant_control : (10 - 1 : Int)^2 * 143 = 11583 := by decide
theorem t1_control_negative : (-665820 : Int) < 0 := by decide
theorem t2_control_positive : (47628 : Int) > 0 := by decide
end GUFormalization.D2SignClosure
