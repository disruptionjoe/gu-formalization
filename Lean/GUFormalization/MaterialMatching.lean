import Mathlib

/- Finite arithmetic/identity cores only. The radial ODE, first-zero argument,
Green identity and physical source/readout transfer remain reviewed prose. -/
namespace GUFormalization.MaterialMatching

theorem radius_constant : (6:ℝ)/(6+13068/3995)=3995/6173 := by norm_num

theorem half_radius_constant : (1:ℝ)-(13068/3995)/18=3269/3995 := by norm_num

theorem positive_weight_constant : (0:ℝ)<3269/3995 := by norm_num

theorem radius_inequality (d x : ℝ) (hd : d ≤ 13068/3995)
    (hx : 0 ≤ x) (hb : x < 3995/6173) : d*x < 6*(1-x) := by
  have h := mul_le_mul_of_nonneg_right hd hx
  nlinarith

theorem half_radius_weight (d x : ℝ) (hd : d ≤ 13068/3995)
    (hx : 0 ≤ x) (hb : x ≤ 1/4) :
    1-d*x/(6*(1-x)) ≥ 3269/3995 := by
  have hp : 0 < 6*(1-x) := by linarith
  have hdx := mul_le_mul_of_nonneg_right hd hx
  have ht : d*x/(6*(1-x)) ≤ 726/3995 := by
    apply (div_le_iff₀ hp).2
    nlinarith
  linarith

theorem charge_negative (k a I : ℝ) (hk : 0 < k) (ha : 0 < a)
    (hI : 0 < I) : -(k/(17*a))*I < 0 := by
  have h : 0 < (k/(17*a))*I := by positivity
  linarith

theorem einstein_charge_obstruction (J : ℝ) (hJ : J < 0) : J ≠ 0 := by linarith

theorem curved_trace (A a b K z : ℝ) :
    (A+(6*a+24*b)*K)+a*(z-2*K)-(a+2*b)*(3*z+12*K)+8*a*K
      = A-2*(a+3*b)*z := by ring

theorem wedge_trace (A a z : ℝ) : A-2*(a+3*(5*a/2))*z=A-17*a*z := by ring

theorem contact_coefficients (a : ℝ) : 2*(5*a/2)=5*a ∧ a+2*(5*a/2)=6*a := by
  constructor <;> ring

theorem density_only_not_full (a l rho : ℝ) (ha : a ≠ 0)
    (hl : l ≠ 0) (hr : rho ≠ 0) : 6*a*l*rho ≠ 0 := by
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) ha) hl) hr

end GUFormalization.MaterialMatching
