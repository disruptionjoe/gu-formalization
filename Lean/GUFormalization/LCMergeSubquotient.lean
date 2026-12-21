namespace GUFormalization.LCMergeSubquotient

def accumulate {V : Type} (add : V → V → V) (zero : V) : List V → V
  | [] => zero
  | x :: xs => add x (accumulate add zero xs)

theorem annihilates_sum {V W : Type} (addV : V → V → V)
    (addW : W → W → W) (zeroV : V) (zeroW : W) (ell : V → W)
    (hz : ell zeroV = zeroW)
    (ha : ∀ a b, ell (addV a b) = addW (ell a) (ell b))
    (hzz : addW zeroW zeroW = zeroW)
    (xs : List V) (h : ∀ x ∈ xs, ell x = zeroW) :
    ell (accumulate addV zeroV xs) = zeroW := by
  induction xs with
  | nil => exact hz
  | cons x xs ih =>
    simp only [accumulate, ha]
    rw [h x (by simp), ih (by intro y hy; exact h y (by simp [hy])), hzz]

theorem separated_not_sum {V W : Type} (ell : V → W) (target total : V)
    (zeroW : W) (ht : ell target ≠ zeroW) (hs : ell total = zeroW) :
    target ≠ total := by
  intro heq
  apply ht
  rw [heq, hs]

-- A concrete algebra control, with normalization N²=I rather than I/2.
def N (v : Int × Int) : Int × Int := (v.1, v.1-v.2)
def P (v : Int × Int) : Int × Int := (v.1, 0)
def compressed (v : Int × Int) := P (N (P v))
theorem square_on_seed : N (N (1,0)) = (1,0) := by decide
theorem compressed_square_on_seed : compressed (compressed (1,0)) = (1,0) := by decide
theorem leakage_on_seed : N (P (1,0)) ≠ P (N (P (1,0))) := by decide
theorem word_count : 1+4+12+32+80=129 := by decide

end GUFormalization.LCMergeSubquotient
