import Mathlib

/-! Finite arithmetic and polynomial cores. Full metric mode admission and physical
scope are supplied by the separately reviewed written proof. -/
namespace GUFormalization.CosmologyTensor

theorem tensor_factor (a B H p : ℝ) :
    a*p^4 + 6*a*H*p^3 + (9*a*H^2-B)*p^2 - 3*H*B*p =
      p*(p+3*H)*(a*p*(p+3*H)-B) := by ring

theorem mass_link (A a H : ℝ) :
    (-A/a-66*H^2) + 17*(A/(17*a)) + 66*H^2 = 0 := by ring

theorem joint_no_nonnegative (s t L : ℝ) (hL : 0 < L)
    (h : t+17*s+22*L=0) : ¬ (0 ≤ s ∧ 0 ≤ t) := by
  rintro ⟨hs,ht⟩
  linarith

theorem joint_strength_bound (x : ℝ) :
    (11:ℝ)/3 ≤ max (-x) (17*x+66) := by
  have h1 := le_max_left (-x) (17*x+66)
  have h2 := le_max_right (-x) (17*x+66)
  linarith

theorem moment_tensor_strength (m0 m1 m2 : ℝ) (hm1 : 0 < m1)
    (hc : m1^2 ≤ m0*m2) :
    0 < 235*m0*m2-198*m1^2 := by
  have hp : 0 < m1^2 := sq_pos_of_pos hm1
  nlinarith

theorem positive_moment_dimensionless_bound (u : ℝ) (hu : u ≤ 1) :
    (2442:ℝ)/235 ≤ 66-(13068:ℝ)/235*u := by linarith

theorem tensor_rate_above_two (H r v : ℝ) (hH : 0 < H) (hr : 0 ≤ r)
    (hv : (2442:ℝ)/235 ≤ v) (he : r*(r+3*H)=v*H^2) :
    2*H < r := by
  by_contra hn
  have hb : r ≤ 2*H := le_of_not_gt hn
  have h1 : 0 ≤ (2*H-r)*(r+5*H) := mul_nonneg (by linarith) (by linarith)
  have h2 : 0 < H^2 := sq_pos_of_pos hH
  have h3 : 0 ≤ (v-2442/235)*H^2 := mul_nonneg (by linarith) (le_of_lt h2)
  nlinarith

theorem growing_weyl_nonzero (H r : ℝ) (hH : 0 < H) (hr : 0 < r) :
    r*(r+H) ≠ 0 := ne_of_gt (mul_pos hr (by linarith))

end GUFormalization.CosmologyTensor
