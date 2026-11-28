import Mathlib

/- Finite algebra/sign cores only; conformal geometry, PDE recovery, integrals
and physical state interpretation are separately reviewed written arguments. -/
namespace GUFormalization.ScalaronTensor

theorem tensor_strength (A alpha L : ℝ) (ha : alpha ≠ 0) :
    (A+8*((17:ℝ)/6*alpha)*L)/alpha-2*L/3 = A/alpha+22*L := by
  field_simp
  <;> ring

theorem positive_moment_strength : (66:ℝ)-17*(13068/3995)=2442/235 ∧
    (2442:ℝ)/235>0 := by norm_num

theorem source_positive (k f alpha scale : ℝ) (hk : k ≠ 0)
    (hf : f ≠ 0) (ha : 0 < alpha) (hs : scale ≠ 0) :
    0 < k^2*f^2/(12*alpha*scale^2) := by positivity

theorem root_separation (H r : ℝ) (hH : 0 < H) (hr : 0 < r) :
    0 < r-(-3*H-r) := by linarith

theorem zero_data_growing_residue (I delta : ℝ) (hI : 0 < I)
    (hd : 0 < delta) : -I/delta < 0 := by
  exact div_neg_of_neg_of_pos (neg_neg_of_pos hI) hd

theorem graph_cancellation (z0 z1 s I delta : ℝ) (hd : delta ≠ 0) :
    (z1-s*z0-I)/delta=0 ↔ z1-s*z0=I := by
  rw [div_eq_zero_iff]
  constructor
  · intro h
    rcases h with h | h
    · linarith
    · exact False.elim (hd h)
  · intro h
    left
    linarith

theorem graph_unique (z0 u v s I : ℝ) (hu : u-s*z0=I)
    (hv : v-s*z0=I) : u=v := by linarith

theorem scalar_sign_even (k f alpha scale : ℝ) :
    k^2*(-f)^2/(12*alpha*scale^2)=k^2*f^2/(12*alpha*scale^2) := by ring

theorem tensor_weyl_gain (H r : ℝ) (hH : 0 < H) (hr : 0 < r) :
    0 < (r+H)/(2*(r+3*H)) := by positivity

theorem homogeneous_scalar_control (f alpha scale : ℝ) :
    (0:ℝ)^2*f^2/(12*alpha*scale^2)=0 := by ring

theorem zero_mean_weyl_graph (H r I : ℝ) (hH : H ≠ 0)
    (hr : r+2*H ≠ 0) :
    (I/(r+2*H)-2*H*(I/(r+2*H)/(2*H))=0) ∧
    (-H*(I/(r+2*H))+H*(I/(r+2*H))=0) ∧
    (-H*(I/(r+2*H))-(-3*H-r)*(I/(r+2*H))=I) := by
  have hr' : 2*H+r ≠ 0 := by simpa [add_comm] using hr
  have hr'' : H*2+r ≠ 0 := by simpa [mul_comm] using hr'
  constructor
  · field_simp [hH, hr, hr', hr'']
    <;> ring
  constructor
  · ring
  · calc
      _ = I * (r+2*H) / (r+2*H) := by ring
      _ = I := mul_div_cancel_right₀ I hr

end GUFormalization.ScalaronTensor
