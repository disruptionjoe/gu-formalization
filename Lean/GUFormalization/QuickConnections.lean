import Mathlib

/-! Limited finite algebra checks only. No shape calculus, IFT, native geometry,
operator domain or complete matrix theorem is formalized here. -/
namespace GUFormalization.QuickConnections

theorem scalar_variance (a b : ℝ) :
    a^2 + b^2 - (a+b)^2/2 = (a-b)^2/2 := by ring

theorem scalar_defect : (3 : ℚ) - (1-1)^2/2 - (3-(1^2+(-1)^2)) = 2 := by norm_num

theorem indefinite_isotropic : (1 : ℚ)^2 - 1^2 = 0 := by norm_num

theorem shape_minor_positive (e b : ℝ) (h : e^2*b^2 < 1) :
    0 < 2*(1-e^2*b^2) := by linarith

theorem rotation_unique (x : ℝ) (h : 2*x=0) : x=0 := by linarith

theorem hyperbolic_defect_nonzero : (2 : ℚ) ≠ 0 := by norm_num

end GUFormalization.QuickConnections
