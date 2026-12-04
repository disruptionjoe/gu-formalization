import Mathlib

/-! Limited algebra for the blind-spot packet. No PDE, physical vacuum,
    observer instrument, or Einstein-frame equivalence is formalized here. -/
namespace GUFormalization.BlindSpot

theorem critical_unique (a D F : ℝ) (ha : a ≠ 0)
    (h : D - a * F = 0) : F = D / a := by
  apply (eq_div_iff ha).2
  nlinarith

theorem negative_scalar_mass (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    -(a / (6 * b)) < 0 := by
  exact neg_neg_of_pos (div_pos ha (by positivity))

theorem plateau_above (a D F : ℝ) (ha : 0 < a) (hD : 0 < D)
    (h : D / a ≤ F) : 0 < 2 * a * F - D := by
  have h' : D ≤ F * a := (div_le_iff₀ ha).1 h
  nlinarith

theorem static_residual_positive (F c a : ℝ)
    (hF : 0 < F) (hc : 0 < c) (ha : 0 < a) : 0 < F*c/(2*a) := by
  positivity

theorem tilted_principal_not_positive (s : ℝ) (hs : s < 0) : 1 / s < 0 := by
  exact one_div_neg.mpr hs

theorem lower_second_moment_positive (c : ℝ) :
    0 < (359 : ℝ)/384 + 3*c^2/8 := by positivity

end GUFormalization.BlindSpot
