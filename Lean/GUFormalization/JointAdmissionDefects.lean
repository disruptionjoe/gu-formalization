import Mathlib

/-! Finite logical core only. Native Clifford stack, operator identification,
finite-time evolution and ambient physical admission are not formalized here. -/
namespace GUFormalization.JointAdmissionDefects
section Linear
variable {K E V W A Z : Type*} [Field K]
variable [AddCommGroup E] [Module K E] [AddCommGroup V] [Module K V]
variable [AddCommGroup W] [Module K W] [AddCommGroup A] [Module K A]
variable [AddCommGroup Z] [Module K Z]

theorem zero_coupling_image (B : A →ₗ[K] V) (D : E →ₗ[K] W)
    (S : Set A) (h0 : (0 : A) ∈ S) (u : E) :
    (∃ a ∈ S, B a = 0 ∧ (0 : W) = D u) ↔ D u = 0 := by
  constructor
  · rintro ⟨a, ha, hb, hd⟩
    exact hd.symm
  · intro hd
    exact ⟨0, h0, B.map_zero, hd.symm⟩

theorem common_domain_injective (M : E →ₗ[K] V) (R : E →ₗ[K] W)
    (D : Set E) (hjoint : Function.Injective (fun x => (M x, R x)))
    (decode : V → W) (hdecode : ∀ x ∈ D, decode (M x) = R x) :
    Set.InjOn M D := by
  intro x hx y hy hm
  apply hjoint
  apply Prod.ext hm
  change R x = R y
  rw [← hdecode x hx, ← hdecode y hy, hm]

theorem injective_domain_decodes (M : E →ₗ[K] V) (R : E →ₗ[K] W)
    (D : Set E) (hinj : Set.InjOn M D) :
    ∃ decode : V → W, ∀ x ∈ D, decode (M x) = R x := by
  classical
  let decode : V → W := fun v => if h : ∃ x ∈ D, M x = v then R h.choose else 0
  refine ⟨decode, ?_⟩
  intro x hx
  have h : ∃ y ∈ D, M y = M x := ⟨x, hx, rfl⟩
  simp only [decode, dif_pos h]
  congr 1
  exact hinj h.choose_spec.1 hx h.choose_spec.2

theorem graph_right_inverse (M : E →ₗ[K] V) (J : V →ₗ[K] E)
    (H : Z →ₗ[K] E) (Q : V →ₗ[K] Z)
    (hj : ∀ v, M (J v) = v) (hh : ∀ z, M (H z) = 0) :
    ∀ v, M (J v + H (Q v)) = v := by
  intro v
  rw [map_add, hj, hh, add_zero]

theorem graph_reconstruction (M : E →ₗ[K] V) (J : V →ₗ[K] E)
    (H : Z →ₗ[K] E) (X : E →ₗ[K] Z)
    (split : ∀ x, x = J (M x) + H (X x)) (x : E) :
    M x = 0 → x = H (X x) := by
  intro hx
  have h := split x
  rw [hx, J.map_zero, zero_add] at h
  exact h
end Linear

section Histories
variable {E Hist V W : Type*}
theorem surjective_evaluation_transfers_defect (ev : Hist → E)
    (he : Function.Surjective ev) (M : E → V) (R : E → W)
    (x y : E) (hm : M x = M y) (hr : R x ≠ R y) :
    ¬ ∃ decode : V → W, ∀ h, decode (M (ev h)) = R (ev h) := by
  rintro ⟨decode, hd⟩
  obtain ⟨a, ha⟩ := he x
  obtain ⟨b, hb⟩ := he y
  have hda := hd a
  have hdb := hd b
  rw [ha] at hda
  rw [hb] at hdb
  apply hr
  rw [← hda, ← hdb, hm]
end Histories

theorem coefficient_count : 1920 - 1536 = (384 : ℕ) := by norm_num
end GUFormalization.JointAdmissionDefects
