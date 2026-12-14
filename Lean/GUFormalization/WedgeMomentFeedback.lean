import Mathlib

/- Finite moment-row and quadratic-control algebra only.
 Fourier support, PDE evolution and Sobolev estimates remain reviewed prose. -/
namespace GUFormalization.WedgeMomentFeedback

theorem finite_moment_row_zero {ι : Type*} (s : Finset ι)
    (weight moment : ι → ℂ) (h : ∀ i ∈ s, moment i = 0) :
    ∑ i ∈ s, weight i * moment i = 0 := by
  apply Finset.sum_eq_zero
  intro i hi
  simp [h i hi]

theorem homogeneous_base_row_at_zero (a : ℂ) : a * 0 = 0 := by simp

theorem paired_band_product (a b : ℂ) : a * b + b * a = 2 * a * b := by ring

theorem real_pair_quadratic_zero : (1/2:ℚ)*(1/2)+(1/2)*(1/2)=1/2 := by norm_num
end GUFormalization.WedgeMomentFeedback
