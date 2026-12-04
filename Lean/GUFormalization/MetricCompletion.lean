import Mathlib
/-! Limited arithmetic, dispersion and perturbation certificates only.
The BH tensor identity and analytic IFT argument are written proofs. -/
namespace GUFormalization.MetricCompletion

theorem omega_cross : -(7:ℚ)/8+25/2=93/8 := by norm_num

theorem ricci_trace (s : ℝ) : -s/2+s/4 = -s/4 := by ring

theorem baseline_cross (s : ℝ) :
  2*((1/4)*(-s/2)+(-5/4)*(s/4))+5*(-10)*(-s/4)=(93/8)*s := by ring

theorem leading_root (b c0 : ℝ) :
  -(99/2)*(b*c0^2-b*c0^2)=0 := by ring

theorem first_correction (b c0 p : ℝ) (hb : b ≠ 0) (hc : c0 ≠ 0) :
  99*b*c0*(-p/(99*b*c0))+p=0 := by
  field_simp
  <;> ring

theorem remainder_nonzero (a r : ℝ) (h : |r| < |a|) : a+r ≠ 0 := by
  intro hz
  have hr : r = -a := by linarith
  rw [hr, abs_neg] at h
  exact (lt_irrefl _ h)

end GUFormalization.MetricCompletion
