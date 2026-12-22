import Mathlib

/- Elementary estimate only. No spectral or native PDE result is formalized. -/
namespace GUFormalization.LCMovingMerge

theorem vanishes_of_arbitrarily_small_bound (a : ℝ) (ha : 0 ≤ a)
    (bound : ∀ ε : ℝ, 0 < ε → a ≤ ε) : a = 0 := by
  by_contra hn
  have hp : 0 < a := lt_of_le_of_ne ha (Ne.symm hn)
  have hb := bound (a / 2) (by linarith)
  linarith

theorem fixed_nonzero_cannot_shrink (a : ℝ) (ha : 0 < a) :
    ¬ (∀ ε : ℝ, 0 < ε → a ≤ ε) := by
  intro bound
  have hz := vanishes_of_arbitrarily_small_bound a (le_of_lt ha) bound
  linarith

end GUFormalization.LCMovingMerge
