import Mathlib

/- Finite algebra only. Geometry, PDE asymptotics, variational and source bridges
   remain reviewed prose and exact computation, not formalized here. -/
namespace GUFormalization.CosmoCanonicalRule

theorem right_remainder (p p₁ p₂ q q₁ : ℝ)
    (h₁ : p₁ = p^2/2) (h₂ : p₂ = p^3/2) :
    p₂-3*p*p₁+p^3-q*p+q₁ = q₁-q*p := by rw [h₁,h₂]; ring

theorem nonzero_mode (k p p₁ : ℝ) (hk : k ≠ 0)
    (h : k^2*(p^2-2*p₁)=0) : p₁=p^2/2 := by
  have hz : p^2-2*p₁=0 := (mul_eq_zero.mp h).resolve_left (pow_ne_zero 2 hk)
  linarith

theorem pump_identity (a a₁ a₂ : ℝ) :
    2*(a^2)*(2*a₁^2+2*a*a₂)-3*(2*a*a₁)^2 =
    4*a^2*(a*a₂-2*a₁^2) := by ring

theorem positive_sum (x y : ℝ) (hx:0≤x) (hy:0≤y) (h:x+y=0) :
    x=0 ∧ y=0 := by constructor <;> linarith

theorem cross_factor (a b : ℝ) (ha:a≠0) : a*(0+b/a)-b=0 := by field_simp; ring

theorem shear_coefficient (a alpha beta hd hh : ℝ) :
    a+6*alpha*(hd+hh^2)+12*beta*(hd+2*hh^2)+9*alpha*hh^2-
    3*alpha*(hd+3*hh^2) = a+3*(alpha+4*beta)*(hd+2*hh^2) := by ring

theorem scalar_tensor_link (a alpha r : ℝ) (ha:alpha≠0) :
    a/alpha+11*r/2 = 17*(a/(17*alpha))+11*r/2 := by field_simp

theorem antisymmetric_line (u v w : ℝ) : u*v*w-v*u*w=0 := by ring

theorem decoder_trace (r : ℝ) : -r+4*(21/4 : ℝ) = -r+21 := by ring

theorem derivative_mismatch (h m : ℝ) (hh:h≠0) (hm:m≠0) :
    (17/2 : ℝ)*h*m≠0 := by exact mul_ne_zero (mul_ne_zero (by norm_num) hh) hm

end GUFormalization.CosmoCanonicalRule
