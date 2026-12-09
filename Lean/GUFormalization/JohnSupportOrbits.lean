import Mathlib

/-! Finite algebra/order cores; no formalized Fourier measure or PDE theorem. -/
namespace GUFormalization.JohnSupportOrbits

theorem compose_support_shifts {A : Type*} [AddSemigroup A] (S : Set A) (p q : A)
    (hp : ∀ x ∈ S, x+p ∈ S) (hq : ∀ x ∈ S, x+q ∈ S) :
    ∀ x ∈ S, x+(p+q) ∈ S := by
  intro x hx
  simpa only [add_assoc] using hq (x+p) (hp x hx)

theorem orbit_square (a b c n : ℝ) :
    (a+2*n)^2-(b+4*n)^2+c = (a^2-b^2+c)+(4*a-8*b)*n-12*n^2 := by ring

theorem negative_combined_square : (2:ℝ)^2-4^2 = -12 := by norm_num

theorem eventually_negative_control (a b n : ℝ) (hn : 0<n)
    (ha : a ≤ n^2) (hb : b ≤ n) : a+b*n-12*n^2 < 0 := by
  have hbn : b*n ≤ n*n := mul_le_mul_of_nonneg_right hb (le_of_lt hn)
  have hsq : 0 < n^2 := sq_pos_of_pos hn
  nlinarith

theorem base_only_square : (2:ℝ)^2+0^2+0^2 = 4 := by norm_num
end GUFormalization.JohnSupportOrbits
