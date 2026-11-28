import Mathlib

/-! Finite cores only. Hyperbolic uniqueness, source admission and norm growth
are proved in the accompanying reviewed argument, not encoded here. -/
namespace GUFormalization.WedgeCausalResponse

theorem full_row_factor (A b L k : ℝ) :
    A + 8*b*L + 2*b*(-(3*k+4*L)) = A-6*b*k := by ring

theorem trace_factor (A b L k : ℝ) :
    (6*b*k-A)*(-(3*k+4*L)) = (3*k+4*L)*(A-6*b*k) := by ring

theorem curvature_identity (A b L k : ℝ) (hb : b ≠ 0) :
    (A-6*b*k)/(2*b) - (A/(2*b)+4*L) = -(3*k+4*L) := by
  field_simp
  <;> ring

theorem second_root (H r : ℝ) :
    (-3*H-r)^2 + 3*H*(-3*H-r) - r*(r+3*H) = 0 := by ring

theorem root_gap_positive (H r : ℝ) (hH : 0 < H) (hr : 0 < r) :
    0 < r - (-3*H-r) := by linarith

theorem positive_moment_residue_numerator (m0 m1 m2 : ℝ)
    (hm1 : 0 < m1) (hc : m1^2 ≤ m0*m2) :
    0 < 3995*m0*m2-3267*m1^2 := by
  have hp : 0 < m1^2 := sq_pos_of_pos hm1
  nlinarith

theorem nonzero_pulse_amplitude (I b d : ℝ)
    (hI : 0 < I) (hb : b ≠ 0) (hd : 0 < d) :
    I/(6*b*d) ≠ 0 := by
  exact div_ne_zero (ne_of_gt hI) (mul_ne_zero (mul_ne_zero (by norm_num) hb) (ne_of_gt hd))

theorem curvature_tail_nonzero (C a : ℝ) (hC : C ≠ 0) (ha : a ≠ 0) :
    -C*a ≠ 0 := mul_ne_zero (neg_ne_zero.mpr hC) ha

end GUFormalization.WedgeCausalResponse
