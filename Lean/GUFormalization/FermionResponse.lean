import Mathlib

/-! Finite algebra only; native geometry and Fourier/PDE arguments are in the report. -/
namespace GUFormalization.FermionResponse

theorem scalar_resonance_obstruction (lambda t b : ℂ)
    (h : t * lambda - lambda * t = b) : b = 0 := by
  calc b = t * lambda - lambda * t := h.symm
       _ = 0 := by ring

theorem shifted_scalar_survivor (lambda mu : ℂ) (hmu : mu ≠ 0) :
    (1 / mu) * (lambda + mu) - lambda * (1 / mu) = 1 := by
  field_simp
  <;> ring

theorem projected_sylvester_obstruction
    {V W : Type*} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W]
    (O : V →ₗ[ℂ] V) (H : W →ₗ[ℂ] W)
    (T B : V →ₗ[ℂ] W) (ell : W →ₗ[ℂ] ℂ)
    (v : V) (lambda : ℂ)
    (hO : O v = lambda • v)
    (hH : ∀ w, ell (H w) = lambda * ell w)
    (hS : T (O v) - H (T v) = B v) : ell (B v) = 0 := by
  rw [← hS, map_sub, hO, map_smul, map_smul, hH]
  simp

theorem square_zero_receiver {V : Type*} [AddCommGroup V] [Module ℂ V]
    (L : V →ₗ[ℂ] V) (v : V) (h : L.comp L = 0) : L (L v) = 0 := by
  have hh := LinearMap.congr_fun h v
  simpa using hh

theorem norm_ratio : (32 / 3 : ℝ) / (64 / 3) = 1 / 2 := by norm_num

theorem positive_secular_lower (c t : ℝ) (hc : 0 < c) (ht : 0 < t) :
    0 < c * t := mul_pos hc ht

end GUFormalization.FermionResponse
