import Mathlib

/-! Finite algebra only. Native Clifford, PDE/domain and physical claims are not formalized here. -/
namespace GUFormalization.FermionCommonModule

theorem two_channel_zero (a c p q : ℂ) (hp : p=0) (hq : q=0) : a*p+c*q=0 := by simp [hp,hq]
theorem linear_zero (V W : Type*) [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W] (Z : V →ₗ[ℂ] W) : Z 0=0 := Z.map_zero

theorem pure_ratio (a e : ℝ) (ha : a≠0) (he : e≠0) : a*(2*a+14*(-a))/(e*(a+13*(-a)))=a/e := by field_simp; ring

theorem mixed_ratio (a e : ℝ) (ha : a≠0) (he : e≠0) : a*(2*a+14*(-a/12))/(e*(a+13*(-a/12)))= -10*a/e := by field_simp; ring

theorem visible_coefficients (a c : ℂ) (ha : a≠0) : ¬ (c=0 ∧ a+12*c=0) := by
 intro h
 exact ha (by simpa [h.1] using h.2)

theorem mixed_principal (a e g : ℂ) : a*(2*a+14*(-a/12))*0+e*g*(a+12*(-a/12))=0 := by ring

theorem scalar_exception (a : ℂ) : 2*a+14*(-a/7)=0 := by ring

theorem current_incompatibility (q : ℝ) (hq : 0<q) : q≠0 := ne_of_gt hq

end GUFormalization.FermionCommonModule
