import Mathlib

/-! Finite core of the ordered structural wave. No source action, condensate,
physical BRST complex, PDE range theorem, or metric constraint is assumed proved. -/
namespace GUFormalization.StructuralWave
section Linear
variable {K E Q : Type*} [Field K] [AddCommGroup E] [Module K E]
variable [AddCommGroup Q] [Module K Q]

theorem quotient_vertex_obstruction (F : E →ₗ[K] Q) (V : E →ₗ[K] E)
    (z : E) (hz : F z = 0) (hv : F (V z) ≠ 0) :
    ¬ ∃ W : Q →ₗ[K] Q, ∀ x, F (V x) = W (F x) := by
  rintro ⟨W, h⟩
  apply hv
  rw [h, hz, map_zero]

theorem left_inverse_correction (B : E →ₗ[K] E) (n v : E)
    (h : B v = n) : B (-v) + n = 0 := by simp [h]

theorem correction_superposition (B : E →ₗ[K] E) (n m v w : E)
    (h : B v + n = 0) (k : B w + m = 0) :
    B (v+w) + (n+m) = 0 := by
  rw [map_add]
  calc B v + B w + (n+m) = (B v+n)+(B w+m) := by abel
       _ = 0 := by rw [h,k]; simp

theorem excluded_receiver_kills_positive_norm (F : E →ₗ[K] Q)
    (g : Q → K) (hg : ∀ x, g (F x) = 0) (hf : Function.Surjective F) :
    ∀ y, g y = 0 := by
  intro y
  obtain ⟨x,rfl⟩ := hf y
  exact hg x
end Linear

theorem bilinear_source_order (e b p : ℚ) : (e*b)*(e*p) = e^2*(b*p) := by ring

theorem john_cross_annihilator_nonzero :
    (-12 : ℚ) * ((-12)^2-6720) * ((-12)^2+560) = 55554048 := by norm_num

theorem john_difference_annihilator_nonzero :
    (-12 : ℚ) * ((-12)^2-192) * ((-12)^2+16) = 92160 := by norm_num

theorem john_difference_scalarizer_factor_zero :
    (12 : ℚ)^2 + 4 * (-9) * 4 = 0 := by norm_num

theorem adm_hamiltonian_countercontrol : (1 : ℚ) + 0 ≠ 0 := by norm_num

end GUFormalization.StructuralWave
