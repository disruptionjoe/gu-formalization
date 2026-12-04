import Mathlib

namespace RequirementsPacket
-- Finite algebra only: no native coefficient assembly, Sobolev theorem,
-- Clifford implementation, boundary PDE, or physical current is certified here.
theorem shell_offset_requires_zero_velocity (x v : ℝ)
    (h : ∀ c : ℝ, 2 * (c+x) * v = 0) : v = 0 := by
  have h0 := h 0
  have h1 := h 1
  nlinarith

theorem radial_potential_zero (theta omega : ℝ)
    (h : 2*theta=omega) (hskew : omega = -omega) : theta=0 := by
  linarith

theorem positive_form_not_conserved_witness : (11:ℚ)/432 ≠ 0 := by norm_num

theorem principal_positive_not_full_invariant :
    (0:ℝ) < 1 ∧ (1:ℝ)*1+1*1 ≠ 0 := by norm_num

theorem shell_radical_not_positive (Q : ℝ × ℝ → ℝ)
    (h : ∀ x y, Q (x,y)=x*x) :
    Q (0,1)=0 ∧ (0,1) ≠ ((0,0):ℝ × ℝ) := by
  constructor
  · simpa using h 0 1
  · simp
end RequirementsPacket
