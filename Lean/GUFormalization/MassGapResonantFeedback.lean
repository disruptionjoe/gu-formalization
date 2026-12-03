import Mathlib

/- Finite algebraic consequences only, not the Clifford projection or PDE. -/
namespace GUFormalization.MassGapResonantFeedback

variable {K : Type*} [Field K]

theorem nonzero_minor_excludes_scalar (a b c d : K)
    (h : a*d-b*c ≠ 0) : ¬ ∃ z, c=z*a ∧ d=z*b := by
  rintro ⟨z, hc, hd⟩
  apply h
  rw [hc, hd]
  ring

theorem native_minor_nonzero : (-288 : ℂ) ≠ 0 := by norm_num

theorem next_shell_identity (q₁ q₂ b : ℝ) :
    4*q₁+q₂+4*b = 2*(q₁+q₂+2*b)+2*q₁-q₂ := by ring

theorem triad_next_shell : (4 : ℝ)*(-36)-36+4*54 = 36 := by norm_num

theorem second_jet_factors :
    (-(1/6 : ℝ)*180 = -30) ∧ ((2/3 : ℝ)*180 = 120) := by
  constructor <;> norm_num

end GUFormalization.MassGapResonantFeedback
