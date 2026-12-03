import Mathlib

/- General separator implication and finite arithmetic only.
   The Clifford matrices, sparse certificate and Green/PDE identities are
   verified separately, not formalized by these lemmas. -/
namespace PositivityGate

theorem separation {V W : Type*} [AddCommGroup V] [Module ℚ V]
    [AddCommGroup W] [Module ℚ W]
    (l : V →ₗ[ℚ] ℚ) (T : W →ₗ[ℚ] V) (d : V)
    (h : l.comp T = 0) (hd : l d = -1 / 12) : ∀ w, T w ≠ d := by
  intro w hw
  have hz : l (T w) = 0 := by
    have hh := LinearMap.congr_fun h w
    simpa using hh
  rw [hw, hd] at hz
  norm_num at hz

theorem full_separator_nonzero : (-1 / 12 : ℚ) ≠ 0 := by norm_num
theorem toy_separator_nonzero : (-2 / 7 : ℚ) ≠ 0 := by norm_num
theorem graph_witness_nonzero : (-1 / 24 : ℚ) ≠ 0 := by norm_num

theorem negative_square_not_positive_norm (v nv : ℝ)
    (hv : 0 < v) (hnv : 0 ≤ nv) : nv ≠ -(1 / 2) * v := by nlinarith

theorem two_dimensional_trace_null : (2 : ℚ) - (1/2)*2^2 = 0 := by norm_num
theorem three_dimensional_trace_negative : (3 : ℚ) - (1/2)*3^2 = -3/2 := by norm_num

#print axioms separation
#print axioms full_separator_nonzero
#print axioms toy_separator_nonzero
#print axioms graph_witness_nonzero
#print axioms negative_square_not_positive_norm
#print axioms two_dimensional_trace_null
#print axioms three_dimensional_trace_negative
end PositivityGate
