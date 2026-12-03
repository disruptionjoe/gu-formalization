import Mathlib

/- Finite algebraic implications only: not the GU Clifford assembly or PDE. -/
namespace GUFormalization.NativeRepairResponse
open Matrix

variable {n m k : Type*} [Fintype n] [Fintype m] [Fintype k]
  [DecidableEq n] [DecidableEq m] [DecidableEq k]

theorem fixed_output_jet_necessary
    (F : Matrix m n ℝ) (G Gh S Sd : Matrix n n ℝ) (J : Matrix n k ℝ)
    (hread : F * S = F) (hinit : S * J = J)
    (htan : Gh * S - S * G = Sd) (hreadjet : F * Sd = 0) :
    F * (Gh - G) * J = 0 := by
  have hh := congrArg (fun A : Matrix n n ℝ => F * A * J) htan
  simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_assoc] at hh ⊢
  have h1 : F * (Gh * (S * J)) = F * (Gh * J) := by rw [hinit]
  have h2 : F * (S * (G * J)) = F * (G * J) := by
    rw [← Matrix.mul_assoc, hread]
  have h3 : F * (Sd * J) = 0 := by rw [← Matrix.mul_assoc, hreadjet, Matrix.zero_mul]
  rw [h1, h2, h3] at hh
  exact hh

theorem nonzero_output_jet (x : ℝ) (hx : x = -3 / 64) : x ≠ 0 := by
  rw [hx]
  norm_num

theorem frozen_source_mixed_jet (V W : Matrix n n ℝ) :
    (V + W) * (V + W) - V * V - W * W = V * W + W * V := by
  noncomm_ring

theorem normalized_correction_sign (x : ℝ) : -(x / 2) = (-x) / 2 := by ring

end GUFormalization.NativeRepairResponse
