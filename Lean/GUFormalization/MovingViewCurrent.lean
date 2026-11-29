import Mathlib

/-! Finite moving-identity, sum, jet-coefficient and transport cores only.
No differentiable flow, native Clifford representation, PSD spectral quotient,
PDE domain or physical quantum state is constructed here. -/
namespace GUFormalization.MovingViewCurrent

section RingCore
variable {R : Type*} [Ring R]

theorem moving_current_derivative (qdot q m b c : R)
    (h : qdot + q*m = b*q) :
    qdot*c + q*c*m = b*q*c + q*(c*m-m*c) := by
  have hq : qdot = b*q-q*m := eq_sub_of_add_eq h
  rw [hq]
  noncomm_ring

theorem output_basis_term_vanishes (b q c n : R)
    (h : q*c*n=0) : b*q*c*n=0 := by
  calc
    b*q*c*n = b*(q*c*n) := by noncomm_ring
    _ = 0 := by rw [h, mul_zero]

theorem conjugated_current_transport (q u ui c : R)
    (left : ui*u=1) : q*ui*(u*c*ui)*u=q*c := by
  calc
    q*ui*(u*c*ui)*u = q*(ui*u)*c*(ui*u) := by noncomm_ring
    _ = q*c := by rw [left]; simp

theorem moving_kernel_defect (qdot q m b c n : R)
    (h : qdot+q*m=b*q) (hc : q*c*n=0) :
    (qdot*c+q*c*m)*n = q*(c*m-m*c)*n := by
  rw [moving_current_derivative qdot q m b c h, add_mul]
  rw [output_basis_term_vanishes b q c n hc, zero_add]
end RingCore

section SumCore
variable {n i : Type*} [Fintype n]

theorem summed_current_identity (s : Finset i)
    (C : Matrix n n ℂ) (H : i → Matrix n n ℂ)
    (h : ∀ j ∈ s, C.conjTranspose * H j + H j * C = 0) :
    C.conjTranspose * (∑ j ∈ s, H j) + (∑ j ∈ s, H j) * C = 0 := by
  rw [Matrix.mul_sum, Matrix.sum_mul, ← Finset.sum_add_distrib]
  exact Finset.sum_eq_zero h

end SumCore

theorem nonnegative_sum_zero_iff {i : Type*} (s : Finset i) (f : i → ℝ)
    (h : ∀ j ∈ s, 0 ≤ f j) :
    (∑ j ∈ s, f j)=0 ↔ ∀ j ∈ s, f j=0 := by
  exact Finset.sum_eq_zero_iff_of_nonneg h

theorem varying_jet_coefficient {E : Type*} [AddCommGroup E] [Module ℝ E]
    (a b : E) (h : ∀ t : ℝ, a + t • b = 0) : a=0 ∧ b=0 := by
  have ha : a=0 := by simpa using h 0
  have hb : b=0 := by simpa [ha] using h 1
  exact ⟨ha,hb⟩

theorem moving_metric_and_current (gdot left right : ℝ)
    (transport : gdot+left+right=0) (current : left+right=0) :
    gdot=0 := by linarith

theorem scalar_memory_normalization (a b : ℝ) (h : a ≠ b) :
    Real.exp (-2*a) ≠ Real.exp (-2*b) := by
  intro he
  have hv := Real.exp_injective he
  apply h
  linarith

theorem common_phase_axes (z : ℂ) (hz : z ≠ 0)
    (real_axis_skew : z.re = 0) (imag_axis_skew : (z*Complex.I).re=0) :
    False := by
  apply hz
  apply Complex.ext
  · simpa using real_axis_skew
  · simpa using (neg_eq_zero.mp (by simpa using imag_axis_skew : -z.im=0))

end GUFormalization.MovingViewCurrent
