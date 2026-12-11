import Mathlib

/-! Scalar asymptotic core only. The native resolvent and full-carrier bridge are
reviewed written proofs; they are not asserted as Lean axioms here. -/
namespace GUFormalization.FullTraceSecular

 theorem bounded_change_preserves_linear_form
    (f g b d : ℝ → ℝ) (s : ℝ)
    (hf : ∀ t, f t = s*t + b t)
    (hg : ∀ t, g t = f t + d t) :
    ∀ t, g t = s*t + (b t + d t) := by
  intro t
  rw [hg t, hf t]
  ring

 theorem bounded_sum (b d : ℝ → ℝ) (M N : ℝ)
    (hb : ∀ t ≥ 0, |b t| ≤ M) (hd : ∀ t ≥ 0, |d t| ≤ N) :
    ∀ t ≥ 0, |b t + d t| ≤ M+N := by
  intro t ht
  exact le_trans (abs_add_le _ _) (add_le_add (hb t ht) (hd t ht))

 theorem nonzero_linear_plus_bounded_not_bounded
    (b : ℝ → ℝ) (s M : ℝ) (hs : s ≠ 0) (hM : 0 ≤ M)
    (hb : ∀ t ≥ 0, |b t| ≤ M) :
    ¬ ∃ B : ℝ, 0 ≤ B ∧ ∀ t ≥ 0, |s*t + b t| ≤ B := by
  rintro ⟨B,hB,hbound⟩
  have hspos : 0 < |s| := abs_pos.mpr hs
  let t : ℝ := (B+M+1)/|s|
  have ht : 0 ≤ t := by dsimp [t]; positivity
  have hlin : |s*t| ≤ B+M := by
    calc
      |s*t| = |(s*t+b t) + (-b t)| := by congr 1; ring
      _ ≤ |s*t+b t| + |-b t| := abs_add_le _ _
      _ = |s*t+b t| + |b t| := by rw [abs_neg]
      _ ≤ B+M := add_le_add (hbound t ht) (hb t ht)
  have habs : |s*t| = B+M+1 := by
    rw [abs_mul, abs_of_nonneg ht]
    dsimp [t]
    field_simp
  linarith

 theorem native_secular_coefficient_nonzero :
    (1805120 / 403 : ℝ) ≠ 0 ∧
    -(1805120 / 403 : ℝ) / 12 = -(451280 / 1209 : ℝ) := by
  norm_num

 theorem original_shell_margins :
    (585 / 4 : ℚ) - 36 = 441 / 4 ∧ (45 : ℚ) - 36 = 9 := by
  norm_num
end GUFormalization.FullTraceSecular
