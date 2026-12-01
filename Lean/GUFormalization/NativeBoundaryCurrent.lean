import Mathlib

/-! Finite endpoint/response core only. No propagator, Clifford identity,
Grassmann calculus, ambient domain or physical causality is formalized here. -/
namespace GUFormalization.NativeBoundaryCurrent
section Linear
variable {K E V Z : Type*} [Field K]
variable [AddCommGroup E] [Module K E] [AddCommGroup V] [Module K V]
variable [AddCommGroup Z] [Module K Z]

theorem terminal_law_iff (M : E →ₗ[K] V) (J : V →ₗ[K] E)
    (H : Z →ₗ[K] E) (X : E →ₗ[K] Z) (U : E →ₗ[K] E)
    (split : ∀ x, x = J (M x) + H (X x))
    (mh : ∀ z, M (H z) = 0) :
    (∀ x, M (U x) = M (U (J (M x)))) ↔ ∀ z, M (U (H z)) = 0 := by
  constructor
  · intro h z
    simpa only [mh, J.map_zero, U.map_zero, M.map_zero] using h (H z)
  · intro h x
    calc
      M (U x) = M (U (J (M x) + H (X x))) := congrArg (fun y => M (U y)) (split x)
      _ = M (U (J (M x))) := by rw [U.map_add, M.map_add, h, add_zero]

theorem current_changes_without_restricted_bar_change
    (L : V →ₗ[K] E) (D dD : E →ₗ[K] V) (C : E →ₗ[K] E)
    (ell : V →ₗ[K] K) (v : V)
    (ann : ∀ w, dD (L w) = 0) (detect : ell (dD (C (L v))) ≠ 0) :
    (∀ w, (D + dD) (L w) = D (L w)) ∧
    ell ((D + dD) (C (L v))) ≠ ell (D (C (L v))) := by
  constructor
  · intro w
    simp only [LinearMap.add_apply, ann, add_zero]
  · intro heq
    apply detect
    have h := heq
    simp only [LinearMap.add_apply, ell.map_add] at h
    exact add_left_cancel (show ell (D (C (L v))) + ell (dD (C (L v))) =
      ell (D (C (L v))) + 0 by simpa only [add_zero] using h)
end Linear

theorem symmetric_retarded_kernel_diagonal {T R : Type*} [LinearOrder T] [Zero R]
    (k : T → T → R) (sym : ∀ t s, k t s = k s t)
    (ret : ∀ t s, t < s → k t s = 0) :
    ∀ t s, t ≠ s → k t s = 0 := by
  intro t s hne
  rcases lt_or_gt_of_ne hne with h | h
  · exact ret t s h
  · rw [sym t s]
    exact ret s t h

theorem mixed_boundary_cancellation (pt duT p0 du0 dpT uT : ℚ) :
    pt*duT-p0*du0-(dpT*uT+pt*duT) = -p0*du0-dpT*uT := by ring

theorem native_bar_witness : (12 : ℚ) ≠ 0 := by norm_num
theorem native_tail_witness : (-3 : ℚ) ≠ 0 := by norm_num
theorem native_full_response_witness : (114 : ℚ) ≠ 0 := by norm_num
end GUFormalization.NativeBoundaryCurrent
#print axioms GUFormalization.NativeBoundaryCurrent.terminal_law_iff
#print axioms GUFormalization.NativeBoundaryCurrent.current_changes_without_restricted_bar_change
#print axioms GUFormalization.NativeBoundaryCurrent.symmetric_retarded_kernel_diagonal
