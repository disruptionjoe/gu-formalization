import Mathlib

/-! Algebraic trace controls only; no formalized descriptor PDE or native Clifford engine. -/
namespace GUFormalization.ErrorTrace
variable {V : Type*} [AddCommGroup V] [Module ℂ V]

theorem range_necessary (T L : V →ₗ[ℂ] V) (ann : L.comp T = 0)
    (v f : V) (eqn : T v = -f) : L f = 0 := by
  have hz : L (T v) = 0 := by
    change (L.comp T) v = 0
    rw [ann]
    rfl
  rw [eqn, map_neg] at hz
  exact neg_eq_zero.mp hz

theorem obstruction_excludes_zero_trace (T L : V →ₗ[ℂ] V)
    (ann : L.comp T = 0) (f : V) (hf : L f ≠ 0) :
    ¬ ∃ v, T v = -f := by
  rintro ⟨v, hv⟩
  exact hf (range_necessary T L ann v f hv)

theorem affine_first_jet (T A : V →ₗ[ℂ] V) (h v f : V) :
    T v + A h = -f ↔ A h = -f - T v := by
  constructor
  · intro hh
    calc
      A h = (T v + A h) - T v := by abel
      _ = -f - T v := by rw [hh]
  · intro hh
    rw [hh]
    abel

theorem witness_nonzero : (128364 : ℚ) ≠ 0 := by norm_num
end GUFormalization.ErrorTrace
