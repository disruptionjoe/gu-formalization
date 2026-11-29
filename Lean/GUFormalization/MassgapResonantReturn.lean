import Mathlib

/- Finite homological algebra and exact fixture arithmetic only.
Native Phi, full Clifford decomposition and function-space graph assumptions
remain in the written derivation and independent review. -/
namespace GUFormalization.MassgapResonantReturn
variable {V W U : Type*} [AddCommGroup V] [AddCommGroup W] [AddCommGroup U]
  [Module ℂ V] [Module ℂ W] [Module ℂ U]

theorem range_obstruction (L : V →ₗ[ℂ] W) (r : W →ₗ[ℂ] U)
    (f : W) (hn : ∀ v, r (L v) = 0) (hf : r f ≠ 0)
    (v : V) (h : L v = -f) : False := by
  have hz := hn v
  rw [h, map_neg] at hz
  exact hf (neg_eq_zero.mp hz)

theorem nonlinear_base_obstruction (L : V →ₗ[ℂ] W)
    (A : V →ₗ[ℂ] W) (r : W →ₗ[ℂ] U) (f : W)
    (hn : ∀ v, r (L v) = 0) (ha : ∀ v, r (A v) = 0)
    (hf : r f ≠ 0) (w n : V) (h : L w + A n = -f) : False := by
  have hz := congrArg r h
  simp only [map_add, map_neg, hn, ha, zero_add] at hz
  exact hf (by simpa using hz.symm)

theorem separated_frequency (a b z : ℂ) (h : a ≠ b)
    (heq : (a-b)*z=0) : z=0 := by
  exact (mul_eq_zero.mp heq).resolve_left (sub_ne_zero.mpr h)

theorem receiver_identity (k q b c : ℂ) :
    (k*b-2*q*c) - k/2*(2*b+k*c) = -(k^2+4*q)/2*c := by ring

theorem resonant_receiver (k q b c : ℂ) (h : k^2+4*q=0) :
    (k*b-2*q*c) - k/2*(2*b+k*c)=0 := by
  rw [receiver_identity, h]; ring

theorem first_shell : -(27/2:ℚ)^2+(21/2:ℚ)^2+6^2 = -36 := by norm_num
theorem second_shell : -(-9:ℚ)^2+(-3)^2+(-6)^2 = -36 := by norm_num
theorem output_shell : -(9/2:ℚ)^2+(15/2:ℚ)^2 = 36 := by norm_num
theorem first_core : (36:ℚ)<(21/2:ℚ)^2+6^2 := by norm_num
theorem second_core : (36:ℚ)<(-3:ℚ)^2+(-6)^2 := by norm_num
theorem output_core : (36:ℚ)<(15/2:ℚ)^2 := by norm_num
theorem receiver_nonzero : (-1080:ℚ) ≠ 0 := by norm_num
theorem scaled_receiver_nonzero (x : ℝ) (h : x ≠ 0) : x^2*(-1080) ≠ 0 := by
  exact mul_ne_zero (pow_ne_zero _ h) (by norm_num)
end GUFormalization.MassgapResonantReturn
