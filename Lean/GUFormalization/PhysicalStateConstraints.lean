import Mathlib

namespace GUFormalization.PhysicalStateConstraints

variable {V W : Type*} [AddCommGroup V] [Module ℝ V]
  [AddCommGroup W] [Module ℝ W]

theorem no_hidden_two_jet (M : V →ₗ[ℝ] W) (G : V →ₗ[ℝ] V)
    (h : ∀ v, M v = 0 → M (G v) = 0 → v = 0)
    (v : V) (h₀ : M v = 0) (h₁ : M (G v) = 0) : v = 0 := h v h₀ h₁

theorem square_nonzero_injective (N : V →ₗ[ℝ] V) (c : ℝ)
    (hc : c ≠ 0) (h : ∀ v, N (N v) = c • v) : Function.Injective N := by
  intro u v huv
  have hz : c • (u - v) = 0 := by
    rw [← h, map_sub, huv, sub_self, map_zero]
  exact sub_eq_zero.mp ((smul_eq_zero.mp hz).resolve_left hc)

theorem contraction_forces_zero (m z : ℝ) (hm : m ≠ 1)
    (h : (1 - m) * z = 0) : z = 0 := by
  have hn : 1 - m ≠ 0 := sub_ne_zero.mpr (Ne.symm hm)
  exact (mul_eq_zero.mp h).resolve_left hn

theorem mixed_hessian_regular (c : ℝ) : 0 * c - 1 * 1 = -1 := by ring

theorem signature_negative_controls : (-1 / 2 : ℝ) < 0 ∧ (-1 / 4 : ℝ) < 0 := by
  constructor <;> norm_num

theorem dirac_control_det_nonzero (k w : ℝ) (hk : k ≠ 0) (hw : w ≠ 0) :
    k^2 * w^4 / 4 ≠ 0 := by
  exact div_ne_zero (mul_ne_zero (pow_ne_zero 2 hk) (pow_ne_zero 4 hw)) (by norm_num)

theorem source_trace_control : (3 / 32 : ℝ) ≠ 0 := by norm_num

end GUFormalization.PhysicalStateConstraints
