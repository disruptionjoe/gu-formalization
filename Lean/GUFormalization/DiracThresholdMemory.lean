import Mathlib

/-! Finite algebra only. Native interval graph certificates, spectra,
ODE memory integrals and physical-state questions remain outside this file. -/
namespace GUFormalization.DiracThresholdMemory

section Core
variable {K E Q : Type*} [Field K]
variable [AddCommGroup E] [Module K E] [AddCommGroup Q] [Module K Q]

theorem hidden_projection (F : E →ₗ[K] Q) (J : Q →ₗ[K] E)
    (h : ∀ x, F (J x) = x) (x : E) : F (x - J (F x)) = 0 := by
  rw [map_sub, h, sub_self]

theorem invisible_eigen_survives_injection
    (M : E →ₗ[K] E) (F : E →ₗ[K] Q) (G : Q →ₗ[K] E)
    (v : E) (lam : K) (hidden : F v = 0) (eig : M v = lam • v) :
    M v - G (F v) = lam • v := by
  rw [hidden, map_zero, sub_zero, eig]

theorem weak_receiver_visible
    (M V : E →ₗ[K] E) (F : E →ₗ[K] Q) (D : Q →ₗ[K] Q)
    (eps lam : K) (v : E) (eps_ne : eps ≠ 0)
    (intertwines : ∀ x, F (M x) = D (F x))
    (eig : M v + eps • V v = lam • v) (receiver : F (V v) ≠ 0) :
    F v ≠ 0 := by
  intro hidden
  have h := congrArg F eig
  simp only [map_add, map_smul, intertwines, hidden, map_zero, smul_zero,
    zero_add] at h
  exact receiver ((smul_eq_zero.mp h).resolve_left eps_ne)

theorem memory_block_expansion
    (B : E →ₗ[K] Q) (C D : Q →ₗ[K] E) (eps : K) (x : Q) :
    eps • B (C x + eps • D x) =
      eps • B (C x) + (eps * eps) • B (D x) := by
  simp only [map_add, map_smul, smul_add, smul_smul]

end Core

theorem graph_budget (q image radius : ℝ)
    (hq : q ≤ 62/100) (hi : image ≤ 1/200000) (hr : radius = 1/100000) :
    q < 1 ∧ image < radius := by constructor <;> linarith

theorem native_memory_contact : (-9 / 200 : ℚ) ≠ 0 := by norm_num

end GUFormalization.DiracThresholdMemory
