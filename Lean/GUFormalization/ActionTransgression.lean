import Mathlib
/-! Limited exact coefficient checks. Exterior differential/trace identities are
proved in the report and independently checked in the free graded-algebra probe. -/
namespace GUFormalization.ActionTransgression

theorem half_transgression (f u v : ℝ) :
  (2*f+u+(2/3)*v)/2 = f+u/2+v/3 := by ring

theorem path_primitive_endpoint (f u v : ℝ) :
  (f*1+u*1^2/2+v*1^3/3)-(f*0+u*0^2/2+v*0^3/3)
    = f+u/2+v/3 := by ring

theorem odd_insertion_sign (a b w : ℝ) (h : w = -a-b) : -w = a+b := by linarith

theorem weighted_descent_rearrangement (d q r : ℝ) (h : d = -q+r) :
  q = r-d := by linarith

theorem dimension14_cubic : (2:ℚ)/3*6=4 := by norm_num

theorem dimension14_scaling_variation : (3:ℚ)*(2/3)*6=12 := by norm_num

theorem residual_boundary_coefficient (lam e b : ℝ) (hl : lam ≠ 0) (he : e ≠ 0) :
  -2*b*lam*e=0 ↔ b=0 := by
  constructor
  · intro h
    have hc : (-2:ℝ)*lam*e ≠ 0 := mul_ne_zero (mul_ne_zero (by norm_num) hl) he
    have hx : b*((-2)*lam*e)=0 := by nlinarith [h]
    exact (mul_eq_zero.mp hx).resolve_right hc
  · intro h; simp [h]

end GUFormalization.ActionTransgression
