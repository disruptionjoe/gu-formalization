import Mathlib

/-! Finite real/polynomial kernels for the localized curvature response.
These do not formalize PDE existence, compact support, TT geometry,
commutator identities, gauge reconstruction, or source admission. -/
namespace GUFormalization.LocalizedGravityResponse

theorem fixed_ratio_mass_dichotomy (s t L : ℝ) (hL : 0 < L)
    (h : t + 17*s + 22*L = 0) : s < 0 ∨ t < 0 := by
  by_cases hs : s < 0
  · exact Or.inl hs
  · right
    have hs0 : 0 ≤ s := le_of_not_gt hs
    linarith

theorem fourth_moment_nonzero (J : ℝ) (hJ : J ≠ 0) :
    (24:ℝ)*J ≠ 0 := by
  exact mul_ne_zero (by norm_num) hJ

theorem tensor_pulse_nonzero (a d J I : ℝ)
    (ha : a ≠ 0) (hd : d ≠ 0) (hJ : J ≠ 0) (hI : I ≠ 0) :
    (-2*J/(a*d))*I ≠ 0 := by
  exact mul_ne_zero
    (div_ne_zero (mul_ne_zero (by norm_num) hJ) (mul_ne_zero ha hd)) hI

theorem scalar_pulse_nonzero (H r b d J I : ℝ)
    (hH : 0 < H) (hr : 0 < r) (hb : b ≠ 0)
    (hd : 0 < d) (hJ : 0 < J) (hI : 0 < I) :
    ((3*H*r+12*H^2)*J*I)/(6*b*d) ≠ 0 := by
  have hc : 0 < 3*H*r+12*H^2 :=
    add_pos (mul_pos (mul_pos (by norm_num) hH) hr)
      (mul_pos (by norm_num) (sq_pos_of_pos hH))
  exact div_ne_zero
    (ne_of_gt (mul_pos (mul_pos hc hJ) hI))
    (mul_ne_zero (mul_ne_zero (by norm_num) hb) (ne_of_gt hd))

theorem critical_tensor_coefficient (a L : ℝ) :
    -(-8*(17*a/6)*L)-22*a*L = (2:ℝ)/3*a*L := by
  ring

theorem trace_constraint_cancellation (a b A K x y : ℝ) :
    (2*a+6*b)*x-A*y-(a+2*b)*(3*x+12*K*y)+8*a*K*y =
      -a*x+(2*a*K-(A+6*a*K+24*b*K))*y := by
  ring

theorem divergence_constraint_cancellation (a B K x v d : ℝ) :
    a*((x+5*K)*v+2*K*d)+(B-2*a*K)*v-2*a*K*d =
      (a*(x+3*K)+B)*v := by
  ring

theorem reconstruction_constraint_cancellation (K x v d : ℝ) :
    (x+5*K)*v-2*K*d-2*K*v+2*K*d = (x+3*K)*v := by
  ring

end GUFormalization.LocalizedGravityResponse
