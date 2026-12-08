import Mathlib

/-! Finite algebra behind the frozen invariant-measure diagnostic.
This file does not formalize probability, covariance whitening, native Clifford
matrices, or the GU physical-state map. Those are separate written/exact checks. -/
namespace InvariantMeasure

 theorem skew_trace_square_nonpos {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ)
    (h : A.transpose = -A) : Matrix.trace (A * A) ≤ 0 := by
  classical
  change (∑ i, ∑ j, A i j * A j i) ≤ 0
  apply Finset.sum_nonpos
  intro i _
  apply Finset.sum_nonpos
  intro j _
  have hji : A j i = - A i j := by
    have h' := congrArg (fun M => M i j) h
    simpa using h'
  rw [hji]
  nlinarith [sq_nonneg (A i j)]

 theorem positive_second_trace_excludes_skew {n : ℕ}
    (A C : Matrix (Fin n) (Fin n) ℝ)
    (hp : 0 < Matrix.trace (A * A))
    (ht : Matrix.trace (C * C) = Matrix.trace (A * A)) :
    C.transpose ≠ -C := by
  intro h
  have hn := skew_trace_square_nonpos C h
  rw [ht] at hn
  linarith

 theorem native_second_trace_positive : (0 : ℝ) < 2 * 128 * (5 / 4) := by
  norm_num

 theorem growth_variance_zero (r v : ℝ) (hr : r ≠ 0)
    (h : 2 * r * v = 0) : v = 0 := by
  rcases mul_eq_zero.mp h with h | h
  · have h' : (2 : ℝ) * r ≠ 0 := mul_ne_zero (by norm_num) hr
    exact (h' h).elim
  · exact h

 theorem expansion_variance_zero (c v : ℝ) (hc : 1 < c)
    (h : v = c ^ 2 * v) : v = 0 := by
  have hc2 : c ^ 2 ≠ 1 := by nlinarith
  have hh : (c ^ 2 - 1) * v = 0 := by nlinarith [h]
  exact (mul_eq_zero.mp hh).resolve_left (sub_ne_zero.mpr hc2)

 theorem normalized_positive_star_square_excludes_minus_one
    (value : ℝ) (hpositive : 0 ≤ value) (hnegative : value = -1) : False := by
  linarith

#print axioms skew_trace_square_nonpos
#print axioms positive_second_trace_excludes_skew
#print axioms native_second_trace_positive
#print axioms growth_variance_zero
#print axioms expansion_variance_zero
#print axioms normalized_positive_star_square_excludes_minus_one
end InvariantMeasure
