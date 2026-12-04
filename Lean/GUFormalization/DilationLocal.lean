import Mathlib
/-! Finite coefficient identities for dilation-local controls only.
No native local-cohomology, coupled-tangent, or gauge theorem is asserted. -/
namespace GUFormalization.DilationLocal

-- The two-index flat-background superpotential is antisymmetric by construction.
def superpotential (P D : Fin 4 → Fin 4 → ℝ) (e a : Fin 4) : ℝ :=
  ∑ b, (P a b * D e b - P e b * D a b)

theorem superpotential_antisymmetric (P D : Fin 4 → Fin 4 → ℝ) (e a : Fin 4) :
    superpotential P D e a = -superpotential P D a e := by
  simp only [superpotential, ← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro b hb
  ring

-- The original second-order potential and IBP first-order calculation agree.
theorem metric_symplectic_coefficient (m0 mi : ℝ) :
    -2*mi - (m0-mi) = -(m0+mi) := by ring

theorem lapse_shape_cancellation_iff (m0 mi : ℝ) :
    -(m0+mi) = 0 ↔ m0 = -mi := by constructor <;> intro h <;> linarith

theorem isotropic_coefficient (m : ℝ) : -((-m)+m) = 0 := by ring

theorem anisotropic_coefficient : -((2:ℝ)+3) = -5 := by norm_num

-- The a-clock exponent equation agrees with the base-time scalaron equation.
theorem relational_exponent (r : ℝ) : r*(r-1)+4*r = r*(r+3) := by ring

-- A positive background square root does not make its quadratic variation positive.
theorem reduced_potential_negative (mu a H : ℝ)
    (hm : 0 < mu) (ha : 0 < a) (hH : 0 < H) :
    -(mu^2*a^2)/(2*H) < 0 := by
  apply div_neg_of_neg_of_pos
  · exact neg_neg_of_pos (mul_pos (sq_pos_of_pos hm) (sq_pos_of_pos ha))
  · positivity

end GUFormalization.DilationLocal
