import Mathlib

/-! Finite algebraic cores; the native Clifford identities, PSD radical
argument and analytic closed-form/coarea theorems are reviewed prose. -/
namespace GUFormalization.SlowModeCurrent

theorem positive_square_radical (q r : ℝ) (hq : 0 ≤ q) (hr : 0 ≤ r)
    (h : r = -(1/8 : ℝ)*q) : q = 0 := by linarith

theorem split_seed (u v : ℂ) : ((u-v)-(-u-v))/2 = u := by ring

theorem final_slot (u v w n : ℂ) (hu : u=0) (hv : v=0) (hw : w=0)
    (h : (11/12:ℂ)*u+(11/12:ℂ)*v-(1/12:ℂ)*w+n=0) : n=0 := by
  simpa [hu,hv,hw] using h

theorem positive_square_incompatible (c q : ℝ) (hc : 0 < c) (hq : 0 < q) :
    ¬ (0 ≤ -c*q) := by nlinarith

theorem shear_determinant (x : ℝ) : 1*(1+x*x)-(-x)*(-x)=1 := by ring

theorem shear_transport (x t a b : ℝ) : (a+t*b)-(x+t)*b = a-x*b := by ring

theorem slow_geometry : (6:ℚ)^2+3^2-3^2=36 ∧ (6:ℚ)^2+3^2-9^2= -36 := by norm_num

theorem coarea_minor : (-(168/13:ℚ))*144= -(24192/13:ℚ) := by norm_num

theorem zero_mode_measure (l m w : ℝ) :
    (2*l)*(2*m)*(2*w)=8*l*m*w := by ring

theorem angular_integral_bound (r w : ℝ) (hr : 0 < r) :
    0 ≤ 1/r-r/(r*r+w*w) := by
  have hd : 0 < r*r+w*w := by nlinarith [sq_nonneg w]
  apply (sub_nonneg).mpr
  apply (div_le_div_iff₀ hd hr).2
  nlinarith [sq_nonneg w]

theorem single_vertex_rank : 2*128 = (256:ℕ) := by norm_num

end GUFormalization.SlowModeCurrent
