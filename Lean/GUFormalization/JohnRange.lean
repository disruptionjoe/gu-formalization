import Mathlib

/-! Finite algebra only: coordinate symbol, scalarizer at zero, A1 lift and
resonance controls. Integral transforms, native Clifford decomposition,
Fourier measure-zero/L2 arguments and distributions are reviewed prose. -/
namespace GUFormalization.JohnRange

theorem john_coordinate_symbol (u v a b : ℝ) :
    -(u-b)^2+(u+b)^2+(v-a)^2-(v+a)^2 = 4*(u*b-v*a) := by ring

theorem scalarizer_at_zero (k : ℂ) :
    k^2 * (k^2)^19 = k^40 := by ring

theorem massive_zero_square_exclusion (k x : ℂ) (hk : k ≠ 0)
    (h : k^40 * x = 0) : x = 0 := by
  exact (mul_eq_zero.mp h).resolve_left (pow_ne_zero _ hk)

variable {V : Type*} [AddCommGroup V] [Module ℂ V]

theorem native_lift (P : V →ₗ[ℂ] V) (k : ℂ) (v : V)
    (h : P (P v) = k^2 • v) :
    k • (k • v - P v) + P (k • v - P v) = 0 := by
  simp only [map_sub, map_smul, h, smul_sub, smul_smul]
  rw [pow_two]
  abel

theorem lift_nonzero (P : V →ₗ[ℂ] V) (grade : V →ₗ[ℂ] V)
    (k : ℂ) (v : V) (hk : k ≠ 0) (hv : v ≠ 0)
    (hgrade : grade v = v) (hP : grade (P v) = 0) :
    k • v - P v ≠ 0 := by
  intro h
  have hg := congrArg grade h
  simp only [map_sub, map_smul, hgrade, hP, map_zero, sub_zero] at hg
  exact (smul_ne_zero hk hv) hg

theorem cluster_iteration (d x y : ℂ) :
    (fun p : ℂ × ℂ => (p.2, d*p.1)) (y, d*x) = (d*x, d*y) := rfl

theorem simple_shell_factor (w o r : ℝ) (ho : o^2 = r-36) :
    144+4*(w^2-r) = 4*(w-o)*(w+o) := by
  nlinarith [ho]

example : (7/9 : ℚ)-(5/3) = -8/9 := by norm_num
example : (12:ℚ)^2-4*6^2=0 ∧ (12:ℚ)^2-4*5^2=44 := by norm_num

end GUFormalization.JohnRange
