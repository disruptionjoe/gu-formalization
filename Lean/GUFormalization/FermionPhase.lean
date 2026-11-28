import Mathlib

/-! Finite charge and phase cores only. No operator domain, physical charge,
Majorana particle, or source-GU conclusion is formalized here. -/
namespace GUFormalization.FermionPhase

theorem derivative_components (a b c d : ℤ)
    (h₁ : b = d) (h₂ : a = c) : (a,b,c,d) = (a,b,a,b) := by
  subst c; subst d; rfl

theorem cross_cell_joins (a b c d : ℤ)
    (h₁ : b = d) (h₂ : a = c) (h₃ : b = a) :
    (a,b,c,d) = (a,a,a,a) := by
  subst c; subst d; subst b; rfl

theorem balanced_charge (q : ℤ) : -q + q = 0 := by omega

theorem same_charge_two (q : ℤ) : q + q = 0 ↔ q = 0 := by omega

theorem compensator_charge (q : ℤ) : (-2*q) + q + q = 0 := by ring

theorem scalar_bilinear (z u v a : ℂ) (hz : z ≠ 0) :
    (v/z) * a * (z*u) = v*a*u := by field_simp

theorem charge_two_i (m : ℂ) (h : Complex.I * Complex.I * m = m) : m = 0 := by
  rw [Complex.I_mul_I] at h
  linear_combination -h / 2

theorem scalar_schur (a b c e u : ℂ) (ha : a ≠ 0) :
    -c * (-(b*u)/a) + e*u = (e+c/a*b)*u := by field_simp; ring

end GUFormalization.FermionPhase
