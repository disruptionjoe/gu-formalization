import Mathlib

/-! Limited algebra cores only; no formalized Banach-flow or native PDE theorem. -/
namespace GUFormalization.MeanPreparation

theorem growing_trace_rate : (Real.sqrt 3)^2=3 := by
  exact Real.sq_sqrt (by norm_num)

theorem second_source_witness : (337920:ℝ)/13 ≠ 0 := by norm_num

theorem prepared_remainder_identity (e l q2 E t : ℝ) (hl : l ≠ 0) :
    e^4*q2/(12*l^2)*(E-1-l*t) =
    e^4*q2*E/(12*l^2) - e^4*q2*(1+l*t)/(12*l^2) := by ring

theorem growth_sensitivity {d final multiplier tolerance : ℝ}
    (hm : 0 < multiplier) (h : final=multiplier*d)
    (hb : |final| ≤ tolerance) : |d| ≤ tolerance/multiplier := by
  apply (le_div_iff₀ hm).2
  rw [h, abs_mul, abs_of_pos hm] at hb
  nlinarith

theorem quadratic_source_chain_constant : (2:ℕ)*6+6*2=24 := by norm_num

end GUFormalization.MeanPreparation
