import Mathlib

/-! Finite algebraic cores only. No native GU operator, PDE domain, physical
observer or contextuality/cohomology theorem is claimed by this file. -/
namespace GUFormalization.JointViewCover

variable {E V W Z : Type*}

theorem joint_transfer_constant (q₁ : E → V) (q₂ : E → W) (d : E → Z)
    (t : V × W → Z) (h : d = fun x => t (q₁ x, q₂ x))
    (x y : E) (h₁ : q₁ x = q₁ y) (h₂ : q₂ x = q₂ y) : d x = d y := by
  simp only [h, h₁, h₂]

theorem pair_decoder (a b : ℂ) : ((a + b) - (a - b)) / 4 = b / 2 := by
  ring

theorem compatible_pair_lift (f p m : ℂ) :
    (f, (p + m) / 2 + (p - m) / 2) = (f,p) ∧
    (f, (p + m) / 2 - (p - m) / 2) = (f,m) := by
  constructor <;> congr 1 <;> ring

theorem each_view_can_hide_target (v : ℂ) (hv : v ≠ 0) :
    (-v + v = 0) ∧ (v / 2 ≠ 0) := by
  constructor
  · ring
  · exact div_ne_zero hv (by norm_num)

theorem three_local_norms_force_indefinite (a b z : ℝ)
    (h₁ : a + 2*z + b = 2) (h₂ : 4*a + 4*z + b = 4)
    (h₃ : 9*a + 6*z + b = 6) : a = 0 ∧ b = 0 ∧ z = 1 := by
  constructor
  · linarith
  constructor <;> linarith

theorem extension_minor_negative (r : ℝ) : -r*r - 1 < 0 := by
  nlinarith [sq_nonneg r]

theorem continuous_obstruction (rho : ℝ) (lo : -1 < rho) (hi : rho < -(1/2:ℝ)) :
    1 - rho^2 > 0 ∧ 3 + 6*rho < 0 := by
  constructor
  · nlinarith [sq_nonneg (rho + 1)]
  · linarith

example : (2*128:ℕ) + 2*128 - 128 = 384 := by norm_num
example : (1920:ℕ) - 384 = 1536 := by norm_num
example : (11*128:ℕ) = 1408 ∧ (1920:ℕ) - 1408 = 512 := by norm_num

end GUFormalization.JointViewCover
