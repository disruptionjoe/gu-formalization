import GUFormalization.OperatorCertificate
import Mathlib.Analysis.Normed.Operator.Bilinear

/-! Rectangular bounded-operator Sylvester certificate. Computational norms only.
The native matrices, spectral-support conditions and PDE domains are not supplied. -/
noncomputable section
namespace GUFormalization.RectangularSylvester
open Finset ContinuousLinearMap
variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup F] [NormedSpace ℂ F]

def transport (d : F →L[ℂ] F) (a : E →L[ℂ] E) :
    (E →L[ℂ] F) →L[ℂ] (E →L[ℂ] F) :=
  (compL ℂ E F F d).comp ((compL ℂ E E F).flip a)

@[simp] theorem transport_apply (d : F →L[ℂ] F) (a : E →L[ℂ] E)
    (x : E →L[ℂ] F) : transport d a x = d.comp (x.comp a) := rfl

theorem norm_transport_le (d : F →L[ℂ] F) (a : E →L[ℂ] E) :
    ‖transport d a‖ ≤ ‖d‖ * ‖a‖ := by
  apply opNorm_le_bound _ (mul_nonneg (norm_nonneg _) (norm_nonneg _))
  intro x
  calc
    ‖transport d a x‖ ≤ ‖d‖ * (‖x‖ * ‖a‖) :=
      (opNorm_comp_le _ _).trans (mul_le_mul_of_nonneg_left
        (opNorm_comp_le _ _) (norm_nonneg _))
    _ = (‖d‖ * ‖a‖) * ‖x‖ := by ring

