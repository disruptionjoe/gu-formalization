import Mathlib

/- Finite coefficient and filtered-order cores only. No PDE, native stress,
   Clifford carrier, or source applicability theorem is asserted by this file. -/
namespace GUFormalization.NativeMatterOrder

theorem trace_multiplier (a q t : ℝ) :
    -a*q*t + 6*a*(4*q-q)*t = 17*a*q*t := by ring

theorem trace_kernel (a q t : ℝ) (ha : a ≠ 0) (hq : q ≠ 0)
    (h : 17*a*q*t=0) : t=0 := by
  rcases mul_eq_zero.mp h with hleft | ht
  · exact False.elim ((mul_ne_zero (mul_ne_zero (by norm_num) ha) hq) hleft)
  · exact ht

theorem component_kernel (a q t x z : ℝ) (ha : a ≠ 0) (hq : q ≠ 0)
    (ht : t=0) (h : -a*q*x+6*a*z*t=0) : x=0 := by
  subst t
  simp only [mul_zero, add_zero] at h
  exact (mul_eq_zero.mp h).resolve_left (mul_ne_zero (neg_ne_zero.mpr ha) hq)

theorem nonzero_after_injective {V W : Type*} [Zero V] [Zero W]
    (f : V → W) (hf : Function.Injective f) (h0 : f 0=0)
    (v : V) (hv : v ≠ 0) : f v ≠ 0 := by
  intro h
  apply hv
  apply hf
  simpa [h0] using h

theorem quadratic_third_difference (a b c z : ℝ) :
    (a+b*(z+3)+c*(z+3)^2)-3*(a+b*(z+2)+c*(z+2)^2)
      +3*(a+b*(z+1)+c*(z+1)^2)-(a+b*z+c*z^2)=0 := by ring

theorem cubic_third_difference (a z : ℝ) :
    a*(z+3)^3-3*a*(z+2)^3+3*a*(z+1)^3-a*z^3=6*a := by ring

theorem quadratic_cannot_match_cubic (a b c d : ℝ) (hd : d ≠ 0) :
    ¬ (∀ z : ℝ, a+b*z+c*z^2=d*z^3) := by
  intro h
  have h0 := h 0
  have h1 := h 1
  have h2 := h 2
  have h3 := h 3
  norm_num at h0 h1 h2 h3
  apply hd
  linarith

theorem differential_weight_gap (m : ℕ) (hm : 1 ≤ m) : 2 < m+2 := by omega

theorem direct_row_bound (metricJets matterJets : ℕ)
    (h : metricJets+matterJets ≤ 2) : metricJets+matterJets < 3 := by omega

theorem mixed_row_outside_bound : ¬ (3+0 : ℕ) ≤ 2 := by omega

theorem null_transfer (a t : ℝ) : -a*0*t=0 := by ring

theorem cubic_scale (z a q t : ℝ) : -a*(z^2*q)*(z*t)=z^3*(-a*q*t) := by ring

end GUFormalization.NativeMatterOrder
