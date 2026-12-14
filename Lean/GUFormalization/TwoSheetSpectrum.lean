import Mathlib

/-! Limited scalar safeguards for the spectral certificate. Matrix assembly,
Neumann inverse theorem and Gershgorin counting are not formalized here. -/
namespace GUFormalization.TwoSheetSpectrum

lemma positive_disk {x c r : ℝ} (h : |x-c| ≤ r) (hr : r < c) : 0 < x := by
  have hlow := (abs_le.mp h).1
  linarith

lemma inverse_denominator {rho : ℝ} (h : rho < 1) : 0 < 1-rho := by
  linarith

lemma first_rectangle_positive {x : ℝ} (h : (109:ℝ)/100 < x) : 0 < x := by
  linarith

lemma returning_rectangle_positive {x : ℝ} (h : (9:ℝ)/2 < x) : 0 < x := by
  linarith

end GUFormalization.TwoSheetSpectrum
