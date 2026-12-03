import Mathlib

/- Finite spectral obstruction and scalar normalization. The full Clifford
assembly and PDE existence are not formalized by this file. -/
namespace GUFormalization.JohnCubicContinuation

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem projected_forcing_obstructs (L R : V →ₗ[ℝ] V) (f : V)
    (hkill : R.comp L = 0) (hforce : R f ≠ 0) :
    ¬ ∃ v, L v = -f := by
  rintro ⟨v, hv⟩
  have hz : R (L v) = 0 := by
    have h := LinearMap.congr_fun hkill v
    simpa using h
  rw [hv, map_neg] at hz
  exact hforce (neg_eq_zero.mp hz)

theorem residue_nonzero : (109248 / 235 : ℝ) ≠ 0 := by norm_num

theorem phase_shift_normalization :
    (12 : ℝ) * (9104 / 235) = 109248 / 235 := by norm_num

theorem cyclic_projection_identity (x : ℝ) :
    (x + 12) * (x^2 / 288 - x / 24) = x * (x^2 - 144) / 288 := by ring

theorem third_harmonic_denominator :
    (-12 : ℝ) * ((-12)^2 - 1296) = 13824 := by norm_num

end GUFormalization.JohnCubicContinuation
