import Mathlib.Analysis.Normed.Ring.Units
import Mathlib.Analysis.Normed.Algebra.Spectrum
import Mathlib.Analysis.Normed.Operator.Banach
import Mathlib.Analysis.Normed.Operator.Mul
import Mathlib.Tactic

/-!
Reusable analytic certificate kernels. No native GU matrices, domain selection,
physical norm, full numerical enclosure or spectral counting is asserted here.
The norm is a computational Banach-algebra norm, not a physical energy.
-/
namespace GUFormalization.OperatorCertificate
open Finset

section Banach
variable {R : Type*} [NormedRing R] [HasSummableGeomSeries R]

/-- Power contraction suffices, even if the one-step operator is not contractive. -/
theorem power_contraction_unit (T : R) (m : ℕ) (h : ‖T ^ m‖ < 1) :
    IsUnit (1 - T) := by
  have hu := isUnit_one_sub_of_norm_lt_one h
  have hc : Commute (∑ j ∈ range m, T ^ j) (1 - T) := by
    show (∑ j ∈ range m, T ^ j) * (1 - T) =
      (1 - T) * (∑ j ∈ range m, T ^ j)
    rw [geom_sum_mul_neg, mul_neg_geom_sum]
  exact (hc.isUnit_mul_iff.mp (by rwa [geom_sum_mul_neg])).2

omit [HasSummableGeomSeries R] in
/-- An a posteriori block-power bound for any solved residual equation.
No diagonalization, positivity, or semisimplicity is required. -/
theorem block_residual_bound (T x r : R) (m : ℕ)
    (h : ‖T ^ m‖ < 1) (hr : (1 - T) * x = r) :
    ‖x‖ ≤ (∑ j ∈ range m, ‖T ^ j‖) * ‖r‖ / (1 - ‖T ^ m‖) := by
  have he : (1 - T ^ m) * x = (∑ j ∈ range m, T ^ j) * r := by
    rw [← geom_sum_mul_neg T m, mul_assoc, hr]
  have hn : ‖x‖ ≤ ‖T ^ m‖ * ‖x‖ + (∑ j ∈ range m, ‖T ^ j‖) * ‖r‖ := by
    have hx : x = T ^ m * x + (∑ j ∈ range m, T ^ j) * r := by
      rw [← he, sub_mul, one_mul]; abel
    calc
      ‖x‖ = ‖T ^ m * x + (∑ j ∈ range m, T ^ j) * r‖ := congrArg norm hx
      _ ≤ ‖T ^ m * x‖ + ‖(∑ j ∈ range m, T ^ j) * r‖ := norm_add_le _ _
      _ ≤ ‖T ^ m‖ * ‖x‖ + ‖∑ j ∈ range m, T ^ j‖ * ‖r‖ :=
        add_le_add (norm_mul_le _ _) (norm_mul_le _ _)
      _ ≤ ‖T ^ m‖ * ‖x‖ + (∑ j ∈ range m, ‖T ^ j‖) * ‖r‖ := by
        gcongr
        exact norm_sum_le _ _
  apply (le_div_iff₀ (sub_pos.mpr h)).mpr
  nlinarith

/-- A bounded perturbation preserves invertibility if its relative norm is <1.
Apply u to z-A, with Remainder the omitted operator on the SAME Banach space. -/
theorem remainder_transfer (u : Rˣ) (Remainder : R)
    (h : ‖(↑u⁻¹ : R)‖ * ‖Remainder‖ < 1) :
    IsUnit ((u : R) - Remainder) := by
  have hs : ‖(↑u⁻¹ : R) * Remainder‖ < 1 := lt_of_le_of_lt (norm_mul_le _ _) h
  have hu := u.isUnit.mul (isUnit_one_sub_of_norm_lt_one hs)
  simpa [mul_sub, ← mul_assoc] using hu
end Banach

