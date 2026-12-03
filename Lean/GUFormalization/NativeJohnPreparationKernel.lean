import Mathlib

/-! Scalar sign/variation core only. Native matrices, similarity theorem,
Gaussian integration and the operator-domain argument are not formalized. -/
namespace GUFormalization.NativeJohnPreparationKernel

theorem packet_trace_positive (eta : ℝ) (h : 0 < eta) :
    0 < (492032 : ℝ) * eta ^ 2 := by positivity

theorem packet_skew_trace_contradiction (eta q : ℝ) (h : 0 < eta)
    (hp : (492032 : ℝ) * eta ^ 2 ≤ q) (hn : q ≤ 0) : False := by
  have hh := packet_trace_positive eta h
  linarith

theorem positive_limit_margin (L q : ℝ) (hL : 0 < L)
    (hclose : |q - L| < L / 2) : 0 < q := by
  have h := (abs_lt.mp hclose).1
  linarith

theorem branch_diagonal_cancellation (d : ℂ) : d + (-d) = 0 := by ring

theorem hermitian_branch_forces_skew (d : ℂ)
    (h : d = star (-d)) : d + star d = 0 := by
  simpa using (eq_neg_iff_add_eq_zero.mp (by simpa using h : d = -star d))

end GUFormalization.NativeJohnPreparationKernel
#print axioms GUFormalization.NativeJohnPreparationKernel.packet_skew_trace_contradiction
#print axioms GUFormalization.NativeJohnPreparationKernel.positive_limit_margin
#print axioms GUFormalization.NativeJohnPreparationKernel.hermitian_branch_forces_skew
