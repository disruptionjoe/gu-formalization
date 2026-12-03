import Mathlib

/- Finite algebra only; no background or matter law is formalized here. -/
namespace GUFormalization.CosmologyOnshellMassive

theorem moment_bound (z : ℝ) (hz : z ≤ 1) :
    2912 / 235 ≤ 68 - (13068 / 235) * z := by linarith

theorem target_impossible (z : ℝ) (hz : z ≤ 1) :
    68 - (13068 / 235) * z ≠ 12 := by linarith

theorem forbidden_moment : (3290 : ℝ) / 3267 > 1 := by norm_num

theorem nec_rigidity (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : x + y = 0) : x = 0 ∧ y = 0 := by constructor <;> linarith

theorem dust_radiation_zero (d r : ℝ) (hd : 0 ≤ d) (hr : 0 ≤ r)
    (h : d + 4 / 3 * r = 0) : d = 0 ∧ r = 0 := by constructor <;> linarith

theorem required_stress_bound (z : ℝ) (hz : z ≤ 1) :
    23 / 6580 ≤ (1 - (3267 / 3290) * z) / 2 := by linarith

end GUFormalization.CosmologyOnshellMassive
