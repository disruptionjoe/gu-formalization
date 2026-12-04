import Mathlib
/-! Finite algebra controls. No functional boundary-domain, charge or positivity
 theorem is asserted by these lemmas. -/
namespace GUFormalization.BoundaryPhaseSpace

-- A symmetric Hessian cannot alter the antisymmetric curl coefficient.
theorem exact_counterterm_preserves_curl (c b12 b21 : ℝ) (h : b12 = b21) :
    c + b12 - b21 = c := by rw [h]; ring

theorem nonzero_curl_survives (c b12 b21 : ℝ) (hc : c ≠ 0)
    (h : b12 = b21) : c + b12 - b21 ≠ 0 := by
  simpa [exact_counterterm_preserves_curl c b12 b21 h] using hc

-- Product-rule bookkeeping for a second-jet Green concomitant.
theorem second_jet_green (f f' f'' g g' h p p' p'' : ℝ) :
    f * p'' + g * p' + h * p =
      (f' * p' + f * p'' + (g' - f'') * p + (g - f') * p') +
      (h - g' + f'') * p := by ring

-- The mixed-sign principal control is neither positive nor elliptic.
theorem mixed_principal_values :
    (1 : ℝ)^2 - 0^2 = 1 ∧
    (0 : ℝ)^2 - 1^2 = -1 ∧
    (1 : ℝ)^2 - 1^2 = 0 := by norm_num

end GUFormalization.BoundaryPhaseSpace