/-- Exact two-sided Sylvester iteration: the missing norm estimate is separated
from the noncommutative transport identity. -/
theorem sylvester_iterate {R : Type*} [Ring R] (d a x r : R)
    (hx : x = d * x * a - d * r) (m : ℕ) :
    x = d ^ m * x * a ^ m - ∑ j ∈ range m, d ^ (j+1) * r * a ^ j := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ]
    have he : d ^ m * x * a ^ m =
        d ^ (m+1) * x * a ^ (m+1) - d ^ (m+1) * r * a ^ m := by
      conv_lhs => rw [hx]
      rw [pow_succ, pow_succ']
      noncomm_ring
    rw [he] at ih
    exact ih.trans (by abel)

/-- Full two-sided bound underlying the native Sylvester certificate.
The hypothesis is the actual preconditioned equation, not a chosen eigenspace. -/
theorem sylvester_bound {R : Type*} [NormedRing R] (d a x r : R) (m : ℕ)
    (hx : x = d * x * a - d * r) (hq : ‖d ^ m‖ * ‖a ^ m‖ < 1) :
    ‖x‖ ≤ (∑ j ∈ range m, ‖d ^ (j+1)‖ * ‖a ^ j‖) * ‖r‖ /
      (1 - ‖d ^ m‖ * ‖a ^ m‖) := by
  have he := sylvester_iterate d a x r hx m
  have hterms : ‖∑ j ∈ range m, d ^ (j+1) * r * a ^ j‖ ≤
      (∑ j ∈ range m, ‖d ^ (j+1)‖ * ‖a ^ j‖) * ‖r‖ := by
    calc
      _ ≤ ∑ j ∈ range m, ‖d ^ (j+1) * r * a ^ j‖ := norm_sum_le _ _
      _ ≤ ∑ j ∈ range m, (‖d ^ (j+1)‖ * ‖r‖) * ‖a ^ j‖ := by
        apply sum_le_sum
        intro j hj
        exact (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right
          (norm_mul_le _ _) (norm_nonneg _))
      _ = _ := by rw [sum_mul]; apply sum_congr rfl; intro j hj; ring
  have hn : ‖x‖ ≤ (‖d ^ m‖ * ‖a ^ m‖) * ‖x‖ +
      (∑ j ∈ range m, ‖d ^ (j+1)‖ * ‖a ^ j‖) * ‖r‖ := by
    calc
      ‖x‖ = ‖d ^ m * x * a ^ m - ∑ j ∈ range m, d ^ (j+1) * r * a ^ j‖ :=
        congrArg norm he
      _ ≤ ‖d ^ m * x * a ^ m‖ + ‖∑ j ∈ range m, d ^ (j+1) * r * a ^ j‖ :=
        norm_sub_le _ _
      _ ≤ (‖d ^ m‖ * ‖x‖) * ‖a ^ m‖ +
          (∑ j ∈ range m, ‖d ^ (j+1)‖ * ‖a ^ j‖) * ‖r‖ :=
        add_le_add ((norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right
          (norm_mul_le _ _) (norm_nonneg _))) hterms
      _ = _ := by ring
  apply (le_div_iff₀ (sub_pos.mpr hq)).mpr
  nlinarith

section SylvesterExistence
variable {R : Type*} [NormedRing R] [NormedAlgebra ℂ R] [CompleteSpace R]

omit [CompleteSpace R] in
/-- Exact powers of two-sided multiplication, retaining the left/right order. -/
theorem two_sided_power (d a : R) (m : ℕ) (x : R) :
    (ContinuousLinearMap.mulLeftRight ℂ R d a ^ m) x = d ^ m * x * a ^ m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ', mul_apply_eq_comp, ContinuousLinearMap.mulLeftRight_apply,
      ih, pow_succ' d, pow_succ a]
    simp only [mul_assoc]

/-- Existence and uniqueness for the preconditioned Sylvester equation in a
complete normed complex algebra, under the same block-power bound. -/
theorem sylvester_exists_unique (d a r : R) (m : ℕ)
    (hq : ‖d ^ m‖ * ‖a ^ m‖ < 1) : ∃! x : R, x = d * x * a - d * r := by
  let T := ContinuousLinearMap.mulLeftRight ℂ R d a
  have hpow : T ^ m = ContinuousLinearMap.mulLeftRight ℂ R (d ^ m) (a ^ m) := by
    ext x
    exact two_sided_power d a m x
  have hn : ‖T ^ m‖ < 1 := by
    rw [hpow]
    exact lt_of_le_of_lt (ContinuousLinearMap.opNorm_mulLeftRight_apply_apply_le ℂ R _ _) hq
  have hb := ContinuousLinearMap.isUnit_iff_bijective.mp (power_contraction_unit T m hn)
  have heq (x : R) : (1 - T) x = -(d * r) ↔ x = d * x * a - d * r := by
    change x - d * x * a = -(d*r) ↔ x = d*x*a - d*r
    rw [sub_eq_iff_eq_add]
    simp only [sub_eq_add_neg, add_comm]
  obtain ⟨x, hx⟩ := hb.2 (-(d*r))
  refine ⟨x, (heq x).mp hx, ?_⟩
  intro y hy
  exact hb.1 ((heq y).mpr hy |>.trans hx.symm)
omit [CompleteSpace R] [NormedAlgebra ℂ R] in
/-- Connect the preconditioned equation to XA-DX=r without commuting factors. -/
theorem sylvester_equation_iff (D : Rˣ) (a x r : R) :
    x * a - (D : R) * x = r ↔
      x = (↑D⁻¹ : R) * x * a - (↑D⁻¹ : R) * r := by
  constructor
  · intro h
    have he : (D : R) * x = x * a - r := by rw [← h]; abel
    calc
      x = (↑D⁻¹ : R) * ((D : R) * x) := by simp [← mul_assoc]
      _ = (↑D⁻¹ : R) * (x * a - r) := congrArg _ he
      _ = _ := by noncomm_ring
  · intro h
    have he := congrArg (fun y => (D : R) * y) h
    simp [mul_sub, ← mul_assoc] at he
    rw [he]
    abel

/-- Unique solution of the original Sylvester equation, with explicit inverse D. -/
theorem original_sylvester_exists_unique (D : Rˣ) (a r : R) (m : ℕ)
    (hq : ‖(↑D⁻¹ : R) ^ m‖ * ‖a ^ m‖ < 1) :
    ∃! x : R, x * a - (D : R) * x = r := by
  obtain ⟨x, hx, hu⟩ := sylvester_exists_unique (↑D⁻¹ : R) a r m hq
  exact ⟨x, (sylvester_equation_iff D a x r).mpr hx,
    fun y hy => hu y ((sylvester_equation_iff D a y r).mp hy)⟩

end SylvesterExistence

/-- Small scalar instance connects exact data to the generic Sylvester theorem. -/
theorem scalar_instance : ‖(2 : ℝ)‖ ≤
    (∑ j ∈ range 2, ‖((1/2 : ℝ) ^ (j+1))‖ * ‖(1 : ℝ) ^ j‖) * ‖(-2 : ℝ)‖ /
      (1 - ‖((1/2 : ℝ) ^ 2)‖ * ‖(1 : ℝ) ^ 2‖) := by
  apply sylvester_bound (1/2 : ℝ) 1 2 (-2) 2 <;> norm_num

/-- Numerical control uses exact rationals, not a floating-point oracle. -/
theorem small_certificate :
    (3 / 100 : ℚ) < 1 ∧ (14938 : ℚ) / (1 - 3 / 100) = 15400 ∧
    (130 : ℚ) * (1 / 1000) < 1 := by norm_num

/-- The published damping-window arithmetic, conditional on the actual derivative
and Taylor enclosure. Those analytic inputs are NOT established by this lemma. -/
theorem damping_window (rho slope error : ℝ)
    (hr : 0 < rho) (hsmall : rho ≤ 1 / 100000000000)
    (hslo : -(91/100 : ℝ) ≤ slope) (hshi : slope ≤ -(9/10 : ℝ))
    (herr : |error| ≤ 28899000000 * rho ^ 2) :
    -(119899/100000 : ℝ) * rho ≤ rho * slope + error ∧
    rho * slope + error ≤ -(61101/100000 : ℝ) * rho := by
  have hp := mul_le_mul_of_nonneg_left hsmall (le_of_lt hr)
  have he := abs_le.mp herr
  constructor <;> nlinarith [mul_le_mul_of_nonneg_left hslo (le_of_lt hr),
    mul_le_mul_of_nonneg_left hshi (le_of_lt hr)]

/-- Pointwise resolvent transfer only; no eigenvalue count or semigroup claim. -/
theorem resolvent_transfer {R : Type*} [NormedRing R] [HasSummableGeomSeries R]
    [Algebra ℂ R] (A E : R) (z : ℂ) (u : Rˣ)
    (hu : (u : R) = algebraMap ℂ R z - A)
    (h : ‖(↑u⁻¹ : R)‖ * ‖E‖ < 1) : z ∈ resolventSet ℂ (A + E) := by
  rw [spectrum.mem_resolventSet_iff]
  have ht := remainder_transfer u E h
  rw [hu] at ht
  simpa [sub_sub] using ht

/-- Strictness matters: the threshold endpoint can be singular. -/
theorem threshold_countercontrol :
    (1 : ℝ) * 1 = 1 ∧ ¬ IsUnit ((1 : ℝ) - 1) := by norm_num

end GUFormalization.OperatorCertificate

#print axioms GUFormalization.OperatorCertificate.power_contraction_unit
#print axioms GUFormalization.OperatorCertificate.block_residual_bound
#print axioms GUFormalization.OperatorCertificate.remainder_transfer
#print axioms GUFormalization.OperatorCertificate.sylvester_iterate
#print axioms GUFormalization.OperatorCertificate.small_certificate
#print axioms GUFormalization.OperatorCertificate.threshold_countercontrol

#print axioms GUFormalization.OperatorCertificate.sylvester_bound
#print axioms GUFormalization.OperatorCertificate.scalar_instance

#print axioms GUFormalization.OperatorCertificate.damping_window
#print axioms GUFormalization.OperatorCertificate.resolvent_transfer

#print axioms GUFormalization.OperatorCertificate.two_sided_power
#print axioms GUFormalization.OperatorCertificate.sylvester_exists_unique

#print axioms GUFormalization.OperatorCertificate.sylvester_equation_iff
#print axioms GUFormalization.OperatorCertificate.original_sylvester_exists_unique
