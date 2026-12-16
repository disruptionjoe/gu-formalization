-- Limited arithmetic only, not a Fock-space or form-domain formalization.
namespace GUFormalization.LCWickForm
theorem wick_factor : (24 : Int) * 32 = 3 * 256 := by decide
theorem box_denominator : (32 : Int) * 243 = 3 * 2592 := by decide
theorem linear_bound_denominator : (2592 : Int) * 19 = 49248 := by decide
theorem cutoff1_weight : (9 : Int) * 80 = 45 * 16 := by decide
theorem lower_degree_counterterm : (2 : Nat) < 4 := by decide
end GUFormalization.LCWickForm
