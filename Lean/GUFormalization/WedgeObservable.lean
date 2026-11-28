import Mathlib

/- Finite cores only. Metric equations, local ODE existence, covariance and
source/physical interpretation are the separately reviewed written result. -/
namespace GUFormalization.WedgeObservable

theorem moment_discriminant (x y : ℝ) (hy : 0 < y) (hxy : x ≤ y) :
    0 < 3995*y - 3267*x := by nlinarith

theorem above_phantom (P H : ℝ) (hP : 0 < P) (hH : 0 < H) :
    ((P*H^2/2)/(2*P*H^2)-1) = -(3:ℝ)/4 := by
  field_simp
  ring

theorem below_phantom (P H : ℝ) (hP : 0 < P) (hH : 0 < H) :
    ((-P*H^2/2)/(2*P*H^2)-1) = -(5:ℝ)/4 := by
  field_simp
  ring

theorem crossing_boundary (D b : ℝ) (hD : 0 < D) (hb : 0 < b) :
    -D/(8*b) < 0 := by
  apply div_neg_of_neg_of_pos
  · linarith
  · positivity

theorem crossing_density (P H e : ℝ) (hP : 0 < P) (hH : 0 < H)
    (he : e < 3) : 0 < (3-e)*P*H^2 := by positivity

theorem gram_det (z m1 m2 : ℝ) :
    (z*0)*(z*m2)-(z*m1)*(z*m1) = -(z^2)*(m1^2) := by ring

theorem gram_not_psd (m1 m2 : ℝ) (hm : m1 ≠ 0) :
    ¬ m1^2 ≤ 0*m2 := by
  have h : 0 < m1^2 := sq_pos_of_ne_zero hm
  simp only [zero_mul]
  linarith

theorem native_cross_down : (0:ℝ) < 827/50 := by norm_num

theorem native_cross_up : (-(46951389:ℝ)/4000000) < 0 := by norm_num

end GUFormalization.WedgeObservable
