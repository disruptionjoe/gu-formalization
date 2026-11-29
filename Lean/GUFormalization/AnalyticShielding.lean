import Mathlib

/- Finite algebra only. Analytic continuation, packet/coarea and physical transfer
   are reviewed prose, not claimed as fully formalized here. -/
namespace GUFormalization.AnalyticShielding

variable {V W U : Type*} [AddCommGroup V] [AddCommGroup W] [AddCommGroup U]
  [Module ℝ V] [Module ℝ W] [Module ℝ U]

theorem factor_kernel (A : V →ₗ[ℝ] W) (C : W →ₗ[ℝ] U)
    (v : V) (h : A v = 0) : (C.comp A) v = 0 := by
  simp [LinearMap.comp_apply, h]

theorem factor_blind (A : V →ₗ[ℝ] W) (R : V →ₗ[ℝ] U)
    (C : W →ₗ[ℝ] U) (hR : R = C.comp A) (v : V) (h : A v = 0) : R v = 0 := by
  rw [hR]; exact factor_kernel A C v h

theorem rotating_kernel (t : ℝ) : -t + t * 1 = 0 := by ring

theorem exceptional_kernel (t m v : ℝ) (h : t ≠ m) (hv : (t-m)*v=0) : v=0 := by
  exact (mul_eq_zero.mp hv).resolve_left (sub_ne_zero.mpr h)

theorem exceptional_vector (m : ℝ) : (m-m)*1=0 := by ring

theorem nonlinear_filter_obstruction (k p w f : ℝ) (hp : p ≠ 0)
    (hf : f ≠ 0) (heq : k*w = -f) (hfilter : p*w=0) : False := by
  have hw : w=0 := (mul_eq_zero.mp hfilter).resolve_left hp
  rw [hw, mul_zero] at heq
  exact hf (by linarith)

theorem filtered_equation (k p w f : ℝ) (heq : k*w = -f)
    (hfilter : p*w=0) : p*f=0 := by
  calc
    p*f = -(p*(-f)) := by ring
    _ = -(p*(k*w)) := by rw [heq]
    _ = -(k*(p*w)) := by ring
    _ = 0 := by rw [hfilter]; ring

theorem gap_remainder (N k : ℝ) : (N-k^2/8)-k^2/8=N-k^2/4 := by ring

theorem gap_bound (N k : ℝ) (h : k^2/4 < N) : k^2/8 < N-k^2/8 := by linarith

theorem trace_gap_remainder (N k : ℝ) : (N-k^2/48)-11*k^2/48=N-k^2/4 := by ring

theorem trace_gap_bound (N k : ℝ) (h : k^2/4 < N) : 11*k^2/48 < N-k^2/48 := by linarith

theorem trace_fixture : -(83/13:ℚ)^2+(86/13:ℚ)^2=3 := by norm_num

theorem trace_core : (36:ℚ)<(86/13:ℚ)^2 := by norm_num

theorem static_receiver : (12:ℚ)*(-5808) = -69696 := by norm_num

theorem trace_selector_at_zero : (0:ℚ)-3 ≠ 0 := by norm_num

end GUFormalization.AnalyticShielding
