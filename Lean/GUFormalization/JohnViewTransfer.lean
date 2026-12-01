import Mathlib

/-! Finite information-factorization core. Native Clifford coefficients and the
12x12 determinant are exactly checked by the Python certificate, not this file.
No physical domain, quantum observer or nonlinear PDE is formalized here. -/
namespace GUFormalization.JohnViewTransfer
section Linear
variable {K E V W Z : Type*} [Field K]
variable [AddCommGroup E] [Module K E] [AddCommGroup V] [Module K V]
variable [AddCommGroup W] [Module K W] [AddCommGroup Z] [Module K Z]

theorem equal_record_obstruction (M : E →ₗ[K] V) (R : E →ₗ[K] W)
    (x : E) (hx : M x = 0) (hr : R x ≠ 0) :
    ¬ ∃ d : V → W, ∀ y, d (M y) = R y := by
  rintro ⟨d,h⟩
  apply hr
  have h0 := h 0
  simp only [map_zero] at h0
  rw [← h x, hx, h0]

theorem right_inverse_decoder (M : E →ₗ[K] V) (J : V →ₗ[K] E)
    (R : E →ₗ[K] W) (h : ∀ x, R (x - J (M x)) = 0) :
    ∀ x, R (J (M x)) = R x := by
  intro x
  have hx := h x
  rw [map_sub] at hx
  exact (sub_eq_zero.mp hx).symm

theorem joint_kernel_injective (M : E →ₗ[K] V) (R : E →ₗ[K] W)
    (h : ∀ x, M x = 0 → R x = 0 → x = 0) :
    Function.Injective (fun x => (M x, R x)) := by
  intro x y he
  have hm : M (x-y) = 0 := by rw [map_sub, (Prod.mk.inj he).1, sub_self]
  have hr : R (x-y) = 0 := by rw [map_sub, (Prod.mk.inj he).2, sub_self]
  exact sub_eq_zero.mp (h (x-y) hm hr)

theorem refinement_must_be_injective (A : E →ₗ[K] Z)
    (M : E →ₗ[K] V) (R : E →ₗ[K] W)
    (m : Z → V) (r : Z → W)
    (hm : ∀ x, m (A x) = M x) (hr : ∀ x, r (A x) = R x)
    (h : Function.Injective (fun x => (M x,R x))) : Function.Injective A := by
  intro x y he
  apply h
  apply Prod.ext
  · change M x = M y
    rw [← hm x, ← hm y, he]
  · change R x = R y
    rw [← hr x, ← hr y, he]
end Linear

theorem leading_square : (42 : ℚ)^2 * 4 = 7056 := by norm_num
theorem missing_scalar_count : 1408 + 128 = (1536 : ℕ) := by norm_num
theorem single_task_count : 1536 + 128 = (1664 : ℕ) := by norm_num
theorem full_refinement_count : 1536 + 384 = (1920 : ℕ) := by norm_num
theorem normalized_determinant_nonzero : (8294400 : ℚ) = 2880^2 ∧ (8294400 : ℚ) ≠ 0 := by norm_num
end GUFormalization.JohnViewTransfer
