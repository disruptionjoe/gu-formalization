import Mathlib
/-! Limited coefficient algebra only. Native geometry and functional domains are written proofs. -/
namespace GUFormalization.BoundaryClosedBase
/-- Vanishing affine function on two distinct face points kills its slope. -/
theorem face_slope (a b u v : ℝ) (hu : a*u+b=0) (hv : a*v+b=0)
    (hne : u ≠ v) : a=0 := by
  have h : a*(u-v)=0 := by nlinarith
  rcases mul_eq_zero.mp h with h | h
  · exact h
  · exact False.elim (hne (sub_eq_zero.mp h))
theorem nonzero_face (a b : ℝ) (hb : b ≠ 0) (h : 2*a*b=0) : a=0 := by
  rcases mul_eq_zero.mp h with h | h
  · rcases mul_eq_zero.mp h with h | h
    · norm_num at h
    · exact h
  · exact False.elim (hb h)
/-- Exact completion used after spatial acceleration elimination. -/
theorem spatial_elimination (d r v : ℝ) (hd : d ≠ 0) (hv : v=r/d) :
    r*v-d*v*v/2=r*r/(2*d) := by
  rw [hv]; field_simp; ring
end GUFormalization.BoundaryClosedBase
