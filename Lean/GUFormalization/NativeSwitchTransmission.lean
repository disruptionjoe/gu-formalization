import Mathlib
/-! Limited algebraic controls; no D2 PDE or 1920-dimensional operator formalization. -/
namespace GUFormalization.NativeSwitchTransmission
 theorem fixed_trace_iff (u b : ℝ) : u - 2*b = u ↔ b = 0 := by
  constructor <;> intro h <;> linarith
 theorem cotangent_flux (p u : ℝ) : (-p)*(-u) = p*u := by ring
 theorem unchanged_view (a b : ℝ) (h : b=0) : a+b=a-b := by rw [h]; ring
 theorem minus_trace_zero (v : ℝ) (h : -v=v) : v=0 := by linarith
 theorem defect_coefficient_nonzero : (-1/2 : ℚ) ≠ 0 := by norm_num
 theorem defect_square (z : ℂ) (h : z*z = -4) : ((-1/2 : ℂ)*z)^2 = -1 := by
  calc
   ((-1/2 : ℂ)*z)^2 = (1/4 : ℂ)*(z*z) := by ring
   _ = -1 := by rw [h]; norm_num
 theorem injective_symbol_removes_jump {V : Type*} [AddCommGroup V] [Module ℝ V]
   (A : V →ₗ[ℝ] V) (ha : Function.Injective A) (u v : V)
   (h : A (v-u)=0) : v=u := by
  have hz : A (v-u)=A 0 := by simpa using h
  exact sub_eq_zero.mp (ha hz)
end GUFormalization.NativeSwitchTransmission
