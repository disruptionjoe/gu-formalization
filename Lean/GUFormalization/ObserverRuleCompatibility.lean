import Mathlib

/- Finite cores only; operator-domain and native-symbol proofs are in the report. -/
namespace GUFormalization.ObserverRuleCompatibility

theorem central_normalization {R : Type*} [Ring R]
    (ai a c : R) (h : ai*a=1) : ai*(a*c)=c := by
  rw [← mul_assoc, h, one_mul]

theorem no_descent {X Y Z : Type*} [Zero Y] [Zero Z]
    (q : X → Y) (e : X → Z) (r : X)
    (hq : q r=0) (he : e r ≠ 0)
    (d : Y → Z) (hd : d 0=0) (hi : ∀ x, d (q x)=e x) : False := by
  apply he
  rw [← hi r, hq, hd]

theorem conormal_receiver_nonzero : (108:ℚ) ≠ 0 := by norm_num

theorem three_horizontal_receivers : (6:ℚ)^2+(-6)^2+6^2=108 := by norm_num

theorem phase_linearity {V : Type*} [AddCommGroup V] [Module ℂ V]
    (f : V →ₗ[ℂ] V) (a : ℂ) (x : V) : f (a • x)=a • f x := by
  exact f.map_smul a x

theorem scalar_idempotent_positive (m : ℝ) (hm : 0 < m)
    (h : m * m = m) : m=1 := by nlinarith

theorem unit_moments_zero_variance (m1 m2 : ℝ)
    (h1 : m1=1) (h2 : m2=1) : m2-2*m1+1=0 := by rw [h1,h2]; norm_num

theorem nonzero_factorial_receiver (r : ℕ) :
    (Nat.factorial (r+1) : ℝ) * 6 ≠ 0 := by
  positivity

theorem scalar_commutant_diagonal (a b : ℂ) (h : a-b=0) : a=b := by
  exact sub_eq_zero.mp h

end GUFormalization.ObserverRuleCompatibility
