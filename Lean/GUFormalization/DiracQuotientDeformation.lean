import Mathlib

/-! Finite first-order resonance and deformation cores only. The native K95
witness is replayed by exact algebraic arithmetic, not constructed in Lean.
No differentiability theorem, PDE domain, physical quotient or current is claimed. -/
namespace GUFormalization.DiracQuotientDeformation

section LinearCore
variable {K E Q : Type*} [Field K]
variable [AddCommGroup E] [Module K E] [AddCommGroup Q] [Module K Q]

theorem resonant_tangent_receiver_zero
    (M V : E →ₗ[K] E) (D D1 : Q →ₗ[K] Q)
    (F F1 : E →ₗ[K] Q) (ell : Q →ₗ[K] K) (w : E) (lam : K)
    (tangent : ∀ x, F1 (M x) + F (V x) = D (F1 x) + D1 (F x))
    (eig : M w = lam • w) (ker : F w = 0)
    (leftEig : ∀ y, ell (D y) = lam * ell y) :
    ell (F (V w)) = 0 := by
  have h := congrArg ell (tangent w)
  simp only [map_add, eig, map_smul, ker, map_zero, add_zero] at h
  rw [leftEig] at h
  simpa only [smul_eq_mul] using add_left_cancel (show
    lam • ell (F1 w) + ell (F (V w)) = lam • ell (F1 w) + 0 by
      simpa only [smul_eq_mul, add_zero] using h)

theorem no_resonant_tangent
    (M V : E →ₗ[K] E) (D D1 : Q →ₗ[K] Q)
    (F F1 : E →ₗ[K] Q) (ell : Q →ₗ[K] K) (w : E) (lam : K)
    (eig : M w = lam • w) (ker : F w = 0)
    (leftEig : ∀ y, ell (D y) = lam * ell y)
    (receiver : ell (F (V w)) ≠ 0) :
    ¬ (∀ x, F1 (M x) + F (V x) = D (F1 x) + D1 (F x)) := by
  intro h
  exact receiver (resonant_tangent_receiver_zero M V D D1 F F1 ell w lam h eig ker leftEig)

end LinearCore

section RingCore
variable {R : Type*} [Ring R]

theorem first_order_intertwiner (f f1 m v d d1 : R)
    (h : f1*m+f*v=d*f1+d1*f) :
    f1*m-d*f1=d1*f-f*v := by
  calc
    f1*m-d*f1 = (f1*m+f*v)-(d*f1+f*v) := by abel
    _ = (d*f1+d1*f)-(d*f1+f*v) := by rw [h]
    _ = d1*f-f*v := by abel

theorem moving_receiver_forcing (deriv x lam c rhs : R)
    (h : deriv + x*lam+c=lam*x+rhs)
    (comm : x*lam=lam*x) (zero_rhs : rhs=0) : deriv = -c := by
  rw [comm, zero_rhs, add_zero] at h
  have hc : deriv+c=0 := by
    calc
      deriv+c = (deriv+lam*x+c)-lam*x := by abel
      _ = 0 := by rw [h]; simp
  exact eq_neg_of_add_eq_zero_left hc

theorem conjugated_readout_rank_core (f u ui : R) (h : ui*u=1) :
    f*ui*u=f := by rw [mul_assoc,h,mul_one]

end RingCore

theorem nonzero_rescaling (c a : ℂ) (hc : c ≠ 0) (ha : a ≠ 0) :
    a*c ≠ 0 := mul_ne_zero ha hc

theorem native_receiver_nonzero : (3 * Real.sqrt 2 / 8 : ℝ) ≠ 0 := by
  positivity

theorem first_order_secular_derivative (c : ℝ) (t : ℝ) :
    HasDerivAt (fun x : ℝ => (-c) * x) (-c) t := by
  simpa using (hasDerivAt_id t).const_mul (-c)

end GUFormalization.DiracQuotientDeformation
