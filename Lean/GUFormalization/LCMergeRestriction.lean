namespace GUFormalization.LCMergeRestriction
-- Minimal algebraic content of W (Hv,HNv)=v, no spectral assumptions hidden.
theorem zero_of_left_inverse {V U : Type} (H N : V → U)
    (W : U × U → V) (z : V) (u0 : U)
    (hW : W (u0,u0)=z) (hid : ∀ v, W (H v,N v)=v)
    (v : V) (hH : H v=u0) (hN : N v=u0) : v=z := by
  rw [← hid v,hH,hN,hW]
theorem core_zero {V U : Type} (H : V → U) (N : V → V)
    (W : U × U → V) (z : V) (u0 : U)
    (hW : W (u0,u0)=z) (hid : ∀ v, W (H v,H (N v))=v)
    (S : V → Prop) (hker : ∀ v, S v → H v=u0)
    (hinv : ∀ v, S v → S (N v)) : ∀ v, S v → v=z := by
  intro v hv
  exact zero_of_left_inverse H (fun x => H (N x)) W z u0 hW hid v
    (hker v hv) (hker (N v) (hinv v hv))
theorem discriminant_sign : (49 : Int)^2-72^2 = -2783 := by decide
theorem dimension_control : 6*128-4*128=256 := by decide
theorem due : 431 % 4=3 := by decide
end GUFormalization.LCMergeRestriction
