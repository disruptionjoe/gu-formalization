import Mathlib
/-! Limited certificates. Physical observers, PDE domain, principal matrices,
and positive-pairing selection are not axiomatized by these lemmas. -/
namespace GUFormalization.ObserverAgreement

/-- Common-state records always have a global lift, for any record map. -/
theorem record_lift {E R : Type*} (Q : E → R) (x : E) :
    ∃ y, Q y = Q x := ⟨x, rfl⟩

theorem admission_universal {E R : Type*} (Q : E → R) :
    Q ⁻¹' Set.range Q = Set.univ := by
  ext x
  simp

/-- Evolution may be any map: this says nothing about record descent. -/
theorem evolved_lift {E R : Type*} (Q : E → R) (U : E → E) (x : E) :
    ∃ y, Q y = Q (U x) := ⟨U x, rfl⟩

theorem moving_history_lift {T E R : Type*} (Q : T → E → R) (x : T → E) :
    ∀ t, ∃ y, Q t y = Q t (x t) := fun t => ⟨x t, rfl⟩

/-- A positive quadratic form cannot be conserved on a nonzero expanding
vector. Analytic evolution and positivity are explicit hypotheses. -/
theorem expanding_not_conserved (a b r : ℝ) (ha : 0 < a) (hr : 1 < r)
    (hscale : b = r * a) : b ≠ a := by
  intro h
  have : 0 < (r-1)*a := mul_pos (sub_pos.mpr hr) ha
  nlinarith

theorem tilt_square_sign : (1:ℚ)/(-2) < 0 := by norm_num
theorem trace_square_sign : (1:ℚ)/(-4) < 0 := by norm_num

end GUFormalization.ObserverAgreement
