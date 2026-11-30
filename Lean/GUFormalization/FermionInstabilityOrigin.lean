import Mathlib

/-! Finite algebraic core only. Native matrices, interval spectral graphs,
semigroup bounds, and source/CW-domain identification are separate evidence. -/
namespace GUFormalization.FermionInstabilityOrigin
section Linear
variable {K E A U V W : Type*} [Field K]
variable [AddCommGroup E] [Module K E]
variable [AddCommGroup A] [Module K A]
variable [AddCommGroup U] [Module K U]
variable [AddCommGroup V] [Module K V]
variable [AddCommGroup W] [Module K W]

theorem involution_plus (N : E →ₗ[K] E) (x : E) (h : N (N x) = x) :
    N (x + N x) = x + N x := by simp [h, add_comm]

theorem involution_minus (N : E →ₗ[K] E) (x : E) (h : N (N x) = x) :
    N (x - N x) = -(x - N x) := by simp [h, neg_sub]

theorem scaled_square (N : E →ₗ[K] E) (c q : K) (x : E)
    (h : N (N x) = q • x) :
    c • N (c • N x) = (c*c*q) • x := by simp [h, smul_smul, mul_assoc]

theorem hidden_nonzero_eigenmode (F : E →ₗ[K] W) (L : E →ₗ[K] E)
    (x : E) (lam : K) (hl : ∀ y, F (L y) = 0)
    (he : L x = lam • x) (hn : lam ≠ 0) : F x = 0 := by
  have h := hl x
  rw [he, map_smul] at h
  exact (smul_eq_zero.mp h).resolve_left hn

theorem joint_admission (B : A →ₗ[K] V) (C : A →ₗ[K] W)
    (J : U →ₗ[K] V) (D : U →ₗ[K] W) (S : Set A) (u : U) :
    (∃ a ∈ S, B a = J u ∧ D u + C a = 0) ↔
    (J u, -D u) ∈ (fun a => (B a, C a)) '' S := by
  constructor
  · rintro ⟨a, ha, hb, hc⟩
    refine ⟨a, ha, ?_⟩
    apply Prod.ext
    · exact hb
    · exact eq_neg_of_add_eq_zero_left (by simpa [add_comm] using hc)
  · rintro ⟨a, ha, h⟩
    refine ⟨a, ha, congrArg Prod.fst h, ?_⟩
    have hc := congrArg Prod.snd h
    simp only at hc
    rw [hc]
    simp

theorem bosonic_admission_necessary (B : A →ₗ[K] V) (C : A →ₗ[K] W)
    (J : U →ₗ[K] V) (D : U →ₗ[K] W) (S : Set A) (u : U)
    (h : ∃ a ∈ S, B a = J u ∧ D u + C a = 0) : J u ∈ B '' S := by
  rcases h with ⟨a, ha, hb, _⟩
  exact ⟨a, ha, hb⟩
end Linear

theorem tangent_cone : (1 : ℚ)^2 = 1 := by norm_num

theorem null_cone : (1 : ℚ)^2 - (2 : ℚ)^2 / 4 = 0 := by norm_num

theorem uniform_bound_constant : (65/3 : ℚ) * (167/4) = 10855/12 := by norm_num

end GUFormalization.FermionInstabilityOrigin
