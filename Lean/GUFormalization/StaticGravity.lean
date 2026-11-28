import Mathlib

/- Finite algebra/sign cores. Elliptic regularity, distributional sources,
Green domains and physical inference remain independently reviewed prose. -/
namespace GUFormalization.StaticGravity

theorem principal_det (a b : ℝ) :
    (2*(a+2*b))*(-(3*a+8*b))-(-2*(a+4*b))*(a+4*b)
      = -4*a*(a+3*b) := by ring

theorem wedge_rows (c a : ℝ) (ha : a ≠ 0) :
    (12*a*(23*c/(34*a))-22*a*(11*c/(34*a))=c) ∧
    (11*a*(23*c/(34*a))-23*a*(11*c/(34*a))=0) := by
  constructor <;> field_simp <;> ring

theorem no_newton_contact (x y : ℝ)
    (h0 : 12*x-22*y=0) (hs : 11*x-23*y=0) : x=0 ∧ y=0 := by
  constructor <;> linarith

theorem slip_and_light : ((11:ℝ)/34)/(23/34)=11/23 ∧
    ((23:ℝ)/34+11/34)/(2*(23/34))=17/23 := by norm_num

theorem cancellation : (1:ℝ)+1/3-4/3=0 ∧ (1:ℝ)-1/3-2/3=0 := by
  norm_num

theorem positive_response (k M a : ℝ) (hk : 0 < k) (hM : 0 < M)
    (ha : 0 < a) : 0 < 23*k*M/(272*Real.pi*a) := by positivity

theorem negative_cusp (k M a : ℝ) (hk : 0 < k) (hM : 0 < M)
    (ha : 0 < a) : -(23*k*M/(272*Real.pi*a)) < 0 := by
  exact neg_neg_of_pos (positive_response k M a hk hM ha)

theorem finite_size_bound (M I R r : ℝ) (hM : 0 < M)
    (hR : 0 ≤ R) (hr : R < r) (hI : I ≤ M*R^2) :
    0 < M*r^2-I/3 := by
  have hrpos : 0 < r := lt_of_le_of_lt hR hr
  have hsq : R^2 < r^2 := by nlinarith
  have hmul : M*R^2 < M*r^2 := mul_lt_mul_of_pos_left hsq hM
  nlinarith [sq_nonneg R]

theorem scale_bound (u : ℝ) (hu : u ≤ 1) :
    (13068:ℝ)/235*u ≤ 13068/235 := by nlinarith

theorem positive_dS_factors (u : ℝ) (hu : u ≤ 1) :
    0 < 66-(13068:ℝ)/235*u ∧ 0 < 68-(13068:ℝ)/235*u := by
  constructor <;> nlinarith

theorem PM_line (A a K : ℝ) (ha : a ≠ 0)
    (h : -A/a-66*K=2*K) : A+68*a*K=0 := by
  have hx : -A-66*K*a=2*K*a := (div_eq_iff ha).mp (by
    calc (-A-66*K*a)/a = -A/a-66*K := by field_simp
         _ = 2*K := h)
  nlinarith

theorem angular_mean (r y : ℝ) (hr : r ≠ 0) (hy : y ≠ 0) :
    ((r+y)^3-(r-y)^3)/(6*r*y)=r+y^2/(3*r) := by
  field_simp <;> ring

end GUFormalization.StaticGravity
