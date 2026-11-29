import Mathlib

/- Finite algebraic cores only; integration/domain and native transfer are prose. -/
namespace GUFormalization.WedgeReferenceScaling

theorem homogeneous_value_zero (a x : ℝ) (ha : a ≠ 1) (h : a*x=x) : x=0 := by
  have hx : (a-1)*x=0 := by nlinarith
  rcases mul_eq_zero.mp hx with h1 | h2
  · exact False.elim (ha (sub_eq_zero.mp h1))
  · exact h2

theorem linear_homogeneous_zero {V : Type*} [AddCommGroup V] [Module ℝ V]
    (R : V →ₗ[ℝ] ℝ) (D : V → V) (v : V) (a : ℝ)
    (ha : a ≠ 1) (hd : D v = a • v) (hi : R (D v) = R v) : R v = 0 := by
  apply homogeneous_value_zero a (R v) ha
  simpa [hd] using hi

theorem Einstein_weight (x : ℝ) (h : 2*x=x) : x=0 :=
  homogeneous_value_zero 2 x (by norm_num) h

theorem sixth_weight (x : ℝ) (h : (1/2:ℝ)*x=x) : x=0 :=
  homogeneous_value_zero (1/2) x (by norm_num) h

def traceValue (tau : ℝ) (v : Fin 4 → ℝ) : ℝ := v 0 + tau * v 2

noncomputable def scaleCoordinates (c : ℝ) (v : Fin 4 → ℝ) : Fin 4 → ℝ :=
  ![v 0, v 1 / c, v 2, c * v 3]

theorem minimal_extension (tau c : ℝ) (v : Fin 4 → ℝ) :
    traceValue tau (scaleCoordinates c v) = traceValue tau v := by
  simp [traceValue, scaleCoordinates]

theorem dilation_defect (a b c mm mp : ℝ) :
    (a/c*mm + b*c*mp) - (a*mm + b*mp) =
      (1/c-1)*a*mm + (c-1)*b*mp := by ring

theorem cutoff_anomaly_not_invariant (u v a : ℝ) (ha : a ≠ 0)
    (h : v-u=a) : v ≠ u := by intro hv; apply ha; linarith

theorem log_domain_zero (a x : ℝ) (ha : a ≠ 0) (h : a*x=0) : x=0 := by
  exact (mul_eq_zero.mp h).resolve_left ha

theorem finite_subtraction_cancels (x q : ℝ) : x/q + -x/q = 0 := by ring

theorem observer_is_not_invariant : (2:ℝ) ≠ 1 := by norm_num

theorem no_finite_positive_bound (r : ℝ) : ¬ (∀ n : ℕ, (n:ℝ) ≤ r) := by
  intro h
  obtain ⟨n, hn⟩ := exists_nat_gt r
  exact (not_le_of_gt hn) (h n)

end GUFormalization.WedgeReferenceScaling
