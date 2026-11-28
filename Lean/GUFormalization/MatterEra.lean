import Mathlib

/-! Finite algebra and order cores only. The FLRW equations, ODE existence,
analytic integration and source/clock transfer are reviewed in the report. -/
namespace GUFormalization.MatterEra

theorem flow_upper (e de q : ℝ) (hq : 0 ≤ q)
    (he : de = -(3 / 2 : ℝ) * e * (2 - e) - q) :
    de ≤ -(3 / 2 : ℝ) * e * (2 - e) := by linarith

theorem band_decreases (e de : ℝ) (h0 : 0 < e) (h2 : e < 2)
    (h : de ≤ -(3 / 2 : ℝ) * e * (2 - e)) : de < 0 := by
  have hp : 0 < e * (2 - e) := mul_pos h0 (by linarith)
  nlinarith

theorem logodds_rate (e de q : ℝ) (h0 : e ≠ 0) (h2 : 2 - e ≠ 0)
    (h : de = -(3 / 2 : ℝ) * e * (2 - e) - q) :
    2 * de / (e * (2 - e)) = -3 - 2 * q / (e * (2 - e)) := by
  rw [h]
  field_simp

theorem duration_from_integral (dt g0 g1 lo hi : ℝ)
    (hflow : g1 - g0 ≤ -3 * dt) (hlo : lo ≤ g1) (hhi : g0 ≤ hi) :
    dt ≤ (hi - lo) / 3 := by linarith

theorem narrow_band_odds :
    ((8 / 5 : ℝ) * (2 - 7 / 5)) / ((7 / 5) * (2 - 8 / 5)) = 12 / 7 := by
  norm_num

theorem scale_factor_control : (12 / 7 : ℝ) < (6 / 5) ^ 3 := by norm_num

theorem positive_chart_highH (e lo chi z : ℝ)
    (hel : lo ≤ e) (hden : 0 < 2 * (2 - e))
    (hc : 2 * (2 - lo) ≤ chi) (hF : chi < 2 * (2 - e) * z) : 1 < z := by
  by_contra hz
  have hz' : z ≤ 1 := le_of_not_gt hz
  have hp := mul_nonneg (le_of_lt hden) (sub_nonneg.mpr hz')
  nlinarith

theorem reference_threshold (chi spread : ℝ)
    (hs : 0 < spread) (hcap : spread ≤ 2178 / 799)
    (hrel : chi * spread = 13068 / 3995) : (6 / 5 : ℝ) ≤ chi := by
  by_contra h
  have hc : chi < (6 / 5 : ℝ) := lt_of_not_ge h
  have hp := mul_pos (sub_pos.mpr hc) hs
  nlinarith

theorem lowerH_countercontrol : (0 : ℝ) < 1367 / 1800 := by norm_num

theorem eds_quartic_nonzero (b : ℝ) (hb : 0 < b) : 8 * b ≠ 0 := by
  positivity

theorem GR_dust_contrast : (0 : ℝ) > -(3 / 2 : ℝ) * (3 / 2) * (2 - 3 / 2) := by
  norm_num

end GUFormalization.MatterEra
