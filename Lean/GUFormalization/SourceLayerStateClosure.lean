import Mathlib

/-! Finite algebraic cores only. Native carriers, PDE domains and Green-current
source application are stated and reviewed in the companion report. -/
namespace GUFormalization.SourceLayerStateClosure

 theorem triangle_forces_zero (u v w : ℝ)
    (h1 : u + v = 0) (h2 : v + w = 0) (h3 : w + u = 0) : u = 0 := by
  linarith

 theorem triangle_and_leaf (u v w x : ℝ)
    (h1 : u + v = 0) (h2 : v + w = 0) (h3 : w + u = 0)
    (h4 : u + x = 0) : x = 0 := by
  linarith

 theorem incidence_gram_three (u v w : ℝ) :
    (u+v)^2+(v+w)^2+(w+u)^2 = u^2+v^2+w^2+(u+v+w)^2 := by ring

 theorem lift_polynomial (l b h o : ℂ) :
    l*(l*h+b*o)+b*(l*o)-l^2*h = 2*l*(b*o) := by ring

 theorem opposite_lift_cancels (l b h o : ℂ) :
    (-l)*((-l)*h+b*o)+b*(l*o)-l^2*h = 0 := by ring

 theorem moving_determinant (a b x y t : ℝ) :
    a*(b-2*t*x+a*t^2)-(x-a*t)^2-y^2 = a*b-x^2-y^2 := by ring

 theorem moving_norm_square (a b x t u v : ℝ) :
    a*u^2+2*(x-a*t)*u*v+(b-2*t*x+a*t^2)*v^2 =
    a*(u-t*v)^2+2*x*(u-t*v)*v+b*v^2 := by ring

 theorem identity_metric_positive (t u v : ℝ) (h : u ≠ 0 ∨ v ≠ 0) :
    0 < (u-t*v)^2+v^2 := by
  have h1 : 0 ≤ (u-t*v)^2 := sq_nonneg _
  have h2 : 0 ≤ v^2 := sq_nonneg _
  rcases eq_or_ne v 0 with hv | hv
  · have hu : u ≠ 0 := h.resolve_right (not_ne_iff.mpr hv)
    simpa [hv] using sq_pos_of_ne_zero hu
  · have hp : 0 < v^2 := sq_pos_of_ne_zero hv
    linarith

 theorem residual_current_zero (g1 g2 : ℝ) (h1 : g1 = 0) (h2 : g2 = 0) :
    g1-g2 = 0 := by simp [h1,h2]

 theorem residual_addition_restricts (omega residual lambda : ℝ) (h : residual = 0) :
    omega+lambda*residual = omega := by simp [h]

 theorem null_residual_control : (1 : ℝ)^2-1^2 = 0 ∧ (2 : ℝ) ≠ 0 := by norm_num

 theorem condition_cost_core (t : ℝ) :
    (1+t^2)^2 = 1+2*t^2+t^4 := by ring

end GUFormalization.SourceLayerStateClosure
