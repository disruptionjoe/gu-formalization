import Mathlib

/- Finite algebraic cores. Coefficient ownership, metric equations and analytic
   Fourier/source domains are supplied by the separately reviewed report. -/
namespace GUFormalization.WedgeEFT

theorem hierarchy_floor (u : ℝ) (hu : 0 < u) (hu1 : u ≤ 1) :
    (3995 : ℝ) / 13068 ≤ (3995 : ℝ) / (13068 * u) := by
  apply (le_div_iff₀ (by positivity : 0 < (13068 : ℝ) * u)).2
  nlinarith

theorem tensor_sign (u : ℝ) (hu : 0 < u) (hu1 : u ≤ 1) :
    1 - (2585 : ℝ) / (2178 * u) ≤ -(407 : ℝ) / 2178 := by
  have h : (2585 : ℝ) / 2178 ≤ (2585 : ℝ) / (2178 * u) := by
    apply (le_div_iff₀ (by positivity : 0 < (2178 : ℝ) * u)).2
    nlinarith
  linarith

theorem conformal_sign (u : ℝ) (hu : 0 < u) (hu1 : u ≤ 1) :
    1 - (3995 : ℝ) / (3267 * u) ≤ -(728 : ℝ) / 3267 := by
  have h : (3995 : ℝ) / 3267 ≤ (3995 : ℝ) / (3267 * u) := by
    apply (le_div_iff₀ (by positivity : 0 < (3267 : ℝ) * u)).2
    nlinarith
  linarith

theorem critical_residue_nonzero : (1 : ℝ) / 4 < (3995 : ℝ) / 13068 := by norm_num

theorem twoH_divergence : (1 : ℝ) < 52 * ((3995 : ℝ) / 13068)^2 := by norm_num

theorem slow_band_control : (901 : ℝ) / 10000 * ((3995 : ℝ) / 13068)^2 < 1 := by norm_num

theorem finite_inverse_residual (z : ℂ) (n : ℕ) :
    (1-z) * (∑ j ∈ Finset.range (n+1), z^j) = 1-z^(n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    rw [mul_add, ih, pow_succ]
    ring

theorem relative_inverse_error (z p a : ℂ) (n : ℕ)
    (hp : (1-z)*p=a) :
    (∑ j ∈ Finset.range (n+1), z^j)*a-p = -(z^(n+1))*p := by
  rw [← hp]
  calc
    (∑ j ∈ Finset.range (n+1), z^j) * ((1-z)*p) - p =
        ((1-z)*(∑ j ∈ Finset.range (n+1), z^j))*p-p := by ring
    _ = (1-z^(n+1))*p-p := by rw [finite_inverse_residual]
    _ = -(z^(n+1))*p := by ring

theorem future_error (y approx : ℝ) (hy : 0 ≤ y) (ha : approx=0) :
    |y-approx| = y := by rw [ha, sub_zero, abs_of_nonneg hy]

end GUFormalization.WedgeEFT
