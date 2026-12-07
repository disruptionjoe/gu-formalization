import GUFormalization.RectangularSylvester
import Mathlib.Analysis.Normed.Operator.Prod
import Mathlib.Analysis.Complex.Norm

/-! Exact native free F-quotient block at k=1, in the owned Pauli adapter.
The extraction/intertwining from E1920 is replayed by lean_native_certificate.py;
it is not a Lean proof of the full native construction. No interacting claim. -/
noncomputable section
namespace GUFormalization.NativeDiracCertificate
open ContinuousLinearMap
abbrev V := ℂ × ℂ

def diag (a b : ℂ) : V →L[ℂ] V :=
  (a • ContinuousLinearMap.id ℂ ℂ).prodMap (b • ContinuousLinearMap.id ℂ ℂ)

@[simp] theorem diag_apply (a b : ℂ) (x : V) : diag a b x = (a*x.1,b*x.2) := rfl

def nativeBlock : V →L[ℂ] V := diag Complex.I (-Complex.I)
def inverseBlock : V →L[ℂ] V := diag ((2+Complex.I)/5) ((2-Complex.I)/5)

theorem native_square : nativeBlock ^ 2 = -1 := by
  ext <;> simp [pow_two, mul_apply_eq_comp, nativeBlock ]

theorem inverse_left : inverseBlock * ((2:ℂ) • 1 - nativeBlock) = 1 := by
  ext <;> simp [mul_apply_eq_comp, inverseBlock, nativeBlock, mul_sub,
    div_mul_eq_mul_div] <;> ring_nf <;> norm_num [Complex.I_sq]

theorem inverse_right : ((2:ℂ) • 1 - nativeBlock) * inverseBlock = 1 := by
  ext <;> simp [mul_apply_eq_comp, inverseBlock, nativeBlock] <;> ring_nf <;> norm_num [Complex.I_sq]

def shiftedUnit : (V →L[ℂ] V)ˣ :=
  ⟨(2:ℂ) • 1 - nativeBlock, inverseBlock, inverse_right, inverse_left⟩

theorem diag_norm_le (a b : ℂ) (c : ℝ) (hc : 0 ≤ c)
    (ha : ‖a‖ ≤ c) (hb : ‖b‖ ≤ c) : ‖diag a b‖ ≤ c := by
  apply opNorm_le_bound _ hc
  intro x
  simp only [diag_apply, Prod.norm_def, norm_mul]
  exact max_le (mul_le_mul ha (le_max_left _ _) (norm_nonneg _) hc)
    (mul_le_mul hb (le_max_right _ _) (norm_nonneg _) hc)

theorem native_norm_le : ‖nativeBlock‖ ≤ 1 := by
  apply diag_norm_le <;> norm_num

theorem inverse_norm_le : ‖inverseBlock‖ ≤ (1/2:ℝ) := by
  apply diag_norm_le
  · norm_num
  · have h := Complex.sq_norm ((2+Complex.I)/5)
    have hs : Complex.normSq ((2+Complex.I)/5) = 1/5 := by
      norm_num [Complex.normSq_apply, Complex.div_re, Complex.div_im]
    rw [hs] at h
    nlinarith [norm_nonneg ((2+Complex.I)/5)]
  · have h := Complex.sq_norm ((2-Complex.I)/5)
    have hs : Complex.normSq ((2-Complex.I)/5) = 1/5 := by
      norm_num [Complex.normSq_apply, Complex.div_re, Complex.div_im]
    rw [hs] at h
    nlinarith [norm_nonneg ((2-Complex.I)/5)]

