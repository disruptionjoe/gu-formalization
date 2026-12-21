namespace GUFormalization.LCMergeIdeal

-- Closure under a finite alphabet propagates to all finite words.
def applyWord {V : Type} (ops : Nat → V → V) : List Nat → V → V
  | [], v => v
  | a :: w, v => ops a (applyWord ops w v)

theorem word_closed {V : Type} (ops : Nat → V → V) (P : V → Prop)
    (closed : ∀ a v, P v → P (ops a v))
    (w : List Nat) (v : V) (hv : P v) : P (applyWord ops w v) := by
  induction w with
  | nil => exact hv
  | cons a w ih => exact closed a _ ih

theorem separator_excludes {V : Type} (P : V → Prop) (ell : V → Int)
    (h : ∀ v, P v → ell v = 0) (unit : V) (hu : ell unit = 1) : ¬ P unit := by
  intro hp
  have hz := h unit hp
  rw [hu] at hz
  contradiction

abbrev M := (Int × Int) × (Int × Int)
def mul (a b : M) : M :=
  ((a.1.1*b.1.1+a.1.2*b.2.1, a.1.1*b.1.2+a.1.2*b.2.2),
   (a.2.1*b.1.1+a.2.2*b.2.1, a.2.1*b.1.2+a.2.2*b.2.2))
def trans (a : M) : M := ((a.1.1,a.2.1),(a.1.2,a.2.2))
def neg (a : M) : M := ((-a.1.1,-a.1.2),(-a.2.1,-a.2.2))
def n : M := ((0,2),(1,0))
def c : M := ((0,2),(-1,0))
def g : M := ((1,0),(0,2))
-- Native two-dimensional model is N=n/2, C=c/4.
theorem n_square : mul n n = ((2,0),(0,2)) := by decide
theorem c_square : mul c c = ((-2,0),(0,-2)) := by decide
theorem anticommute : mul n c = neg (mul c n) := by decide
theorem n_gram : mul (trans n) g = mul g n := by decide
theorem c_gram : mul (trans c) g = neg (mul g c) := by decide
theorem positive_weights : (0:Int)<1 ∧ (0:Int)<2 := by decide
theorem ambient_bound : 6*6*8=288 := by decide
theorem dimension_gap : 68-64=4 := by decide

end GUFormalization.LCMergeIdeal
