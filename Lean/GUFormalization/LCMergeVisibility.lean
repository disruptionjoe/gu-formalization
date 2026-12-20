namespace GUFormalization.LCMergeVisibility
-- Any decoder through a killed input loses its nonzero output.
theorem no_decoder {A B C : Type} (q : A → B) (o : A → C) (d : B → C)
    (v : A) (b0 : B) (c0 : C) (hq : q v=b0) (hd : d b0=c0)
    (ho : o v ≠ c0) : ¬ (∀ x, o x = d (q x)) := by
  intro h
  apply ho
  rw [h v,hq,hd]
theorem cleared_inverse_scalar : (2 : Int)*1=2 := by decide
theorem due : 423 % 4=3 := by decide
end GUFormalization.LCMergeVisibility
