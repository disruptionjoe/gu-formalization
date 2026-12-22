import Mathlib

/- Scoped algebra only. No native PDE or analytic theorem is formalized here. -/
namespace GUFormalization.D2PartialPropagation

theorem partialRowWitness {X C S : Type*} [Zero S]
    (response : X → C × S) (lift : C × S → X)
    (rightInverse : ∀ y, response (lift y) = y) (c : C) :
    ∃ x, (response x).1 = c ∧ (response x).2 = 0 := by
  refine ⟨lift (c, 0), ?_, ?_⟩
  · exact congrArg Prod.fst (rightInverse (c, 0))
  · exact congrArg Prod.snd (rightInverse (c, 0))

theorem propagationObstruction {X T V : Type*} [Zero V]
    (partialEquation : X → Prop) (initialMatching : X → Prop)
    (residual : X → T → V) (x : X) (t : T)
    (hp : partialEquation x) (hi : initialMatching x)
    (hn : residual x t ≠ 0) :
    ¬ (∀ y, partialEquation y → initialMatching y → ∀ s, residual y s = 0) := by
  intro propagation
  exact hn (propagation x hp hi t)

end GUFormalization.D2PartialPropagation
