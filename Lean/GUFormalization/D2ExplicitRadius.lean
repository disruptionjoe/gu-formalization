-- Denominator-cleared rational margins only, not a formalization of the D2 theorem.
namespace GUFormalization.D2ExplicitRadius
-- 1 - (63/6)(1/4)^2 = 11/32: multiply by 96.
theorem inverse_radius_margin : (96 : Int) - 63 = 3 * 11 := by decide
-- The margin is strictly positive.
theorem inverse_radius_margin_positive : (0 : Int) < 11 := by decide
-- (1/6)/(1-(3/2)(1/6)) = 2/9: denominator-cleared.
theorem metric_radius_reduction : (1 : Int) * 12 * 9 = 2 * 6 * 9 := by decide
-- 2/9 < 1/4.
theorem metric_inside_inverse_radius : (2 : Int) * 4 < 9 := by decide
-- At radius1/3 the sufficient margin 1-(21/2)/9 is negative.
theorem larger_radius_estimate_fails : (2 : Int) * 9 < 21 := by decide
end GUFormalization.D2ExplicitRadius
