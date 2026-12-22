-- Finite arithmetic controls only, not a formalization of Fock domains or limits.
namespace GUFormalization.LCQuantumCurrent
theorem gap_n2 : (4 : Nat)^2 - 3 * 4 = 2^2 := by decide
theorem gap_n3 : (7 : Nat)^2 - 5 * 8 = 3^2 := by decide
theorem gap_n4 : (10 : Nat)^2 - 7 * 12 = 4^2 := by decide
theorem lower_bound_denominator : (6 : Nat)^2 * 16 * 3 = 1728 := by decide
theorem divergence_denominator : (1728 : Nat) * 5 = 8640 := by decide
theorem circular_fourth_numerator : (3 : Nat) + 2 + 3 = 2 * 4 := by decide
end GUFormalization.LCQuantumCurrent
