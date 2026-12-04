import Mathlib
/-! Finite polynomial certificates only. The full ten-row Hessian and PDE
interpretation are derived in the report and checked by the exact probe. -/
namespace GUFormalization.MetricTangent

def q (m0 m1 m2 m3 w k : ℝ) : ℝ :=
  (m2+m3-m1)*k^2-(m0+m2+m3)*w^2

def localRow (y00 y01 y11 y22 y33 w k : ℝ) : ℝ :=
  -y00*w^2-2*y01*w*k-y11*k^2+(y22+y33)*(k^2-w^2)

theorem isotropic_symbol (w k : ℝ) : q (-1) 1 1 1 w k = k^2-w^2 := by
  unfold q; ring

theorem null_local (a b c d e k : ℝ) :
    localRow a b c d e k k = -k^2*(a+2*b+c) := by
  unfold localRow; ring

theorem nearby_residual (d k : ℝ) :
    localRow (-1-d) 0 1 1 1 k k = d*k^2 := by
  unfold localRow; ring

theorem nearby_nonzero (d k : ℝ) (hd : 0 < d) (hk : k ≠ 0) :
    localRow (-1-d) 0 1 1 1 k k ≠ 0 := by
  rw [nearby_residual]
  exact mul_ne_zero (ne_of_gt hd) (pow_ne_zero 2 hk)

theorem anisotropic_control : q (-(7:ℝ)/4) 1 1 1 2 1 = 0 := by
  unfold q; norm_num

end GUFormalization.MetricTangent
