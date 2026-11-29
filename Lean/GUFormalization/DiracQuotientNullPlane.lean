import Mathlib

/-! Finite filter composition and the explicit continuity bridge only.
The native Clifford witnesses and rank minors are exact external certificates.
No physical quotient, arbitrary measurable symbol or PDE theorem is asserted. -/
namespace GUFormalization.DiracQuotientNullPlane

section Filters
variable {K U V W : Type*} [Field K]
variable [AddCommGroup U] [Module K U]
variable [AddCommGroup V] [Module K V]
variable [AddCommGroup W] [Module K W]

theorem two_filters_force_zero (R : U →ₗ[K] V) (S : U →ₗ[K] W) (a u : U)
    (line : ∀ x, R x = 0 → ∃ c : K, x = c • a)
    (detect : S a ≠ 0) (first : R u = 0) (second : S u = 0) : u = 0 := by
  obtain ⟨c, hc⟩ := line u first
  rw [hc, map_smul] at second
  have hz : c = 0 := (smul_eq_zero.mp second).resolve_right detect
  simp [hc, hz]

theorem no_nonzero_joint_control (R : U →ₗ[K] V) (S : U →ₗ[K] W) (a : U)
    (line : ∀ x, R x = 0 → ∃ c : K, x = c • a)
    (detect : S a ≠ 0) : ¬ ∃ u, u ≠ 0 ∧ R u = 0 ∧ S u = 0 := by
  rintro ⟨u, hu, hR, hS⟩
  exact hu (two_filters_force_zero R S a u line detect hR hS)

theorem zero_control_survives (R : U →ₗ[K] V) (S : U →ₗ[K] W) :
    R 0 = 0 ∧ S 0 = 0 := ⟨R.map_zero, S.map_zero⟩

theorem exact_intertwining_perturbation (F : U →ₗ[K] V)
    (M A : U →ₗ[K] U) (D B : V →ₗ[K] V) (eps : K)
    (free : ∀ x, F (M x) = D (F x))
    (interaction : ∀ x, F (A x) = B (F x)) (x : U) :
    F (M x + eps • A x) = D (F x) + eps • B (F x) := by
  simp only [map_add, map_smul, free, interaction]
end Filters

theorem native_last_line_receiver (k : ℝ) (hk : k ≠ 0) :
    (3 * Real.sqrt 2 / (4*k) : ℝ) ≠ 0 := by
  apply div_ne_zero
  · positivity
  · exact mul_ne_zero (by norm_num) hk

section Continuity
open MeasureTheory
variable {X Y : Type*} [TopologicalSpace X] [MeasurableSpace X]
variable [TopologicalSpace Y] [T2Space Y] [Zero Y]
variable {μ : Measure X} [μ.IsOpenPosMeasure]

theorem continuous_ae_zero_on_open {f : X → Y} {U : Set X}
    (hU : IsOpen U) (hf : ContinuousOn f U)
    (hae : f =ᵐ[μ.restrict U] (fun _ => 0)) : Set.EqOn f (fun _ => 0) U := by
  exact MeasureTheory.Measure.eqOn_open_of_ae_eq hae hU hf continuousOn_const

theorem continuous_ae_zero_at {f : X → Y} {U : Set X} {x : X}
    (hU : IsOpen U) (hf : ContinuousOn f U)
    (hae : f =ᵐ[μ.restrict U] (fun _ => 0)) (hx : x ∈ U) : f x = 0 :=
  continuous_ae_zero_on_open hU hf hae hx
end Continuity

end GUFormalization.DiracQuotientNullPlane
