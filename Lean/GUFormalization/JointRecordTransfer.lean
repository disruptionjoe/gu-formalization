import Mathlib

/-! Abstract record/update cores and exact scalar arithmetic only.
Native Clifford blocks, PDE admissibility, physical records and finality are
not formalized by this module. -/
namespace GUFormalization.JointRecordTransfer

variable {E V W : Type*}

theorem record_update_word (O : E → V) (C D : E → E) (K L : V → V)
    (hC : ∀ x, O (C x) = K (O x)) (hD : ∀ x, O (D x) = L (O x))
    (x : E) : O (C (D x)) = K (L (O x)) := by
  rw [hC, hD]

theorem record_update_iterate (O : E → V) (C : E → E) (K : V → V)
    (h : ∀ x, O (C x) = K (O x)) (n : ℕ) (x : E) :
    O ((C^[n]) x) = (K^[n]) (O x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', h, ih, Function.iterate_succ_apply']

theorem equal_records_different_tasks_exclude_decoder
    (O : E → V) (d : E → W) (x y : E)
    (same : O x = O y) (different : d x ≠ d y) :
    ¬ ∃ t : V → W, ∀ z, d z = t (O z) := by
  rintro ⟨t, ht⟩
  apply different
  rw [ht x, ht y, same]

theorem right_inverse_decoder (O : E → V) (J : V → E) (d : E → W)
    (constant : ∀ x, d x = d (J (O x))) :
    ∃ t : V → W, ∀ x, d x = t (O x) := by
  exact ⟨fun v => d (J v), constant⟩

variable {E' V' S' : Type*}
  [AddCommGroup E'] [Module ℂ E'] [AddCommGroup V'] [Module ℂ V']
  [AddCommGroup S'] [Module ℂ S']

theorem augmented_right_inverse
    (O : E' →ₗ[ℂ] V') (J : V' →ₗ[ℂ] E')
    (R : E' →ₗ[ℂ] S') (Wn : S' →ₗ[ℂ] E')
    (oj : ∀ v, O (J v) = v) (ow : ∀ s, O (Wn s) = 0)
    (rw : ∀ s, R (Wn s) = s) (v : V') (s : S') :
    O (J v - Wn (R (J v)) + Wn s) = v ∧
    R (J v - Wn (R (J v)) + Wn s) = s := by
  constructor
  · simp [map_add, map_sub, oj, ow]
  · simp [map_add, map_sub, rw]

theorem euler_response (d R : E' →ₗ[ℂ] S') (C : E' →ₗ[ℂ] E')
    (h : ∀ x, d (C x) = R x) (x : E') (eps : ℂ) :
    d (x + eps • C x) = d x + eps • R x := by
  simp [h]

example : (3/16 : ℂ) * (8/3) * 2 = 1 := by norm_num
example : (3*128 : ℕ) = 384 ∧ 1920-384 = 1536 := by norm_num
example : (4*128 : ℕ) = 512 ∧ 512-384 = 128 := by norm_num

end GUFormalization.JointRecordTransfer
