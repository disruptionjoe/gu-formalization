-- Limited arithmetic, not the infinite Fock/strong-resolvent theorem.
namespace GUFormalization.LCResolvent
theorem wick_factor : (24 : Int) * 32 = 3 * 256 := by decide
theorem product_bound : (3 : Nat)^3 * 9 = 243 := by decide
theorem energy_square : (18 : Nat)^2 + 1 = 325 := by decide
theorem shell_constant : (32 : Nat) * 243 * 325 = 3 * 842400 := by decide
theorem cutoff_one : (16 : Nat) * 17 = 272 := by decide
theorem dyadic_gap_control : (4 : Nat) * 4 > 3 * 4 - 1 := by decide
theorem weighted_control : (9 : Nat) * 16 * 17 = 9 * 272 := by decide
end GUFormalization.LCResolvent
