import Mathlib

/- Finite algebra/inequality certificates only. No ODE-family or GU theorem. -/
namespace GUFormalization.CosmologyAdmissionRoll

theorem moment_growth_upper (g : ℝ) (hg : 0 < g)
    (hm : g * (g + 3) ≤ 13068 / 3995) : g < 6 / 7 := by
  by_contra hn
  have h : 0 ≤ g - 6 / 7 := by linarith
  have hp : 0 ≤ g + 27 / 7 := by linarith
  nlinarith [mul_nonneg h hp]

theorem mismatch_identity (g : ℝ) :
    (-2 - 2 * g) * (-1 - 2 * g) - (68 - 17 * g * (g + 3))
      = 3 * (7 * g ^ 2 + 19 * g - 22) := by ring

theorem mismatch_strict (g : ℝ) (hg : 0 < g) (hu : g < 6 / 7) :
    3 * (7 * g ^ 2 + 19 * g - 22) < -12 / 7 := by
  have ha : 0 < 6 / 7 - g := by linarith
  have hb : 0 < 7 * g + 25 := by linarith
  nlinarith [mul_pos ha hb]

theorem first_friction_variation_zero (A q : ℝ) (hq : 12 < q)
    (h : A * q * (6 - q) = 0) : A = 0 := by
  have hq0 : q ≠ 0 := by linarith
  have h60 : 6 - q ≠ 0 := by linarith
  exact (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_right h60)).resolve_right hq0

theorem distinct_forcing_powers (g : ℝ) (hg : 0 < g) (hr : g ≠ 1 / 2) :
    -4 - 2*g ≠ -4 ∧ -4 - 2*g ≠ -5 := by
  constructor
  · intro h; linarith
  · intro h; apply hr; linarith

theorem resonance_coefficient : (6 : ℝ) - 153 / 4 = -129 / 4 := by norm_num

theorem nonzero_residual (K C : ℝ) (hK : K ≠ 0) (hC : C < -12 / 7) :
    K * C ≠ 0 := by
  apply mul_ne_zero hK
  linarith

end GUFormalization.CosmologyAdmissionRoll
