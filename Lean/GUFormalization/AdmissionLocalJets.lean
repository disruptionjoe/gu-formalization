import Mathlib

/-! Finite cores only: no formalized Fourier or native PDE theorem. -/
namespace GUFormalization.AdmissionLocalJets

theorem surjective_transfers_identity {A B : Type*} (J : A → B)
    (hJ : Function.Surjective J) (P : B → Prop) (h : ∀ a, P (J a)) :
    ∀ b, P b := by
  intro b
  obtain ⟨a, rfl⟩ := hJ b
  exact h a

theorem negative_square_contradiction (a b c : ℝ)
    (ha : 0 < a) (hb : 0 ≤ b) (hc : 0 < c) (h : b = -c*a) : False := by
  nlinarith

theorem quadratic_lower_decomposition (x y r rho : ℝ) :
    x^2 + 2*r*x*y + y^2 - (1-rho)*(x^2+y^2) =
    ((rho+r)*(x+y)^2 + (rho-r)*(x-y)^2)/2 := by ring

theorem positive_control (x y r rho : ℝ) (hr : -rho ≤ r) (hr' : r ≤ rho) :
    (1-rho)*(x^2+y^2) ≤ x^2+2*r*x*y+y^2 := by
  have a : 0 ≤ (rho+r)*(x+y)^2 := mul_nonneg (by linarith) (sq_nonneg _)
  have b : 0 ≤ (rho-r)*(x-y)^2 := mul_nonneg (by linarith) (sq_nonneg _)
  nlinarith [quadratic_lower_decomposition x y r rho]

theorem local_trace_contradiction (a d : ℝ) (ha : 0<a) (hd : 0<d)
    (h : a+d=0) : False := by linarith
end GUFormalization.AdmissionLocalJets
