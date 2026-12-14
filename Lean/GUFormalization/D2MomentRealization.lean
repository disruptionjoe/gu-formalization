import Mathlib

/-! Limited exact controls. Convex separation, native orbit geometry, smooth ball
integration and the implicit function theorem are NOT formalized here. -/
namespace GUFormalization.D2MomentRealization

theorem point_balance : (-2 : ℚ) + 6 * 0 + 2 = 0 ∧
    (3 : ℚ) + 6 * (-1) + 3 = 0 := by norm_num

theorem independent_columns : (-2 : ℚ) * (-1) - 0 * 3 ≠ 0 := by norm_num

theorem finite_ball_correction (e : ℝ) :
    6 - 6 + e^2 * (2 + 6^3) / 3 = (218 / 3 : ℝ) * e^2 := by ring

theorem bracket_left :
    (6 : ℚ) - 6 + (1/100)^2 * (2+6^3)/3 > 0 := by norm_num

theorem bracket_right :
    (6 : ℚ) - 601/100 + (1/100)^2 * (2+(601/100)^3)/3 < 0 := by norm_num

theorem restrict_universal {α : Type*} (P Q : α → Prop)
    (h : ∀ x, P x → Q x) (w : ∃ x, P x ∧ ¬ Q x) : False := by
  obtain ⟨x, hp, hn⟩ := w
  exact hn (h x hp)

end GUFormalization.D2MomentRealization
