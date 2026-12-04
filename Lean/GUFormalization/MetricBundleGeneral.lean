import Mathlib
namespace MetricBundleGeneral
-- Coefficient consequences only, not formal differential geometry or operator assembly.
theorem negative_square_obstruction (normNv normv s : ℝ)
    (hn : 0 ≤ normNv) (hv : 0 < normv) (hs : s < 0)
    (he : normNv = normv / s) : False := by
  have : normv / s < 0 := div_neg_of_pos_of_neg hv hs
  linarith

theorem trace_parameter (n l : ℝ) (hn : n ≠ 0) :
    1/n-l=(1-n*l)/n := by field_simp

theorem mean_curvature_dual (n l sigma : ℝ)
    (hs : sigma ≠ 0) (hd : 1-n*l ≠ 0) :
    sigma*(1-n*l)*(-1/(2*sigma*(1-n*l))) = -1/2 := by
  field_simp

theorem dimension_split (n : ℕ) (hn : 2 ≤ n) :
    n*(n+1) = 2*(n-1)+n*(n-1)+2 := by
  have h : n - 1 + 1 = n := Nat.sub_add_cancel (by omega)
  nlinarith

theorem density_character (n : ℤ) : (n+1)-n=1 := by omega
end MetricBundleGeneral
