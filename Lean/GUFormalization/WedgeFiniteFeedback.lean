import Mathlib

/- Finite linear residual identities only. The weak graph convergence,
   Fourier packets and semigroup exclusion remain reviewed written proofs. -/
namespace GUFormalization.WedgeFiniteFeedback
variable {H Z : Type*} [AddCommGroup H] [Module ℂ H]
  [AddCommGroup Z] [Module ℂ Z]

def feedback (L : H →ₗ[ℂ] H) (B : Z →ₗ[ℂ] H)
    (C : H →ₗ[ℂ] Z) (D : Z →ₗ[ℂ] Z) (v : H × Z) : H × Z :=
  (L v.1 + B v.2, C v.1 + D v.2)

theorem embedded_residual (L : H →ₗ[ℂ] H) (B : Z →ₗ[ℂ] H)
    (C : H →ₗ[ℂ] Z) (D : Z →ₗ[ℂ] Z) (x : H) (a : ℂ) :
    feedback L B C D (x,0) - a • (x,0) = (L x - a • x, C x) := by
  ext <;> simp [feedback]

theorem invisible_eigenvector (L : H →ₗ[ℂ] H) (B : Z →ₗ[ℂ] H)
    (C : H →ₗ[ℂ] Z) (D : Z →ₗ[ℂ] Z) (x : H) (a : ℂ)
    (hl : L x = a • x) (hc : C x = 0) :
    feedback L B C D (x,0) = a • (x,0) := by
  ext <;> simp [feedback, hl, hc]

theorem arbitrarily_large_not_bounded (f : ℕ → ℝ)
    (hf : ∀ b : ℝ, ∃ n, b < f n) : ¬ ∃ b : ℝ, ∀ n, f n ≤ b := by
  rintro ⟨b,hb⟩
  obtain ⟨n,hn⟩ := hf b
  exact (not_lt_of_ge (hb n)) hn
end GUFormalization.WedgeFiniteFeedback
