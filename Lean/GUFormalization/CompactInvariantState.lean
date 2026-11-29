import Mathlib

/-! Finite algebraic controls only. The native representation-algebra lift,
closed quadratic forms and analytic domains are reviewed in the report. -/
namespace GUFormalization.CompactInvariantState

theorem compact_vertex_generates (n t : ℂ) (h : t*t = -(1/4 : ℂ)) :
    (n*t)*t = -n/4 := by
  calc
    (n*t)*t = n*(t*t) := mul_assoc _ _ _
    _ = n*(-(1/4 : ℂ)) := by rw [h]
    _ = -n/4 := by ring

theorem shear_conservation (a b d t : ℂ) :
    a+t*b-(d+t*b) = a-d := by ring

theorem origin_covariance (a b d x c : ℂ) :
    a-(d+c*b)-(x-c)*b = a-d-x*b := by ring

theorem shear_cost (a b : ℝ) :
    (-a*b)^2+b^2 = (1+a^2)*b^2 := by ring

theorem positive_shear (a u v : ℝ) (h : u ≠ 0 ∨ v ≠ 0) :
    0 < (u-a*v)^2+v^2 := by
  rcases eq_or_ne v 0 with hv | hv
  · have hu : u ≠ 0 := h.resolve_right (not_ne_iff.mpr hv)
    simpa [hv] using sq_pos_of_ne_zero hu
  · have hp : 0 < v^2 := sq_pos_of_ne_zero hv
    have hn : 0 ≤ (u-a*v)^2 := sq_nonneg _
    linarith

theorem shear_determinant (a : ℝ) : 1*(1+a^2)-(-a)^2 = 1 := by ring

theorem resolvent_recovery (g : ℝ) (h : 1+g ≠ 0) :
    (1/(1+g))⁻¹-1 = g := by field_simp; ring

theorem resolvent_gap (g : ℝ) (h : 1+g ≠ 0) :
    1-1/(1+g) = g/(1+g) := by field_simp; ring

theorem grade_flip (o t : Matrix (Fin 2) (Fin 2) ℂ)
    (h : o*t = -(t*o)) (v : Fin 2 → ℂ)
    (hv : o.mulVec v = v) :
    o.mulVec (t.mulVec v) = -(t.mulVec v) := by
  rw [Matrix.mulVec_mulVec, h, Matrix.neg_mulVec, ← Matrix.mulVec_mulVec, hv]

theorem field97_i : (22 : ZMod 97)^2 = -1 := by decide
theorem field97_sqrt2 : (14 : ZMod 97)^2 = 2 := by decide
theorem field97_sqrt3 : (10 : ZMod 97)^2 = 3 := by decide

theorem quotient_right_inverse_scalar (x : ℂ) :
    3*(4*x)-5*(2*x) = 2*x := by ring

theorem parabolic_corner_dimension : 28*28 + 28*2 + 2*2 = (844 : ℕ) := by norm_num

theorem quotient_dimensions : (14*128, 15*128-14*128) = (1792, 128) := by norm_num

theorem quotient_current_pullback {m n : ℕ}
    (f : Matrix (Fin m) (Fin n) ℂ) (c : Matrix (Fin n) (Fin n) ℂ)
    (t : Matrix (Fin m) (Fin m) ℂ)
    (h : f*c = t*f) (ht : t.conjTranspose = -t) :
    c.conjTranspose*(f.conjTranspose*f)+(f.conjTranspose*f)*c = 0 := by
  calc
    c.conjTranspose*(f.conjTranspose*f)+(f.conjTranspose*f)*c =
        (f*c).conjTranspose*f+f.conjTranspose*(f*c) := by
      simp only [Matrix.conjTranspose_mul, Matrix.mul_assoc]
    _ = (t*f).conjTranspose*f+f.conjTranspose*(t*f) := by rw [h]
    _ = 0 := by simp [Matrix.conjTranspose_mul, ht, Matrix.mul_assoc]

end GUFormalization.CompactInvariantState
