/-
Finite integer arithmetic behind d2-spectral-form-2026-12-15, checked by the Lean kernel with `decide`.
Core Lean only (no Mathlib). These statements certify sample arithmetic of the closed forms and of the
algebraic identities used in the nonnegativity proof of the fourth-order form. The averaging lemma, the
polynomial identities for all arguments, the inequalities and the analytic local lemma are reviewed prose
and exact computer algebra in tests/program-focus/d2_spectral_form_probe.py; they are NOT formalized here.
-/
namespace GUFormalization.D2SpectralForm

theorem t1 : (-368 : Int) = 2 * ((-64 : Int) - 12 * (10 : Int)) := by decide
theorem t2 : (32 : Int) = (0 : Int) + (0 : Int) - 16 * (-2 : Int) - (0 : Int) := by decide
theorem t3 : (1214 : Int) = 2 * ((-221 : Int) - 12 * (-69 : Int)) := by decide
theorem t4 : (-947 : Int) = (81 : Int) + (540 : Int) - 16 * (80 : Int) - (288 : Int) := by decide
theorem t5 : (-200 : Int) = 2 * ((-100 : Int) - 12 * (0 : Int)) := by decide
theorem t6 : (36 : Int) = (4 : Int) + (0 : Int) - 16 * (-2 : Int) - (0 : Int) := by decide
theorem t7 : (776 : Int) = 2 * ((52 : Int) - 12 * (-28 : Int)) := by decide
theorem t8 : (684 : Int) = (108 : Int) + (960 : Int) - 16 * (20 : Int) - (64 : Int) := by decide
theorem t9 : (-782 : Int) = 2 * ((-295 : Int) - 12 * (8 : Int)) := by decide
theorem t10 : (97 : Int) = (8 : Int) + (-4 : Int) - 16 * (-6 : Int) - (3 : Int) := by decide
theorem t11 : (444 : Int) = 2 * ((6 : Int) - 12 * (-18 : Int)) := by decide
theorem t12 : (72 : Int) = (25 : Int) + (200 : Int) - 16 * (8 : Int) - (25 : Int) := by decide
theorem t13 : (12 : Int) = 2 * ((-30 : Int) - 12 * (-3 : Int)) := by decide
theorem t14 : (16 : Int) = (2 : Int) + (-1 : Int) - 16 * (-1 : Int) - (1 : Int) := by decide
theorem t15 : (148 : Int) = 2 * ((2 : Int) - 12 * (-6 : Int)) := by decide
theorem t16 : (-28 : Int) = (9 : Int) + (36 : Int) - 16 * (4 : Int) - (9 : Int) := by decide
theorem t17 : (2 : Int) * (88 : Int) = 2 * (4 * (2 : Int) * (1 : Int) - 3 * ((0 : Int) + (1 : Int))) ^ 2 + 6 * (4 : Int) + (96 : Int) + (6 : Int) := by decide
theorem t18 : 0 ≤ (24 : Int) ∧ 0 ≤ (96 : Int) ∧ 0 ≤ (6 : Int) ∧ 0 ≤ (88 : Int) := by decide
theorem t19 : (14 : Int) * (10912 : Int) = 2 * (4 * (14 : Int) * (2 : Int) - 3 * ((-18 : Int) + (-24 : Int))) ^ 2 + 6 * (400 : Int) + (27120 : Int) + (9960 : Int) := by decide
theorem t20 : 0 ≤ (2400 : Int) ∧ 0 ≤ (27120 : Int) ∧ 0 ≤ (9960 : Int) ∧ 0 ≤ (10912 : Int) := by decide
theorem t21 : (42 : Int) * (16824 : Int) = 2 * (4 * (42 : Int) * (-3 : Int) - 3 * ((-60 : Int) + (11 : Int))) ^ 2 + 6 * (26244 : Int) + (283824 : Int) + (10422 : Int) := by decide
theorem t22 : 0 ≤ (157464 : Int) ∧ 0 ≤ (283824 : Int) ∧ 0 ≤ (10422 : Int) ∧ 0 ≤ (16824 : Int) := by decide
theorem t23 : (14 : Int) * (22912 : Int) = 2 * (4 * (14 : Int) * (5 : Int) - 3 * ((-18 : Int) + (-6 : Int))) ^ 2 + 6 * (400 : Int) + (57600 : Int) + (12960 : Int) := by decide
theorem t24 : 0 ≤ (2400 : Int) ∧ 0 ≤ (57600 : Int) ∧ 0 ≤ (12960 : Int) ∧ 0 ≤ (22912 : Int) := by decide
theorem t25 : (38 : Int) * (8544 : Int) = 2 * (4 * (38 : Int) * (0 : Int) - 3 * ((-90 : Int) + (0 : Int))) ^ 2 + 6 * (3136 : Int) + (155952 : Int) + (4104 : Int) := by decide
theorem t26 : 0 ≤ (18816 : Int) ∧ 0 ≤ (155952 : Int) ∧ 0 ≤ (4104 : Int) ∧ 0 ≤ (8544 : Int) := by decide
theorem t27 : (6 : Int) * (14004 : Int) = 2 * (4 * (6 : Int) * (7 : Int) - 3 * ((-6 : Int) + (11 : Int))) ^ 2 + 6 * (0 : Int) + (25272 : Int) + (11934 : Int) := by decide
theorem t28 : 0 ≤ (0 : Int) ∧ 0 ≤ (25272 : Int) ∧ 0 ≤ (11934 : Int) ∧ 0 ≤ (14004 : Int) := by decide
theorem t29 : 0 < 2359296 * ((1 : Int) ^ 2 + (0 : Int) ^ 2) ^ 4 * ((1 : Int) ^ 4 + 6 * (1 : Int) ^ 2 * (0 : Int) ^ 2 + (0 : Int) ^ 4) ^ 2 * (81 * (1 : Int) ^ 4 + 126 * (1 : Int) ^ 2 * (0 : Int) ^ 2 + 89 * (0 : Int) ^ 4) := by decide
theorem t30 : 0 < 2359296 * ((0 : Int) ^ 2 + (1 : Int) ^ 2) ^ 4 * ((0 : Int) ^ 4 + 6 * (0 : Int) ^ 2 * (1 : Int) ^ 2 + (1 : Int) ^ 4) ^ 2 * (81 * (0 : Int) ^ 4 + 126 * (0 : Int) ^ 2 * (1 : Int) ^ 2 + 89 * (1 : Int) ^ 4) := by decide
theorem t31 : 0 < 2359296 * ((1 : Int) ^ 2 + (1 : Int) ^ 2) ^ 4 * ((1 : Int) ^ 4 + 6 * (1 : Int) ^ 2 * (1 : Int) ^ 2 + (1 : Int) ^ 4) ^ 2 * (81 * (1 : Int) ^ 4 + 126 * (1 : Int) ^ 2 * (1 : Int) ^ 2 + 89 * (1 : Int) ^ 4) := by decide
theorem t32 : 0 < 2359296 * ((2 : Int) ^ 2 + (1 : Int) ^ 2) ^ 4 * ((2 : Int) ^ 4 + 6 * (2 : Int) ^ 2 * (1 : Int) ^ 2 + (1 : Int) ^ 4) ^ 2 * (81 * (2 : Int) ^ 4 + 126 * (2 : Int) ^ 2 * (1 : Int) ^ 2 + 89 * (1 : Int) ^ 4) := by decide
theorem t33 : 0 < 2359296 * ((1 : Int) ^ 2 + (3 : Int) ^ 2) ^ 4 * ((1 : Int) ^ 4 + 6 * (1 : Int) ^ 2 * (3 : Int) ^ 2 + (3 : Int) ^ 4) ^ 2 * (81 * (1 : Int) ^ 4 + 126 * (1 : Int) ^ 2 * (3 : Int) ^ 2 + 89 * (3 : Int) ^ 4) := by decide
theorem t34 : (26344 : Int) = (712 : Int) - 12 * (-2136 : Int) := by decide
theorem t35 : (739816 : Int) = (2536 : Int) - 12 * (-61440 : Int) := by decide
theorem t36 : (0 : Int) = (0 : Int) - 12 * (0 : Int) := by decide

end GUFormalization.D2SpectralForm
