import Mathlib

/-! Scalar real two-coordinate core only; general matrix/function proofs are in the note. -/
namespace GUFormalization.FaithfulReduction

theorem scalar_euler_decomposition (b11 b12 b21 b22 d11 d12 a11 a12 a21 a22 x y vy : ℝ) :
 (b12-b21)*vy + d11*x+d12*y +
 (2*b11*a11+2*b21*a21)*x +
 (b11*a12+b21*a22+a11*b12+a21*b22)*y =
 (b12-b21)*(vy-a21*x-a22*y) +
 (d11+a11*b11+a21*b21+b11*a11+b12*a21)*x +
 (d12+a11*b12+a21*b22+b11*a12+b12*a22)*y := by ring

theorem skew_pullback (b12 b21 vx vy wx wy : ℝ) :
 (b21-b12)*vx*wy+(b12-b21)*vy*wx =
 -(b12-b21)*(vx*wy-vy*wx) := by ring

theorem stationary_growth_no_positive (h : ℝ) (pos : 0 < h)
    (transport : 2*h=0) : False := by linarith

theorem stationary_jordan_no_positive (h : ℝ) (pos : 0 < h)
    (transport : h=0) : False := by linarith

theorem nonzero_skew_is_not_isotropic (k : ℝ) (h : k ≠ 0) : -2*k ≠ 0 := by
  intro hz
  apply h
  linarith

example : (2:ℝ)^2 > 0 := by norm_num
end GUFormalization.FaithfulReduction
