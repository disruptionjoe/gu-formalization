import Mathlib

/-! Finite real arithmetic behind the trace witness. The native E1920 matrices,
trace/eigenvalue identities and covariant geometry are not formalized here. -/
namespace GUFormalization.FermionLowerDecomposition
open scoped BigOperators

 theorem moment_positive (c : ℝ) : 0 < (359:ℝ)/384 + (3:ℝ)/8*c^2 := by
  nlinarith [sq_nonneg c]

 theorem owned_moment : (359:ℝ)/384 + (3:ℝ)/8*(-11/12)^2 = 5/4 := by norm_num

 theorem shape_moments : (841:ℝ)/768 + 121/384 - 41/256 = 5/4 := by norm_num

/-- Positive real part of the second spectral moment rules out all-imaginary data. -/
 theorem not_all_zero {n : ℕ} (r y : Fin n → ℝ)
    (hm : 0 < ∑ i, (r i ^ 2 - y i ^ 2)) : ¬ (∀ i, r i = 0) := by
  intro hz
  have h : (∑ i, (r i ^ 2 - y i ^ 2)) ≤ 0 := by
    apply Finset.sum_nonpos
    intro i _
    rw [hz i]
    nlinarith [sq_nonneg (y i)]
  linarith

/-- Trace zero then forces both growth and decay signs. No diagonalizability assumption. -/
 theorem both_signs {n : ℕ} (r y : Fin n → ℝ)
    (ht : ∑ i, r i = 0) (hm : 0 < ∑ i, (r i ^ 2 - y i ^ 2)) :
    (∃ i, 0 < r i) ∧ (∃ i, r i < 0) := by
  have hn := not_all_zero r y hm
  constructor
  · by_contra h
    push_neg at h
    have hz := (Finset.sum_eq_zero_iff_of_nonpos (fun i (_ : i ∈ Finset.univ) => h i)).mp ht
    exact hn (fun i => hz i (Finset.mem_univ i))
  · by_contra h
    push_neg at h
    have hz := (Finset.sum_eq_zero_iff_of_nonneg (fun i (_ : i ∈ Finset.univ) => h i)).mp ht
    exact hn (fun i => hz i (Finset.mem_univ i))

end GUFormalization.FermionLowerDecomposition
