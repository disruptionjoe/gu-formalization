import Mathlib

/-! Algebra used by the temporal Ward cancellation. Native functional naturality,
boundary derivative bounds and physical constraint domains are not formalized here. -/
namespace GUFormalization.DiracResidualBoundary

variable {V W K : Type*} [AddCommGroup V] [AddCommGroup W] [AddCommGroup K]

/-- Connection Ward identity projected to the kernel. -/
theorem kernel_forcing (Pi : V →+ K) (P : V →+ V) (M B : W →+ V)
    (v : V) (l₀ l₁ : W) (hP : Pi (P v) = 0) (hM : Pi (M l₀) = 0)
    (hB : B l₁ = -(P v) - M l₀) : Pi (B l₁) = 0 := by
  rw [hB, map_sub, map_neg, hP, hM]
  simp

/-- Skew transport and isotropy turn the mixed Ward term into the metric term. -/
theorem transported_ward (Rd Md : V →+ W) (P : V →+ V) (M B : W →+ V)
    (v : V) (l₀ l₁ : W) (hB : B l₁ = -(P v) - M l₀)
    (hskew : Rd (P v) = -(Md v)) (hiso : Rd (M l₀) = 0) :
    Rd (B l₁) = Md v := by
  rw [hB, map_sub, map_neg, hskew, hiso]
  simp

/-- Once other Schur terms vanish, the two Ward contributions cancel. -/
theorem temporal_cancellation (a b c : W) (ha : a = c) (hb : b = c) :
    a - b = 0 := by rw [ha, hb]; simp

/-- A left-null compatibility equation may be an identity; no new constraint follows. -/
theorem null_compatibility (n : V →+ W) (O : K →+ V) (theta : K) (chi : V)
    (hleft : n (O theta) = 0) (hpres : chi + O theta = 0) : n chi = 0 := by
  have h := congrArg n hpres
  simpa only [map_add, map_zero, hleft, add_zero] using h

/-- The exact boundary-face dilation witness is nonzero. -/
theorem boundary_dilation (a b : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) :
    2 * a * b ≠ 0 := mul_ne_zero (mul_ne_zero (by norm_num) ha) hb

end GUFormalization.DiracResidualBoundary
