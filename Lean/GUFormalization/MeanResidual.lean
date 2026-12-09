import Mathlib

/-! Elementary residual-moment coefficient controls; no formal PDE theorem. -/
namespace GUFormalization.MeanResidual

theorem fast_weighted_coefficient :
    -(1306368:ℚ)/31+6*(157452960/4619)=750068928/4619 := by norm_num

theorem fast_response_coefficient :
    ((750068928:ℚ)/4619)/(12*6)=10417624/4619 := by norm_num

theorem cancellation_leaves_polynomial (e b l t E : ℝ) (hl : l ≠ 0) :
    e^4*b/(12*l)*(E-1-l*t)+e^4*(-b/l)/12*(E-1) = -e^4*b*t/12 := by
  field_simp
  <;> ring

theorem residual_moment_split (b c l : ℝ) : b+l*c=0 ↔ b= -l*c := by constructor <;> intro h <;> linarith
end GUFormalization.MeanResidual
