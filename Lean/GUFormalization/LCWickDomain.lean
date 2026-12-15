-- Arithmetic controls only; no formal Fock-space or divergence theorem claimed.
namespace GUFormalization.LCWickDomain
theorem wick_factor : (24 : Int) * 32 = 3 * 256 := by decide
theorem repeated_pair_factor : (6 : Int)^2 * 4 * 16 = 9 * 256 := by decide
theorem pair_projection_N2_gap : (921 : Int) - 873 = 48 := by decide
theorem divergent_bound_dyadic16 : (9 : Int)*9^4 - 144 > 32000 := by decide
theorem lower_degree_counterterm : (2 : Nat) < 4 := by decide
end GUFormalization.LCWickDomain
