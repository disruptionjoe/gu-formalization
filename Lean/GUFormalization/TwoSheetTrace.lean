import Mathlib

/-! Limited scalar moment implication. Operator assembly, root enclosures and
matrix trace/eigenvalue identities remain in the exact probe and written proof. -/
namespace GUFormalization.TwoSheetTrace

lemma sum_sq_le_sq_sum {ι : Type*} (s : Finset ι) (f : ι → ℝ)
    (hf : ∀ i ∈ s, 0 ≤ f i) :
    (∑ i ∈ s, (f i)^2) ≤ (∑ i ∈ s, f i)^2 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hfa : 0 ≤ f a := hf a (by simp)
    have hfs : ∀ i ∈ s, 0 ≤ f i := fun i hi => hf i (Finset.mem_insert_of_mem hi)
    have hr := ih hfs
    have hp : 0 ≤ ∑ i ∈ s, f i := Finset.sum_nonneg hfs
    simp only [Finset.sum_insert ha]
    nlinarith

lemma positive_of_moment {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    (h : (∑ i ∈ s, a i)^2 < ∑ i ∈ s, ((a i)^2 - (b i)^2)) :
    ∃ i ∈ s, 0 < a i := by
  classical
  by_contra! hn
  have hs := sum_sq_le_sq_sum s (fun i => -a i)
    (fun i hi => neg_nonneg.mpr (hn i hi))
  simp only [neg_sq, Finset.sum_neg_distrib] at hs
  have ht : (∑ i ∈ s, ((a i)^2 - (b i)^2)) ≤ ∑ i ∈ s, (a i)^2 := by
    apply Finset.sum_le_sum
    intro i hi
    nlinarith [sq_nonneg (b i)]
  linarith

lemma both_signs_of_moment {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    (h : (∑ i ∈ s, a i)^2 < ∑ i ∈ s, ((a i)^2 - (b i)^2)) :
    (∃ i ∈ s, 0 < a i) ∧ (∃ i ∈ s, a i < 0) := by
  constructor
  · exact positive_of_moment s a b h
  · have hm : (∑ i ∈ s, -a i)^2 < ∑ i ∈ s, ((-a i)^2 - (b i)^2) := by
      simpa only [Finset.sum_neg_distrib, neg_sq] using h
    obtain ⟨i, hi, hv⟩ := positive_of_moment s (fun i => -a i) b hm
    exact ⟨i, hi, by linarith⟩

end GUFormalization.TwoSheetTrace
