import Mathlib
/- Limited real scalar margin lemma. Native Clifford arithmetic, analytic ODE
   reconstruction and uniform error bound remain in the exact probe/written proof. -/
namespace GUFormalization.D2NullSpan

theorem exact_gap (a b c : ℝ) :
    (22/3 : ℝ) * (a^2+b^2+c^2) ≤ 8*a^2+(22/3)*b^2+8*c^2 := by
  nlinarith [sq_nonneg a, sq_nonneg c]

theorem perturbation_nonzero (a b c err : ℝ)
    (hn : 0 < a^2+b^2+c^2)
    (he : err ≤ (11/3 : ℝ)*(a^2+b^2+c^2)) :
    -8*a^2-(22/3)*b^2-8*c^2+err < 0 := by
  have hg := exact_gap a b c
  nlinarith

end GUFormalization.D2NullSpan
