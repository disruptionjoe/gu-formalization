import Mathlib

/-! Finite algebra for conditional CW/fermion admission. No source-PDE,
packet-continuity or native Clifford verification is claimed here. -/
namespace GUFormalization.CWFermionAdmission

section Core
variable {K A E B O : Type*} [Field K]
variable [AddCommGroup A] [Module K A] [AddCommGroup E] [Module K E]
variable [AddCommGroup B] [Module K B] [AddCommGroup O] [Module K O]

theorem quadratic_current (J : E →ₗ[K] E →ₗ[K] B) (t : K) (u v : E) :
    J (t • u) (t • v) = (t*t) • J u v := by
  simp [smul_smul]

theorem zero_current_tangent (J : E →ₗ[K] E →ₗ[K] B) (u v : E) :
    J u 0 + J 0 v = 0 := by simp

theorem connection_only_admission (C : A →ₗ[K] B) (D : E →ₗ[K] O)
    (v : E) (hv : D v = 0) : C 0 = 0 ∧ D v = 0 := by
  exact ⟨map_zero C, hv⟩

theorem hidden_feedback_excludes_invariance
    (q : E →ₗ[K] B) (F : E →ₗ[K] O) (V : E →ₗ[K] E) (L : O →ₗ[K] E)
    (u : O) (hidden : q (L u) = 0) (seen : F (V (L u)) ≠ 0) :
    ¬ (∀ v, q v = 0 → F (V v) = 0) := by
  intro h
  exact seen (h (L u) hidden)

theorem left_inverse_implies_injective (R S : E →ₗ[K] E)
    (h : ∀ v, S (R v) = v) : Function.Injective R := by
  intro x y eq
  simpa only [h] using congrArg S eq
end Core

theorem real_feedback_denominator :
    ((2*1334^2 : ℚ)/81^2 - 2*58^2/9^2 - 2*896^2/81^2) = 469504/2187 := by
  norm_num

theorem denominator_nonzero : (469504/2187 : ℚ) ≠ 0 := by norm_num

end GUFormalization.CWFermionAdmission
