-- Limited exact arithmetic only. No Fock-space, form-domain or resolvent formalization.
namespace GUFormalization.LCCutoffForm
theorem coefficient_weakening : (4026 : Nat) * 4027 ≥ 4026 * 4026 + 1 := by decide
theorem cutoff_denominator : (1000 : Nat) * 4027 = 4027000 := by decide
theorem source_denominator : (1000 : Nat) * 1000 = 1000000 := by decide
theorem normalized_numerator : -(2 : Int) * 4026 + 4026 = -4026 := by decide
theorem normalized_denominator : (4026 : Nat) * 4026 + 1 = 16208677 := by decide
theorem nonzero_trial_coefficient : (0 : Nat) < 4026 := by decide
end GUFormalization.LCCutoffForm
