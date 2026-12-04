import Mathlib

/-! Representation of a fixed record map is not universal self-valuation.
These certificates concern abstract state maps, not physical observers. -/
namespace GUFormalization.RecursiveRecords

def record (x : S) : S × Unit := (x, ())
def decode (_ : Unit) : S → S × Unit := record

theorem recovery (x : S) : (record x).1 = x := rfl

theorem self_code (x y : S) : decode (record x).2 y = record y := rfl

theorem complete_record : Function.Injective (record : S → S × Unit) := by
  intro x y h
  exact congrArg Prod.fst h

theorem task_factorization (f : S → T) : (fun r : S × Unit => f r.1) ∘ record = f := rfl

theorem dynamics_factorization (A : S → S) :
    (fun r : S × Unit => record (A r.1)) ∘ record = record ∘ A := rfl

theorem linear_zero_code_injective :
    Function.Injective (fun x : ℚ × ℚ => (x, (0 : ℚ))) := by
  intro x y h
  exact congrArg Prod.fst h

theorem linear_zero_kernel (x : ℚ × ℚ)
    (h : (x, (0 : ℚ)) = ((0, 0), (0 : ℚ))) : x = (0, 0) := by
  exact congrArg Prod.fst h

-- Standard diagonal argument: missing valuations are not collisions of record states.
theorem diagonal_not_row (tab : A → A → B) (neg : B → B)
    (fixedpointfree : ∀ b, neg b ≠ b) (a : A) :
    (fun x => neg (tab x x)) ≠ tab a := by
  intro h
  exact fixedpointfree (tab a a) (congrFun h a)

theorem collision_blocks_factorization (R : E → V) (task : E → W)
    (x y : E) (same : R x = R y) (different : task x ≠ task y) :
    ¬ ∃ f : V → W, task = f ∘ R := by
  rintro ⟨f, h⟩
  apply different
  rw [h]
  exact congrArg f same

theorem refinement_contains_task (R : E → V) (task : E → W) :
    Prod.snd ∘ (fun x => (R x, task x)) = task := rfl

end GUFormalization.RecursiveRecords
