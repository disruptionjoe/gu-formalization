import Mathlib

/-! Algebraic transfer only: no native operator, Hilbert-domain or physical-observer theorem is formalized. -/
namespace GUFormalization.PartialViewTransfer

variable {E V W Z : Type*}

theorem factor_constant_on_fibres (q : E → V) (f : E → W)
    (h : ∃ t : V → W, f = t ∘ q) :
    ∀ x y, q x = q y → f x = f y := by
  obtain ⟨t, rfl⟩ := h
  intro x y hxy
  exact congrArg t hxy

theorem factor_iff_fibres (q : E → V) (f : E → W)
    (hq : Function.Surjective q) :
    (∃ t : V → W, f = t ∘ q) ↔ ∀ x y, q x = q y → f x = f y := by
  classical
  constructor
  · exact factor_constant_on_fibres q f
  · intro h
    let s : V → E := fun v => Classical.choose (hq v)
    have hs : ∀ v, q (s v) = v := fun v => Classical.choose_spec (hq v)
    refine ⟨f ∘ s, ?_⟩
    funext x
    exact h x (s (q x)) (hs (q x)).symm

theorem distinguished_hidden_pair_blocks_transfer (q : E → V) (f : E → W)
    (x y : E) (hq : q x = q y) (hf : f x ≠ f y) :
    ¬ ∃ t : V → W, f = t ∘ q := by
  intro h
  exact hf (factor_constant_on_fibres q f h x y hq)

theorem refined_summary_supplies_output (q : E → V) (f : E → W) :
    f = Prod.snd ∘ (fun x => (q x, f x)) := rfl

theorem transferred_composition (q : E → V) (c : E → E)
    (t : V → V) (h : q ∘ c = t ∘ q) :
    q ∘ (c ∘ c) = (t ∘ t) ∘ q := by
  funext x
  have h1 := congrFun h (c x)
  have h2 := congrFun h x
  exact h1.trans (congrArg t h2)

theorem linear_transfer_kernel {E V W : Type*}
    [AddCommGroup E] [Module ℂ E] [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W]
    (q : E →ₗ[ℂ] V) (f : E →ₗ[ℂ] W) (t : V →ₗ[ℂ] W)
    (h : f = t.comp q) (x : E) (hx : q x = 0) : f x = 0 := by
  rw [h]
  simp [hx]

theorem positive_sum_zero (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a + b = 0 ↔ a = 0 ∧ b = 0 := by
  constructor
  · intro h
    constructor <;> linarith
  · rintro ⟨rfl, rfl⟩
    norm_num

example : (128 : ℕ) + 128 = 256 := by norm_num
example : (9 : ℕ) * 128 = 1152 := by norm_num

end GUFormalization.PartialViewTransfer
