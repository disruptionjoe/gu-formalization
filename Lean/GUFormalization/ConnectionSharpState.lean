import Mathlib

/- Conditional algebraic obstruction only. The native Clifford product, star
   convention and witness membership are separately checked by the exact probe.
   A complex positive state gives the real-linear functional used here by Re. -/
namespace ConnectionSharpState

theorem no_normalized_positive_of_negative_star_square
    {A : Type*} [Ring A] [Algebra ℝ A] [StarRing A]
    (φ : A →ₗ[ℝ] ℝ) (hunit : φ 1 = 1)
    (hpos : ∀ a : A, 0 ≤ φ (star a * a))
    (x : A) (c : ℝ) (hc : 0 < c)
    (hw : star x * x = (-c) • (1 : A)) : False := by
  have h := hpos x
  rw [hw, map_smul, hunit] at h
  simp only [smul_eq_mul, mul_one] at h
  linarith

theorem skew_positive_square_is_negative_star_square
    {A : Type*} [Ring A] [Algebra ℝ A] [StarRing A]
    (x : A) (c : ℝ) (hs : star x = -x)
    (hq : x * x = c • (1 : A)) :
    star x * x = (-c) • (1 : A) := by
  rw [hs, neg_mul, hq, neg_smul]

theorem no_positive_state_for_skew_unit
    {A : Type*} [Ring A] [Algebra ℝ A] [StarRing A]
    (φ : A →ₗ[ℝ] ℝ) (hunit : φ 1 = 1)
    (hpos : ∀ a : A, 0 ≤ φ (star a * a))
    (x : A) (hs : star x = -x) (hq : x * x = 1) : False := by
  apply no_normalized_positive_of_negative_star_square φ hunit hpos x 1 (by norm_num)
  apply skew_positive_square_is_negative_star_square x 1 hs
  simpa using hq

#print axioms no_normalized_positive_of_negative_star_square
#print axioms skew_positive_square_is_negative_star_square
#print axioms no_positive_state_for_skew_unit
end ConnectionSharpState
