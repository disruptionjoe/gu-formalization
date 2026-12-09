import Mathlib

/-! Scalar separator and order core. Native Clifford/matrix and PDE proof in note. -/
namespace GUFormalization.CoupledLocalTangency

theorem positive_negative_square_contradiction (a b c : ℝ)
    (ha : 0 < a) (hb : 0 ≤ b) (hc : 0 < c) (square : b = -c*a) : False := by
  nlinarith

theorem tilt_constant_positive : (0:ℝ) < 1/2 := by norm_num
theorem trace_constant_positive : (0:ℝ) < 1/4 := by norm_num

theorem quadratic_source (e b u : ℝ) : (e*b)*(e*u)=e^2*(b*u) := by ring

theorem sourced_operator_order (e n dn q v : ℝ) :
  (n+e^2*dn*q)*(e*v)=e*n*v+e^3*dn*q*v := by ring

theorem negative_control_no_positive_diagonal (a d : ℝ)
    (ha : 0<a) (hd : 0<d) (commute : a+d=0) : False := by linarith
end GUFormalization.CoupledLocalTangency
