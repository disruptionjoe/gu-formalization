/-
Finite integer arithmetic behind d2-regulator-class-2026-12-16, checked by the Lean kernel with `decide`.
Core Lean only (no Mathlib). Denominators are cleared (functionals by 432, class vectors by 3).
These statements certify sample arithmetic: the dual-functional identities of the invariant part, the
vanishing of ell-star on the invariant plane, mu = 40 aW - 24 aR, the aligned-shift numerator at six
integer points, and bookkeeping constants. Theorems 1 to 4 and Lemma 5 of the note are reviewed prose and
exact computer algebra in tests/program-focus/d2_regulator_class_probe.py; they are NOT formalized here.
-/
namespace GUFormalization.D2RegulatorClass

theorem aW_weyl : (18 : Int) * (0 : Int) + (18 : Int) * (4 : Int) + (18 : Int) * (0 : Int) + (-18 : Int) * (-12 : Int) + (57 : Int) * (6 : Int) + (57 : Int) * (6 : Int) + (-27 : Int) * (-12 : Int) = (1296 : Int) := by decide
theorem aW_scal : (18 : Int) * (12 : Int) + (18 : Int) * (-24 : Int) + (18 : Int) * (12 : Int) + (-18 : Int) * (0 : Int) + (57 : Int) * (0 : Int) + (57 : Int) * (0 : Int) + (-27 : Int) * (0 : Int) = (0 : Int) := by decide
theorem aR_weyl : (30 : Int) * (0 : Int) + (-24 : Int) * (4 : Int) + (30 : Int) * (0 : Int) + (-3 : Int) * (-12 : Int) + (5 : Int) * (6 : Int) + (5 : Int) * (6 : Int) + (0 : Int) * (-12 : Int) = (0 : Int) := by decide
theorem aR_scal : (30 : Int) * (12 : Int) + (-24 : Int) * (-24 : Int) + (30 : Int) * (12 : Int) + (-3 : Int) * (0 : Int) + (5 : Int) * (0 : Int) + (5 : Int) * (0 : Int) + (0 : Int) * (0 : Int) = (1296 : Int) := by decide
theorem ell_weyl : (-6 : Int) * (0 : Int) + (-6 : Int) * (4 : Int) + (-6 : Int) * (0 : Int) + (-3 : Int) * (-12 : Int) + (2 : Int) * (6 : Int) + (2 : Int) * (6 : Int) + (3 : Int) * (-12 : Int) = (0 : Int) := by decide
theorem ell_scal : (-6 : Int) * (12 : Int) + (-6 : Int) * (-24 : Int) + (-6 : Int) * (12 : Int) + (-3 : Int) * (0 : Int) + (2 : Int) * (0 : Int) + (2 : Int) * (0 : Int) + (3 : Int) * (0 : Int) = (0 : Int) := by decide
theorem mu_split_0 : 40 * (18 : Int) - 24 * (30 : Int) = (0 : Int) := by decide
theorem mu_split_1 : 40 * (18 : Int) - 24 * (-24 : Int) = (1296 : Int) := by decide
theorem mu_split_2 : 40 * (18 : Int) - 24 * (30 : Int) = (0 : Int) := by decide
theorem mu_split_3 : 40 * (-18 : Int) - 24 * (-3 : Int) = (-648 : Int) := by decide
theorem mu_split_4 : 40 * (57 : Int) - 24 * (5 : Int) = (2160 : Int) := by decide
theorem mu_split_5 : 40 * (57 : Int) - 24 * (5 : Int) = (2160 : Int) := by decide
theorem mu_split_6 : 40 * (-27 : Int) - 24 * (0 : Int) = (-1080 : Int) := by decide
theorem second_order_mu : 40 * (2 : Int) * 3 - 24 * (1 : Int) = 24 * 9 := by decide
theorem eliminated_constant : (8 : Int) * 72 = 576 ∧ (2 : Int) * 8 * 39 = 4 * 156 := by decide
theorem aligned_0 : (7528 : Int) + (2224 : Int) * (1 : Int) + (76 : Int) * (1 : Int) ^ 2 = (9828 : Int) ∧ 0 ≤ (9828 : Int) := by decide
theorem aligned_0_N2 : (2 + 3 : Int) * (5 + 7) + 4 * (5 - 7 : Int) ^ 2 = (76 : Int) := by decide
theorem aligned_1 : (108 : Int) + (324 : Int) * (9 : Int) + (51 : Int) * (9 : Int) ^ 2 = (7155 : Int) ∧ 0 ≤ (7155 : Int) := by decide
theorem aligned_1_N2 : (1 + 2 : Int) * (1 + 4) + 4 * (1 - 4 : Int) ^ 2 = (51 : Int) := by decide
theorem aligned_2 : (0 : Int) + (0 : Int) * (1 : Int) + (4 : Int) * (1 : Int) ^ 2 = (4 : Int) ∧ 0 ≤ (4 : Int) := by decide
theorem aligned_2_N2 : (1 + 1 : Int) * (1 + 1) + 4 * (1 - 1 : Int) ^ 2 = (4 : Int) := by decide
theorem aligned_3 : (6480 : Int) + (3312 : Int) * (25 : Int) + (192 : Int) * (25 : Int) ^ 2 = (209280 : Int) ∧ 0 ≤ (209280 : Int) := by decide
theorem aligned_3_N2 : (4 + 2 : Int) * (7 + 1) + 4 * (7 - 1 : Int) ^ 2 = (192 : Int) := by decide
theorem aligned_4 : (0 : Int) + (0 : Int) * (4 : Int) + (12 : Int) * (4 : Int) ^ 2 = (192 : Int) ∧ 0 ≤ (192 : Int) := by decide
theorem aligned_4_N2 : (1 + 5 : Int) * (1 + 1) + 4 * (1 - 1 : Int) ^ 2 = (12 : Int) := by decide
theorem aligned_5 : (712 : Int) + (736 : Int) * (4 : Int) + (64 : Int) * (4 : Int) ^ 2 = (4680 : Int) ∧ 0 ≤ (4680 : Int) := by decide
theorem aligned_5_N2 : (3 + 1 : Int) * (2 + 5) + 4 * (2 - 5 : Int) ^ 2 = (64 : Int) := by decide
theorem negative_outside : (-51145215623 : Int) < 0 ∧ 0 < (27433728 : Int) := by decide
theorem lemma5_exclusive : ¬ ((2 : Int) < 3 ∧ (3 : Int) < 2) := by decide

end GUFormalization.D2RegulatorClass
