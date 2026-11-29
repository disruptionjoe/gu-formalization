import Mathlib

/- Finite algebra only: differential Hessian symmetry, Clifford-real applicability,
   native analytic branch and Rouche/packet arguments are reviewed prose. -/
namespace GUFormalization.WedgeCoupledSector

theorem invariant_unique_fixed {X : Type*} (c : X → X) (p : X → Prop)
    (x : X) (hx : p x) (pres : ∀ y, p y → p (c y))
    (unique : ∀ y, p y → y = x) : c x = x := unique (c x) (pres x hx)

theorem mixed_parity_zero (b : ℝ) (h : b = -b) : b = 0 := by linarith

theorem hessian_decoupling {V : Type*} [AddCommGroup V] [Module ℝ V]
    (h : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (c : V →ₗ[ℝ] V)
    (hinv : ∀ x y, h (c x) (c y) = h x y)
    (x y : V) (hx : c x = x) (hy : c y = -y) : h x y = 0 := by
  have a := hinv x y
  rw [hx, hy, map_neg] at a
  linarith

theorem equivariant_negative_space {V : Type*} [AddCommGroup V] [Module ℝ V]
    (c p : V →ₗ[ℝ] V) (comm : ∀ x, c (p x) = p (c x))
    (x : V) (hx : c x = -x) : c (p x) = -(p x) := by
  rw [comm, hx, map_neg]

theorem real_trace_imaginary (x : ℝ) : (Complex.I * (x : ℂ)).re = 0 := by
  simp

theorem block_eigenvector (p : ℂ →ₗ[ℂ] ℂ) (u v : ℂ)
    (hpu : p u = -6*v) (hpv : p v = -54*u) :
    p (18*u+6*v) = -18*(18*u+6*v) := by
  have hu : p (18*u) = 18*p u := by simpa using p.map_smul (18:ℂ) u
  have hv : p (6*v) = 6*p v := by simpa using p.map_smul (6:ℂ) v
  rw [map_add, hu, hv, hpu, hpv]
  ring

theorem grade_carrier_total : 8128+8256=2^14 := by norm_num

theorem growing_shell : -(4:ℂ)^2-(5*Complex.I)^2=9 := by
  calc
    _ = -16-25*Complex.I^2 := by ring
    _ = _ := by rw [Complex.I_sq]; norm_num

theorem even_cubic (g u : ℝ) : g*g+(-u)^2+g*(-u)^2=g*g+u^2+g*u^2 := by ring

theorem backreaction_not_zero (u : ℝ) (h : u ≠ 0) : u^2 ≠ 0 := pow_ne_zero _ h

theorem growth_disk (s : ℝ) (h : |s-1|<1/4) : 3/4<s := by
  have a := (abs_lt.mp h).1
  linarith

end GUFormalization.WedgeCoupledSector
