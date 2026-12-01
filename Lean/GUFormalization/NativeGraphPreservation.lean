import Mathlib

/-! Finite chart/current core. No Clifford identity, PDE estimate, physical
bar selection or positivity theorem is claimed machine-certified here. -/
namespace GUFormalization.NativeGraphPreservation
section Linear
variable {K E V Z : Type*} [Field K]
variable [AddCommGroup E] [Module K E] [AddCommGroup V] [Module K V]
variable [AddCommGroup Z] [Module K Z]

theorem transported_chart (M : E →ₗ[K] V) (J : V →ₗ[K] E)
    (U : E →ₗ[K] E) (Pinv : V →ₗ[K] V)
    (hr : ∀ v, M (U (J (Pinv v))) = v) :
    Function.Injective (fun v => U (J (Pinv v))) := by
  intro x y h
  have hm := congrArg M h
  simpa only [hr] using hm

theorem chart_reconstruction (M : E →ₗ[K] V) (J : V →ₗ[K] E)
    (H : Z →ₗ[K] E) (X : E →ₗ[K] Z) (L : V →ₗ[K] E)
    (split : ∀ x, x = J (M x) + H (X x))
    (right : ∀ v, M (L v) = v) (v : V) :
    L v = J v + H (X (L v)) := by
  have h := split (L v)
  simpa only [right] using h

theorem insertion_tangency_iff (M : E →ₗ[K] V) (J : V →ₗ[K] E)
    (H : Z →ₗ[K] E) (X : E →ₗ[K] Z) (C : E →ₗ[K] E)
    (split : ∀ x, x = J (M x) + H (X x))
    (xj : ∀ v, X (J v) = 0) :
    (∀ v, C (J v) = J (M (C (J v)))) ↔ ∀ v, X (C (J v)) = 0 := by
  constructor
  · intro h v
    rw [h v, xj]
  · intro h v
    have hs := split (C (J v))
    simpa only [h v, H.map_zero, add_zero] using hs

theorem annihilator_current_obstruction (J : V →ₗ[K] E)
    (C : E →ₗ[K] E) (p : E →ₗ[K] K) (v : V)
    (ann : ∀ w, p (J w) = 0) (detect : p (C (J v)) ≠ 0) :
    ¬ ∃ decode : (V → K) → V → K,
      ∀ ell : E →ₗ[K] K, ∀ w, decode (fun a => ell (J a)) w = ell (C (J w)) := by
  rintro ⟨decode, hd⟩
  have hp := hd p v
  have hz := hd 0 v
  have heq : (fun a => p (J a)) = (fun a => (0 : E →ₗ[K] K) (J a)) := by
    funext a
    simpa only [LinearMap.zero_apply] using ann a
  rw [heq] at hp
  have hf : p (C (J v)) = 0 := by
    rw [← hp, hz]
    rfl
  exact detect hf
end Linear

theorem principal_weight_positive : (0 : ℚ) < 25 / 36 := by norm_num
theorem native_lower_witness_nonzero : (-11 / 144 : ℚ) ≠ 0 := by norm_num
end GUFormalization.NativeGraphPreservation
#print axioms GUFormalization.NativeGraphPreservation.annihilator_current_obstruction
#print axioms GUFormalization.NativeGraphPreservation.insertion_tangency_iff
