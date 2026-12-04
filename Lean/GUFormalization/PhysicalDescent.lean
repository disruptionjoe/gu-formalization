import Mathlib

namespace PhysicalDescent
-- Finite algebra only. No polynomial-symbol, analytic PDE, native Clifford
-- assembly, domain selection, or physical positivity theorem is formalized.
variable {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]

theorem right_inverse_annihilator (R : Matrix m n ℂ) (N S : Matrix n n ℂ)
    (h : R * N = 0) (hNS : N * S = 1) : R = 0 := by
  calc
    R = R * 1 := (Matrix.mul_one R).symm
    _ = R * (N * S) := by rw [hNS]
    _ = (R * N) * S := (Matrix.mul_assoc R N S).symm
    _ = 0 := by rw [h, Matrix.zero_mul]

theorem squared_intertwiner (R : Matrix m n ℂ) (N : Matrix n n ℂ)
    (B : Matrix m m ℂ) (h : B * R = R * N) :
    (B * B) * R = R * (N * N) := by
  calc
    (B * B) * R = B * (B * R) := Matrix.mul_assoc B B R
    _ = B * (R * N) := by rw [h]
    _ = (B * R) * N := (Matrix.mul_assoc B R N).symm
    _ = (R * N) * N := by rw [h]
    _ = R * (N * N) := Matrix.mul_assoc R N N

theorem negative_square_positive_contradiction (x y c : ℝ)
    (hx : 0 ≤ x) (hy : 0 < y) (hc : 0 < c) (h : x = -c*y) : False := by
  have : 0 < c*y := mul_pos hc hy
  nlinarith

theorem support_shift : (0:ℤ) < (-6)^2-5^2 ∧
    (1:ℤ)^2+(-6+6)^2-5^2 < 0 := by norm_num

theorem actual_squares : ((-6:ℤ)^2-5^2=11) ∧
    ((1:ℤ)^2+(-6+6)^2-5^2 = -24) ∧
    ((-1:ℤ)^2+(-6-6)^2-5^2=120) := by norm_num

end PhysicalDescent
