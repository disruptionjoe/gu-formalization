import Mathlib

/-! Finite algebra for localized packet response. This file does not formalize
the coarea theorem, PV integral estimates, native matrices or source applicability. -/
namespace GUFormalization.PacketResponse

def m (q x : ℚ) : ℚ := x * (x^2 - 48*q) * (x^2 + 4*q)
def h (q x : ℚ) : ℚ :=
  x^4 - 12*x^3 + (144-44*q)*x^2 + (528*q-1728)*x +
    20736-6336*q-192*q^2

theorem forced_denominator (q : ℚ) : m q (-12) = 2304*(q-3)*(q+36) := by
  unfold m; ring

theorem divided_difference (q x : ℚ) :
    (x+12)*h q x = m q x - m q (-12) := by
  unfold h m; ring

theorem denominator_nonzero (q : ℚ) (ha : q ≠ 3) (hb : q ≠ -36) :
    m q (-12) ≠ 0 := by
  rw [forced_denominator]
  exact mul_ne_zero (mul_ne_zero (by norm_num) (sub_ne_zero.mpr ha))
    (by intro hz; apply hb; linarith)

theorem fixed_output_derivative : (-8/9 : ℚ) - (-4/3) = 4/9 := by norm_num
theorem john_resonance_first : (144 : ℚ) + 4*(-141/4) = 3 := by norm_num
theorem john_resonance_second : (144 : ℚ) + 4*(-45) = -36 := by norm_num
theorem john_first_chart_nonzero : (-20445/2 : ℚ) ≠ 0 := by norm_num
theorem john_second_chart_nonzero : (-16560 : ℚ) ≠ 0 := by norm_num

theorem two_limits_jump (c a : ℂ) :
    (c + Complex.I*a) - (c - Complex.I*a) = 2*Complex.I*a := by ring

theorem shell_amplitude_is_homogeneous {E : Type*}
    [AddCommGroup E] [Module ℂ E] (L : E →ₗ[ℂ] E) (f n : E) (d : ℂ)
    (hLF : L f = -d • n) (hd : d = 0) : L f = 0 := by simp [hd] at hLF; exact hLF

end GUFormalization.PacketResponse