theorem transport_power (d : F →L[ℂ] F) (a : E →L[ℂ] E) (m : ℕ) :
    transport d a ^ m = transport (d ^ m) (a ^ m) := by
  induction m with
  | zero => ext x v; simp [transport]
  | succ m ih =>
    ext x v
    simp only [pow_succ', mul_apply_eq_comp, ih, transport_apply, comp_apply]
    simp only [← comp_apply, ← mul_apply_eq_comp]
    rw [← pow_succ a m, ← pow_succ' a m]

/-- Residual bound on vectors, hence on rectangular operators, without an algebra on V. -/
theorem vector_residual_bound {V : Type*} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (T : V →L[ℂ] V) (x r : V) (m : ℕ)
    (hq : ‖T ^ m‖ < 1) (hr : (1-T) x = r) :
    ‖x‖ ≤ (∑ j ∈ range m, ‖T ^ j‖) * ‖r‖ / (1-‖T ^ m‖) := by
  have he : (1-T^m) x = (∑ j ∈ range m, T^j) r := by
    rw [← geom_sum_mul_neg T m, mul_apply_eq_comp, hr]
  have hx : x = (T^m) x + (∑ j ∈ range m, T^j) r := by
    have he' : x - (T^m) x = (∑ j ∈ range m, T^j) r := he
    rw [← he']; abel
  have hn : ‖x‖ ≤ ‖T^m‖ * ‖x‖ + (∑ j ∈ range m, ‖T^j‖) * ‖r‖ := by
    calc
      ‖x‖ = ‖(T^m) x + (∑ j ∈ range m, T^j) r‖ := congrArg norm hx
      _ ≤ ‖(T^m) x‖ + ‖(∑ j ∈ range m, T^j) r‖ := norm_add_le _ _
      _ ≤ ‖T^m‖ * ‖x‖ + ‖∑ j ∈ range m, T^j‖ * ‖r‖ :=
        add_le_add (le_opNorm _ _) (le_opNorm _ _)
      _ ≤ _ := by gcongr; exact norm_sum_le _ _
  apply (le_div_iff₀ (sub_pos.mpr hq)).mpr
  nlinarith

/-- A bound on the rectangular preconditioned solution in its actual operator space. -/
theorem residual_bound (d : F →L[ℂ] F) (a : E →L[ℂ] E)
    (x r : E →L[ℂ] F) (m : ℕ) (hq : ‖d^m‖ * ‖a^m‖ < 1)
    (hx : x = d.comp (x.comp a) - d.comp r) :
    ‖x‖ ≤ (∑ j ∈ range m, ‖transport d a ^ j‖) * ‖d.comp r‖ /
      (1 - ‖transport d a ^ m‖) := by
  have hn : ‖transport d a ^ m‖ < 1 := by
    rw [transport_power]; exact lt_of_le_of_lt (norm_transport_le _ _) hq
  have he : (1 - transport d a) x = -(d.comp r) := by
    change x - d.comp (x.comp a) = -(d.comp r)
    conv_lhs => lhs; rw [hx]
    abel
  simpa using vector_residual_bound (transport d a) x (-(d.comp r)) m hn he

variable [CompleteSpace F]

theorem exists_unique (d : F →L[ℂ] F) (a : E →L[ℂ] E)
    (r : E →L[ℂ] F) (m : ℕ) (hq : ‖d ^ m‖ * ‖a ^ m‖ < 1) :
    ∃! x : E →L[ℂ] F, x = d.comp (x.comp a) - d.comp r := by
  let T := transport d a
  have hn : ‖T ^ m‖ < 1 := by
    dsimp [T]; rw [transport_power]
    exact lt_of_le_of_lt (norm_transport_le _ _) hq
  have hb := ContinuousLinearMap.isUnit_iff_bijective.mp
    (OperatorCertificate.power_contraction_unit T m hn)
  have heq (x : E →L[ℂ] F) : (1 - T) x = -(d.comp r) ↔
      x = d.comp (x.comp a) - d.comp r := by
    change x - d.comp (x.comp a) = -(d.comp r) ↔ _
    rw [sub_eq_iff_eq_add]
    simp only [sub_eq_add_neg, add_comm]
  obtain ⟨x,hx⟩ := hb.2 (-(d.comp r))
  exact ⟨x, (heq x).mp hx, fun y hy => hb.1 (((heq y).mpr hy).trans hx.symm)⟩

omit [CompleteSpace F] in
theorem equation_iff (D : (F →L[ℂ] F)ˣ) (a : E →L[ℂ] E)
    (x r : E →L[ℂ] F) : x.comp a - (D : F →L[ℂ] F).comp x = r ↔
    x = (↑D⁻¹ : F →L[ℂ] F).comp (x.comp a) - (↑D⁻¹ : F →L[ℂ] F).comp r := by
  constructor
  · intro h
    have he : (D : F →L[ℂ] F).comp x = x.comp a - r := by rw [← h]; abel
    have h' := congrArg (fun y => (↑D⁻¹ : F →L[ℂ] F).comp y) he
    simpa [comp_sub, ← comp_assoc, ← ContinuousLinearMap.mul_def, ContinuousLinearMap.one_def] using h'
  · intro h
    have he := congrArg (fun y => (D : F →L[ℂ] F).comp y) h
    simp [comp_sub, ← comp_assoc, ← ContinuousLinearMap.mul_def, ContinuousLinearMap.one_def] at he
    rw [he]; abel

theorem original_exists_unique (D : (F →L[ℂ] F)ˣ) (a : E →L[ℂ] E)
    (r : E →L[ℂ] F) (m : ℕ) (hq : ‖(↑D⁻¹ : F →L[ℂ] F) ^ m‖ * ‖a ^ m‖ < 1) :
    ∃! x : E →L[ℂ] F, x.comp a - (D : F →L[ℂ] F).comp x = r := by
  obtain ⟨x,hx,hu⟩ := exists_unique (↑D⁻¹ : F →L[ℂ] F) a r m hq
  exact ⟨x, (equation_iff D a x r).mpr hx, fun y hy => hu y ((equation_iff D a y r).mp hy)⟩

end GUFormalization.RectangularSylvester
#print axioms GUFormalization.RectangularSylvester.transport_power
#print axioms GUFormalization.RectangularSylvester.norm_transport_le
#print axioms GUFormalization.RectangularSylvester.original_exists_unique

#print axioms GUFormalization.RectangularSylvester.residual_bound
