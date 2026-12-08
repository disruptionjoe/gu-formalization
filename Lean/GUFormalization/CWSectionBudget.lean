import Mathlib

/-! Conditional mathematical kernels for the equal-time CW section budget.
Native shell, polarization, Fourier packets and their estimates remain in the
written proof and exact sparse certificate. No physical norm is asserted. -/
namespace GUFormalization.CWSectionBudget

/-- Uniformly bounded inputs and outputs exceeding every finite bound exclude
any finite uniform output bound. The packet estimates supply these premises. -/
theorem no_uniform_bound (input output : ℕ → ℝ) (B : ℝ)
    (hinput : ∀ n, input n ≤ B)
    (hunbounded : ∀ M : ℝ, ∃ n, M < output n) :
    ¬ ∃ C : ℝ, 0 ≤ C ∧ ∀ n, output n ≤ C * input n := by
  rintro ⟨C, hC, hbound⟩
  obtain ⟨n, hn⟩ := hunbounded (C * B)
  exact (not_lt_of_ge (le_trans (hbound n) (mul_le_mul_of_nonneg_left (hinput n) hC))) hn

/-- The ten-normal-variable Cauchy--Schwarz weight is radially integrable
precisely above order five; integration itself is not formalized here. -/
theorem radial_threshold (s : ℝ) : 9 - 2 * s < -1 ↔ 5 < s := by
  constructor <;> intro h <;> linarith

theorem bulk_scaling : (-16 + 10 + 2 * 3 : ℤ) = 0 := by norm_num

theorem section_scaling : (-8 + 10 + 3 : ℤ) = 5 := by norm_num

/-- Leading native gamma0 coefficient is nonzero. This is the arithmetic
component, not a substitute for the native Clifford extraction. -/
theorem leading_receiver_nonzero : (-24 * Real.sqrt 2 : ℝ) ≠ 0 := by
  apply mul_ne_zero
  · norm_num
  · exact ne_of_gt (Real.sqrt_pos.2 (by norm_num))

#print axioms no_uniform_bound
#print axioms radial_threshold
#print axioms leading_receiver_nonzero
end GUFormalization.CWSectionBudget
