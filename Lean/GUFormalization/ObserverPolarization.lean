import Mathlib

/-! Finite algebra only. No integral transform, native 128-spinor reconstruction,
PDE-domain theorem, geometric quantization or physical observer is formalized. -/
namespace GUFormalization.ObserverPolarization

abbrev V := Fin 4 → ℝ
def omega (x y : V) : ℝ := x 0*y 2 + x 1*y 3 - x 2*y 0 - x 3*y 1

theorem shell_isotropic (a b c d : ℝ) :
    omega ![a,b,0,0] ![c,d,0,0] = 0 := by
  simp [omega]

theorem shell_own_orthogonal (x : V)
    (h : ∀ a b : ℝ, omega x ![a,b,0,0] = 0) :
    x 2 = 0 ∧ x 3 = 0 := by
  have h2 := h 1 0
  have h3 := h 0 1
  simp [omega] at h2 h3
  exact ⟨h2,h3⟩

theorem shell_pairs_complement : omega ![1,0,0,0] ![0,0,1,0] = 1 := by
  change (1 * 1 + 0 * 0 - 0 * 0 - 0 * 0 : ℝ) = 1
  norm_num

def kreinOmega (x y : V) : ℝ := x 0*y 2 - x 1*y 3 - x 2*y 0 + x 3*y 1
def quaternion (x : V) : V := ![-x 1,x 0,x 3,-x 2]
def complexI (x : V) : V := ![-x 2,-x 3,x 0,x 1]
def induced (x y : V) : ℝ := kreinOmega x (quaternion y)

theorem quaternion_square (x : V) : quaternion (quaternion x) = -x := by
  ext i
  fin_cases i <;> simp [quaternion]

theorem quaternion_symplectic (x y : V) :
    kreinOmega (quaternion x) (quaternion y) = kreinOmega x y := by
  simp [kreinOmega, quaternion]
  ring

theorem induced_symmetric (x y : V) : induced x y = induced y x := by
  simp [induced, kreinOmega, quaternion]
  ring

theorem induced_sign_reversal (x y : V) :
    induced (complexI x) (complexI y) = -induced x y := by
  simp [induced, kreinOmega, quaternion, complexI]
  ring

theorem induced_indefinite :
    induced ![1,0,0,1] ![1,0,0,1] = 2 ∧
    induced ![1,0,0,-1] ![1,0,0,-1] = -2 := by
  change (1 * 1 - 0 * (-0) - 0 * (-0) + 1 * 1 : ℝ) = 2 ∧
    (1 * (-1) - 0 * (-0) - 0 * (-0) + (-1) * 1 : ℝ) = -2
  norm_num

theorem john_phase (x y r : ℝ) :
    -(x-y*r)^2+(x+y*r)^2+(y-x*r)^2-(y+x*r)^2 = 0 := by ring

variable {W : Type*} [AddCommGroup W] [Module ℝ W]

theorem off_range_no_correction (Q L : W →ₗ[ℝ] W) (x n : W)
    (hc : Q (L x) = L (Q x)) (hx : Q x = 0)
    (hn : Q n ≠ 0) : L x + n ≠ 0 := by
  intro he
  have hh := congrArg Q he
  simp only [map_add, map_zero] at hh
  rw [hc, hx, map_zero, zero_add] at hh
  exact hn hh

end GUFormalization.ObserverPolarization
