import Mathlib

/- Finite coefficients only. Covariant operators, domains and source-current
span/physical transfer remain explicitly reviewed prose. -/
namespace GUFormalization.NativeContact

theorem ambient_gram (pq p q : ℝ) :
    pq-p*q+(4:ℝ)/4*p*q+10/4*p*q=pq+5/2*p*q := by ring

theorem trace_eigenvalue : (1:ℝ)+4*(5/2)=11 := by norm_num

theorem trace_inverse : (5:ℝ)/2+(-5/22)+4*(5/2)*(-5/22)=0 := by norm_num

theorem reversal_involution : (-1:ℝ)/2+(-1/2)+4*(-1/2)*(-1/2)=0 := by norm_num

theorem lifted_trace : (5:ℝ)/2+(-1/2)+4*(5/2)*(-1/2)= -3 := by norm_num

theorem general_factor (a b : ℝ) : -2*a*(1/2+b)= -a-2*a*b := by ring

theorem wedge_scalar (A a K z : ℝ) :
    A+66*a*K-2*a*((z+3*K)+(5/2)*(3*z+12*K))=A-17*a*z := by ring

theorem normal_trace_condition (u v w : ℝ) :
    -(u/2+v+w/2)= -3*u ↔ v+w/2=5*u/2 := by constructor <;> intro h <;> linarith

theorem target_normal_trace : -(1/2+(0:ℝ)+5/2)= -3 := by norm_num

theorem horizontal_mismatch (u : ℝ) (hu : u ≠ 0) : -u/2 ≠ -3*u := by
  intro h
  apply hu
  linarith

theorem trace_map_composition (c d t : ℝ) :
    d*t+c*(t+4*d*t)=(c+d+4*c*d)*t := by ring

theorem amplitude (h U l m : ℝ) (hh : h ≠ 0) :
    h*U/2=l*(h*m/2) ↔ U=l*m := by
  constructor
  · intro e
    have e' : h*(U-l*m)=0 := by nlinarith [e]
    exact sub_eq_zero.mp ((mul_eq_zero.mp e').resolve_left hh)
  · intro e
    rw [e]
    ring

end GUFormalization.NativeContact
