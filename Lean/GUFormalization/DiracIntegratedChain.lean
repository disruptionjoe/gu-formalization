import Mathlib

/-! Finite algebra supporting the integrated bulk calculation.
This file does not formalize the native action, a functional domain, or gauge positivity.
-/
namespace GUFormalization.DiracIntegratedChain

/-- One symplectic source channel, including its time-boundary generator. -/
theorem canonical_shift (w₁ w₂ dw₁ dw₂ q dq : ℝ) :
    ((-2 * w₁ * (dw₂ + dq / 2) + 2 * (w₂ + q / 2) * dw₁) / 2
      + w₁ * dq) =
    (-2 * w₁ * dw₂ + 2 * w₂ * dw₁) / 2 + (dw₁ * q + w₁ * dq) / 2 := by
  ring

/-- Exact elimination of an algebraic kernel variable. -/
theorem kernel_completion (c d n : ℝ) (hc : c ≠ 0) :
    c * n ^ 2 / 2 + d * n =
      c * (n + d / c) ^ 2 / 2 - d ^ 2 / (2 * c) := by
  field_simp
  <;> ring

/-- The second-class bordered block is injective irrespective of its E block. -/
theorem bordered_injective {V : Type*} [AddCommGroup V]
    (D E : V →+ V) (hD : Function.Injective D) (u v : V)
    (hv : D v = 0) (hu : -D u + E v = 0) : u = 0 ∧ v = 0 := by
  have v0 : v = 0 := hD (by simpa using hv)
  subst v
  have u0 : D u = 0 := by simpa using hu
  exact ⟨hD (by simpa using u0), rfl⟩

/-- Nonzero leading coefficient remains nonzero under a strictly smaller error. -/
theorem controlled_coefficient (a r : ℝ) (ha : 0 < a) (hr : |r| < a) :
    0 < a + r := by
  have := (abs_lt.mp hr).1
  linarith

/-- Exact residual Schur equation; singularity is not classified as gauge. -/
theorem residual_schur (d b c e p q l m t : ℝ) (hd : d ≠ 0) :
    q - m - c * ((p - l - b * t) / d) - e * t =
      q - m - c * ((p - l) / d) - (e - c * b / d) * t := by
  field_simp
  <;> ring

/-- Full K95 spatial-trace witness has nonzero acceleration coefficient. -/
theorem spatial_trace_positive : (0 : ℚ) < 3 / 64 := by norm_num

end GUFormalization.DiracIntegratedChain
