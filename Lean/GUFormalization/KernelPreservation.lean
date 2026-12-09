import Mathlib

/-! Algebra cores only; native Clifford verification and Fourier measure argument
remain exact Python and written proofs, not a Lean-certified GU PDE. -/
namespace GUFormalization.KernelPreservation

theorem leakage_square_zero_iff (x y : ℝ) :
    (x^2+y^2)/144=0 ↔ x=0 ∧ y=0 := by
  constructor
  · intro h
    have hx := sq_nonneg x
    have hy := sq_nonneg y
    have hxs : x^2=0 := by nlinarith
    have hys : y^2=0 := by nlinarith
    exact ⟨sq_eq_zero_iff.mp hxs, sq_eq_zero_iff.mp hys⟩
  · rintro ⟨rfl,rfl⟩
    norm_num

theorem square_scalar_injective {V : Type*} [AddCommGroup V] [Module ℝ V]
    (A : V →ₗ[ℝ] V) (c : ℝ) (hc : c ≠ 0)
    (hsq : ∀ v, A (A v)=c • v) (v : V) (hv : A v=0) : v=0 := by
  have h : c • v=0 := by rw [← hsq, hv, map_zero]
  exact (smul_eq_zero.mp h).resolve_left hc

theorem fixed_subspace_tangency {V W : Type*} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W]
    (K : W →ₗ[ℝ] V) (J : V →ₗ[ℝ] W) (A : V →ₗ[ℝ] V)
    (h : ∀ w, A (K w)=K (J (A (K w)))) :
    ∀ v ∈ LinearMap.range K, A v ∈ LinearMap.range K := by
  rintro v ⟨w,rfl⟩
  exact ⟨J (A (K w)), (h w).symm⟩

theorem negative_square_norm_contradiction (uNorm aNorm c : ℝ)
    (hu : 0 < uNorm) (ha : 0 ≤ aNorm) (hc : 0 < c)
    (h : aNorm = -c*uNorm) : False := by
  nlinarith [mul_pos hc hu]

theorem independent_leakage_square (x y : ℝ) :
    2*(x/24)^2+2*(y/24)^2=(x^2+y^2)/288 := by ring

end GUFormalization.KernelPreservation
