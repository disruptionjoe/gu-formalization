-- Finite cleared-denominator factor identity only; no Clifford/PDE formalization.
namespace GUFormalization.D2ConstraintFactor

def dot (a b : List Int) : Int := (List.zipWith (fun x y => x*y) a b).foldl (fun x y => x+y) 0
def col (a : List (List Int)) (j : Nat) : List Int := a.map (fun row => row[j]!)
def mul (a b : List (List Int)) : List (List Int) := a.map (fun row => (List.range 4).map (fun j => dot row (col b j)))
def d3 : List (List Int) := [[0, 0, 0, 0], [0, 0, 1100, 0], [0, -144, 0, 0], [0, 0, 0, 0], [0, 144, 0, 0], [0, 0, 1200, 0]]
def f12 : List (List Int) := [[0, 0, 0, 0, 0, 0], [0, 0, -11, 0, 0, 0], [0, -12, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 12, 0, 0, 0, 0], [0, 0, -12, 0, 0, 0]]
def s36 : List (List Int) := [[0, 0, 0, 0], [0, 1584, 0, 0], [0, 0, -13200, 0], [0, 0, 0, 0], [0, 0, 13200, 0], [0, 1728, 0, 0]]
theorem cleared_factor : mul f12 d3 = s36 := by decide
theorem nonzero_minor : (0 : Int)*0 - 1100*(-144) = 158400 := by decide
theorem residual_not_zero : s36 != List.replicate 6 (List.replicate 4 0) := by decide
end GUFormalization.D2ConstraintFactor
