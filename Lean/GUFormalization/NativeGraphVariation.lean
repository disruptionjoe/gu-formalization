import Mathlib

/-! Finite algebraic core of the graph-variation and bare-current trace tests.
The native Clifford traces, analytic derivatives and Hermitian-similarity step
are separately exact-checked/reviewed; no full action or PDE formalization. -/
namespace GUFormalization.NativeGraphVariation
section Linear
variable {K E V : Type*} [Field K]
variable [AddCommGroup E] [Module K E] [AddCommGroup V] [Module K V]

theorem canonical_pullback (L dL : V →ₗ[K] E) (D : E →ₗ[K] V)
    (right : ∀ v, D (L v) = v) (ell : V →ₗ[K] K) (v dv : V) :
    ell (D (dL v + L dv)) = ell dv + ell (D (dL v)) := by
  rw [D.map_add, right, ell.map_add, add_comm]

theorem fixed_original_endpoint (M : E →ₗ[K] V) (L dL : V →ₗ[K] E)
    (right : ∀ v, M (L v) = v) (normal : ∀ v, M (dL v) = 0)
    (v dv : V) (fixed : dL v + L dv = 0) : dv = 0 ∧ dL v = 0 := by
  have hm := congrArg M fixed
  simp only [M.map_add, right, normal, zero_add, M.map_zero] at hm
  constructor
  · exact hm
  · simpa only [hm, L.map_zero, add_zero] using fixed

-- Curvature cannot vanish under an invertible record-coordinate change.
theorem conjugate_nonzero (R : V ≃ₗ[K] V) (F : V →ₗ[K] V)
    (h : ∃ v, F v ≠ 0) : ∃ v, R.symm (F (R v)) ≠ 0 := by
  obtain ⟨v, hv⟩ := h
  refine ⟨R.symm v, ?_⟩
  intro hzero
  apply hv
  have hr := congrArg R hzero
  simpa only [R.apply_symm_apply, R.map_zero] using hr
end Linear

-- A Hermitian-similar phase multiple must have a real nonnegative square trace.
-- The native two square traces have opposite nonzero signs.
theorem opposite_trace_phase_obstruction (z : ℂ) (hz : z ≠ 0)
    (hreal : (z*z).im = 0)
    (ha : 0 ≤ (492032 : ℝ) * (z*z).re)
    (hb : 0 ≤ (-7254784 / 9 : ℝ) * (z*z).re) : False := by
  have hr : (z*z).re = 0 := by linarith
  have hs : z*z = 0 := by
    apply Complex.ext
    · simpa using hr
    · simpa using hreal
  rcases mul_eq_zero.mp hs with h | h
  · exact hz h
  · exact hz h

theorem native_curvature_coefficient_nonzero : (-11 / 2 : ℚ) ≠ 0 := by norm_num
theorem native_endpoint_coefficient_nonzero : (1 / 48 : ℚ) ≠ 0 := by norm_num
end GUFormalization.NativeGraphVariation
#print axioms GUFormalization.NativeGraphVariation.canonical_pullback
#print axioms GUFormalization.NativeGraphVariation.fixed_original_endpoint
#print axioms GUFormalization.NativeGraphVariation.conjugate_nonzero
#print axioms GUFormalization.NativeGraphVariation.opposite_trace_phase_obstruction
