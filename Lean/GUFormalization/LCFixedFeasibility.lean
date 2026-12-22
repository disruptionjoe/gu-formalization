import Mathlib

/- The real polynomial obstruction only; native matrices and spectral transfer
   are checked separately. No quantum-state or PDE theorem is formalized. -/
namespace GUFormalization.LCFixedFeasibility

theorem completed_square (l u : ℝ) :
    u ^ 2 - (49 / 288 : ℝ) * l ^ 2 * u + l ^ 4 / 64 =
      (u - (49 / 576 : ℝ) * l ^ 2) ^ 2 +
        (2783 / 331776 : ℝ) * l ^ 4 := by ring

theorem quartic_positive (l u : ℝ) (hl : l ≠ 0) :
    0 < u ^ 2 - (49 / 288 : ℝ) * l ^ 2 * u + l ^ 4 / 64 := by
  rw [completed_square]
  have h4 : 0 < l ^ 4 := by
    have h := sq_pos_of_ne_zero (pow_ne_zero 2 hl)
    nlinarith
  positivity

theorem no_imaginary_frequency (l w : ℝ) (hl : l ≠ 0) :
    (1 / 2 - w ^ 2) ^ 2 - (49 / 288 : ℝ) * l ^ 2 *
      (1 / 2 - w ^ 2) + l ^ 4 / 64 ≠ 0 :=
  ne_of_gt (quartic_positive l (1 / 2 - w ^ 2) hl)

end GUFormalization.LCFixedFeasibility