/-- Pointwise robustness at z=2 in the computational sup norm, not evolution stability. -/
theorem native_resolvent_transfer (E : V →L[ℂ] V) (he : ‖E‖ < 2) :
    (2:ℂ) ∈ resolventSet ℂ (nativeBlock + E) := by
  apply OperatorCertificate.resolvent_transfer nativeBlock E 2 shiftedUnit
  · rfl
  · change ‖inverseBlock‖ * ‖E‖ < 1
    calc
      _ ≤ (1/2:ℝ) * ‖E‖ := mul_le_mul_of_nonneg_right inverse_norm_le (norm_nonneg _)
      _ < 1 := by linarith

/-- Genuine rectangular instance: the native +i eigenline drives the native pair,
with the declared computational shift z=2 in the receiving block. -/
theorem native_rectangular_exists_unique (r : ℂ →L[ℂ] V) :
    ∃! x : ℂ →L[ℂ] V,
      x.comp (Complex.I • (1 : ℂ →L[ℂ] ℂ)) -
        ((2:ℂ) • (1 : V →L[ℂ] V) - nativeBlock).comp x = r := by
  apply RectangularSylvester.original_exists_unique shiftedUnit
    (Complex.I • (1 : ℂ →L[ℂ] ℂ)) r 1
  change ‖inverseBlock ^ 1‖ * ‖(Complex.I • (1 : ℂ →L[ℂ] ℂ)) ^ 1‖ < 1
  simpa using lt_of_le_of_lt inverse_norm_le (by norm_num : (1/2:ℝ) < 1)

/-- Quantitative bound for that actual two-by-one instance in computational norms. -/
theorem native_rectangular_bound (x r : ℂ →L[ℂ] V)
    (h : x.comp (Complex.I • (1 : ℂ →L[ℂ] ℂ)) -
      ((2:ℂ) • (1 : V →L[ℂ] V) - nativeBlock).comp x = r) : ‖x‖ ≤ ‖r‖ := by
  have he := (RectangularSylvester.equation_iff shiftedUnit
    (Complex.I • (1 : ℂ →L[ℂ] ℂ)) x r).mp h
  change x = inverseBlock.comp (x.comp (Complex.I • (1 : ℂ →L[ℂ] ℂ))) -
    inverseBlock.comp r at he
  have hn : ‖x‖ ≤ ‖inverseBlock‖ * ‖x‖ + ‖inverseBlock‖ * ‖r‖ := by
    calc
      ‖x‖ = ‖inverseBlock.comp (x.comp (Complex.I • (1 : ℂ →L[ℂ] ℂ))) -
        inverseBlock.comp r‖ := congrArg norm he
      _ ≤ ‖inverseBlock.comp (x.comp (Complex.I • (1 : ℂ →L[ℂ] ℂ)))‖ +
        ‖inverseBlock.comp r‖ := norm_sub_le _ _
      _ ≤ ‖inverseBlock‖ * (‖x‖ * ‖Complex.I • (1 : ℂ →L[ℂ] ℂ)‖) +
        ‖inverseBlock‖ * ‖r‖ := add_le_add
          ((opNorm_comp_le _ _).trans (mul_le_mul_of_nonneg_left (opNorm_comp_le _ _) (norm_nonneg _)))
          (opNorm_comp_le _ _)
      _ = _ := by simp
  have hi := inverse_norm_le
  nlinarith [mul_le_mul_of_nonneg_right hi (norm_nonneg x),
    mul_le_mul_of_nonneg_right hi (norm_nonneg r)]

end GUFormalization.NativeDiracCertificate
#print axioms GUFormalization.NativeDiracCertificate.native_square
#print axioms GUFormalization.NativeDiracCertificate.inverse_left
#print axioms GUFormalization.NativeDiracCertificate.inverse_right
#print axioms GUFormalization.NativeDiracCertificate.native_norm_le
#print axioms GUFormalization.NativeDiracCertificate.inverse_norm_le
#print axioms GUFormalization.NativeDiracCertificate.native_resolvent_transfer

#print axioms GUFormalization.NativeDiracCertificate.native_rectangular_exists_unique
#print axioms GUFormalization.NativeDiracCertificate.native_rectangular_bound
