-- Exact arithmetic controls only: not a spectral theorem or Fock-domain formalization.
namespace GUFormalization.LCSpectralEscape
theorem fourth_moment_constant : (1 : Nat) + 4026 * 4026 = 16208677 := by decide
theorem tail_denominator : (4 : Nat) * 16208677 = 64834708 := by decide
theorem positive_denominator : (0 : Nat) < 64834708 := by decide
theorem source_threshold : (2 : Nat) * 1000 * 1000 = 2000000 := by decide
theorem compact_window_gap : (64834708 : Nat) < 2 * 64834708 := by decide
theorem retained_vacuum_return : (13 : Nat)^2 + 113 = 282 := by decide
end GUFormalization.LCSpectralEscape
