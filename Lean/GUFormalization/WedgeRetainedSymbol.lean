import Mathlib

/- Finite scalar/block algebra only. Clifford covariance, semisimplicity,
   frozen native compression and formal Noether descent remain reviewed prose. -/
namespace GUFormalization.WedgeRetainedSymbol

theorem source_dimensions : (2*(13*14/2):ℕ)=182 := by norm_num

theorem transverse_STF_dimension : (13*14/2-1:ℕ)=90 := by norm_num

theorem trace_eigenvalue : (2*(14-2):ℤ)^2=576 := by norm_num

theorem two_block_determinant (k a q r : ℝ) : k*k-(a*q*r)*(a*r)=k^2-a^2*q*r^2 := by ring

theorem Fourier_denominator (k a q r : ℂ) :
    k*k-(Complex.I*r*a*q)*(Complex.I*r*a)=k^2+a^2*r^2*q := by
  calc
    _ = k^2-Complex.I^2*(a^2*r^2*q) := by ring
    _ = _ := by rw [Complex.I_sq]; ring

theorem resolvent_top_left (k a q : ℝ) (hd : k^2-a^2*q ≠ 0) :
    k*(k/(k^2-a^2*q))+(a*q)*(-a/(k^2-a^2*q))=1 := by
  field_simp
  <;> ring

theorem TT_time_pole (k : ℝ) : k^2+4*(k/2)^2*(-1)=0 := by ring

theorem source_pairing_skew (a q s : ℝ) : a*q*s+a*(-q*s)=0 := by ring

theorem order_three_pair_softened : (3+3:ℕ)=4+2 := by norm_num

theorem mixed_order_bound : (3+2:ℕ)=4+1 := by norm_num

theorem kernel_order_bound : (2+2:ℕ)=4 := by norm_num

theorem formal_inverse_coeff1 (j p : ℝ) : p*(-j)+p*j=0 := by ring

theorem formal_inverse_coeff2 (j p n : ℝ) :
    -(p*p*j-n*j)+p*(p*j)-n*j=0 := by ring

theorem gauge_leading_obstruction (e r : ℝ) (he : e≠0) (hr : r≠0) : e*r≠0 := mul_ne_zero he hr

theorem native_fourth_witness : (-(1:ℝ)/(4*(-1/2)))*(1/16)=1/32 := by norm_num

theorem nonzero_fourth_witness : (1/32:ℝ)≠0 := by norm_num

end GUFormalization.WedgeRetainedSymbol
