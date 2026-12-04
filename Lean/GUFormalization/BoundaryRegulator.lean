import Mathlib
/-! Scale arithmetic controls only, not formalized fibre measure theory. -/
namespace GUFormalization.BoundaryRegulator
theorem shell_separation (c d r : ℝ) (hc : 0<c) (hd : 0<d) (h : d<c*r) (hr : 0<r) (k : ℕ) :
 d*r^k < c*r^(k+1) := by
 have hp : 0<r^k := pow_pos hr k
 have := mul_lt_mul_of_pos_right h hp
 simpa [pow_succ, mul_assoc, mul_comm, mul_left_comm] using this
theorem dilation_noncompact (b cap r : ℝ) (hb : 0<b) (h : cap/b < r) : cap < b*r := by
 have := (div_lt_iff₀ hb).mp h
 simpa [mul_comm] using this
theorem no_uniform_clock_bound (b r : ℝ) (hb : 0<b) (hr : 1<r) : 1/(b*r)<1/b := by
 apply one_div_lt_one_div_of_lt hb
 nlinarith
end GUFormalization.BoundaryRegulator
