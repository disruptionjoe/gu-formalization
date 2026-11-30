import Mathlib

/-! Finite record/receiver implications. The native graph certificates,
Floquet analytic continuation and PDE/state admission remain outside Lean. -/
namespace GUFormalization.CWDrivenFermion
section Algebra
variable {K E Q O Z : Type*} [Field K]
variable [AddCommGroup E] [Module K E] [AddCommGroup Q] [Module K Q]
variable [AddCommGroup O] [Module K O] [AddCommGroup Z] [Module K Z]

theorem record_closure (P : E →ₗ[K] Q) (A B C : E →ₗ[K] E)
    (a b c : Q →ₗ[K] Q) (u v : K)
    (ha : ∀ x, P (A x) = a (P x))
    (hb : ∀ x, P (B x) = b (P x))
    (hc : ∀ x, P (C x) = c (P x)) (x : E) :
    P (A x + u • B x + v • C x) =
      a (P x) + u • b (P x) + v • c (P x) := by
  simp [ha, hb, hc]

theorem hidden_derivative (F : E →ₗ[K] O) (A V : E →ₗ[K] E)
    (D : O →ₗ[K] O) (e : K) (x : E)
    (h : ∀ y, F (A y) = D (F y)) (hx : F x = 0) :
    F (A x + e • V x) = e • F (V x) := by
  simp [h, hx]

theorem receiver_prevents_invisible_jet
    (F : E →ₗ[K] O) (A V : E →ₗ[K] E) (D : O →ₗ[K] O)
    (X : Z →ₗ[K] E) (e : K) (z : Z) (he : e ≠ 0)
    (h : ∀ y, F (A y) = D (F y))
    (inj : Function.Injective (fun u => F (V (X u))))
    (h0 : F (X z) = 0) (h1 : F (A (X z) + e • V (X z)) = 0) : z = 0 := by
  rw [hidden_derivative F A V D e (X z) h h0] at h1
  have hz := (smul_eq_zero.mp h1).resolve_left he
  apply inj
  simpa using hz
end Algebra

theorem mode_shell : (10001/400 : ℚ)^2 - (9999/400 : ℚ)^2 = 1/4 := by norm_num

theorem frequency_separation : (2 : ℚ) * (9775/1000) < 9999/400 := by norm_num

theorem sideband_forward (m w : ℚ) : m*w - (m-1)*w = w := by ring

theorem sideband_backward (m w : ℚ) : m*w - (m+1)*w = -w := by ring

end GUFormalization.CWDrivenFermion
