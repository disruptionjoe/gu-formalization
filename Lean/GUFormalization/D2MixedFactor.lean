-- Limited finite integer certificate, not a formalization of native Clifford/PDE theory.
namespace GUFormalization.D2MixedFactor
def dot (a b : List Int) : Int := (List.zipWith (fun x y => x*y) a b).foldl (fun x y => x+y) 0
def mv (a : List (List Int)) (v : List Int) : List Int := a.map (fun row => dot row v)
def d : List (List Int) := [[0, 144, 0, 0, 0, 0, 0, 240, 0, 0, 0, 0], [0, 0, 1200, 0, 0, 0, 0, 0, 12, 108, 0, 0], [0, 144, 0, 0, 0, 0, 0, 240, 0, 0, 0, 0], [0, 0, -800, 2000, 0, 0, 0, 0, -1800, -80, 0, 0], [0, 0, 0, 1200, 0, 0, 0, 0, -1092, 12, 0, 0], [0, 0, 800, -800, 0, 0, 0, 0, 720, 80, 0, 0], [0, 0, 0, 0, -1200, 1200, 0, 0, 0, 0, -1080, -120]]
def s : List (List Int) := [[0, 0, 300, -300, 0, 0, 0, 0, 280, 20, 0, 0], [0, 144, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 300, -300, 0, 0, 0, 0, 280, 20, 0, 0], [0, 144, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 144, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
def w : List Int := [0, -5, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0]
theorem null_constraint : mv d w = List.replicate 7 0 := by decide
theorem nonzero_residual : mv s w ≠ List.replicate 7 0 := by decide
theorem compatibility_left_relation : (-3 : Int)*80 + 5*48 = 0 := by decide
theorem incompatible_right : (5 : Int)*48 ≠ 0 := by decide
-- Abstract obstruction: any proposed factor that sends zero to zero fails on this witness.
theorem no_factor {A B C : Type} (D : A -> B) (S : A -> C) (F : B -> C)
    (v : A) (b0 : B) (c0 : C) (hd : D v = b0) (hs : S v ≠ c0)
    (hf : F b0 = c0) : Not (forall x, S x = F (D x)) := by
  intro h
  apply hs
  rw [h v, hd, hf]
end GUFormalization.D2MixedFactor
