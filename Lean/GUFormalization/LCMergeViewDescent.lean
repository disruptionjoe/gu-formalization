namespace GUFormalization.LCMergeViewDescent
-- K=(O,FN,FNC,FNCN) is injective; original views annihilate an invariant radical.
-- Native matrix and positivity premises remain in the exact probe/written proof.
theorem invisible_invariant_core
    {V U W : Type} (N C : V → V) (O : V → U) (F : V → W)
    (zeroV : V) (zeroU : U) (zeroW : W)
    (R : V → Prop)
    (inN : ∀ v, R v → R (N v)) (inC : ∀ v, R v → R (C v))
    (invisible : ∀ v, R v → O v = zeroU)
    (first : ∀ v, O v = zeroU → F v = zeroW)
    (observable : ∀ v, O v = zeroU → F (N v) = zeroW →
      F (N (C v)) = zeroW → F (N (C (N v))) = zeroW → v = zeroV) :
    ∀ v, R v → v = zeroV := by
  intro v hv
  apply observable v (invisible v hv)
  · exact first (N v) (invisible (N v) (inN v hv))
  · exact first (N (C v)) (invisible _ (inN _ (inC v hv)))
  · exact first (N (C (N v))) (invisible _ (inN _ (inC _ (inN v hv))))
theorem due : 463 % 4 = 3 := by decide
end GUFormalization.LCMergeViewDescent
