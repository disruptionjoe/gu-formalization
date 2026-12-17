-- Limited arithmetic and projection controls; not a formalization of the D2 theorem.
namespace GUFormalization.D2NormalTransfer
-- If Q fixes the image of P, an exhibited preimage proves the projection claim.
theorem explicit_preimage {V : Type} (P Q : V → V)
    (fixes : ∀ x, Q (P x) = P x) (x b : V) (h : P x = b) : Q b = b := by
  rw [← h]
  exact fixes x
-- Denominator-cleared pair Gram at m0=-1, mj=1, mA=2.
theorem two_equal_squares : (2 + 2 : Int) = 4 := by decide
theorem minus_eighth : (-8 : Int) * 4 = -32 := by decide
theorem wrong_sign : (4 : Int) ≠ -4 := by decide
theorem wrong_factor : (4 : Int) ≠ 32 := by decide
-- Off-diagonal metric normal squares have numerators -3 and +1 over 7.
theorem axis_normal : (-3 : Int) ≠ 0 := by decide
theorem oblique_normal : (-3 + 2 + 2 : Int) = 1 := by decide
end GUFormalization.D2NormalTransfer
