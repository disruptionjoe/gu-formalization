import Mathlib

/- Finite algebraic core. BH curvature geometry, product measures, variation,
   physical state admission and source transfer remain reviewed prose. -/
namespace GUFormalization.WedgeShapeFactorization

noncomputable def A (u : ℝ) := (2*u^8+93*(u^4-1)^2)/(8*u^6)
noncomputable def B (u : ℝ) := (2+5*(u^4+1)^2)/(8*u^6)
noncomputable def f (u : ℝ) := u-1/u^3
noncomputable def g (u : ℝ) := 130*u-127/u^3
noncomputable def defect (u : ℝ) :=
  (u-1)^2*(u^3+u^2+u+1)*(130*u^3+127*u^2+127*u+127)/u^6

theorem curvature_cross_coefficient : (-7/8+25/2 : ℝ)=93/8 := by norm_num

theorem ratio_identity (u : ℝ) (hu : u ≠ 0) : B u-11*A u = -(f u)*(g u) := by
  unfold A B f g; field_simp; ring

theorem defect_factor (u : ℝ) (hu : u ≠ 0) : (f u)*(g u-3)=defect u := by
  unfold f g defect; field_simp; ring

theorem pointwise_balance (u : ℝ) (hu : u ≠ 0) :
    B u-11*A u+defect u+3*f u=0 := by
  rw [ratio_identity u hu, ← defect_factor u hu]; ring

theorem defect_nonnegative (u : ℝ) (hu : 0 < u) : 0 ≤ defect u := by
  unfold defect; positivity

theorem defect_positive (u : ℝ) (hu : 0 < u) (hn : u ≠ 1) : 0 < defect u := by
  have hsq : 0 < (u-1)^2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hn)
  unfold defect; positivity

theorem defect_zero_iff (u : ℝ) (hu : 0 < u) : defect u=0 ↔ u=1 := by
  constructor
  · intro h
    by_contra hn
    have hp := defect_positive u hu hn
    linarith
  · intro h; simp [defect,h]

theorem A_positive (u : ℝ) (hu : 0 < u) : 0 < A u := by unfold A; positivity

theorem B_positive (u : ℝ) (hu : 0 < u) : 0 < B u := by unfold B; positivity

theorem conformal_values : A 1=1/4 ∧ B 1=11/4 ∧ defect 1=0 := by
  norm_num [A,B,defect]

theorem two_atom_Einstein : (4/5:ℝ)*f 2+(1/5)*f (1/2)=0 := by norm_num [f]

theorem two_atom_ratio_failure :
    (4/5:ℝ)*B 2+(1/5)*B (1/2) < 11*((4/5)*A 2+(1/5)*A (1/2)) := by
  norm_num [A,B]

theorem finite_positive_balance (a b d balance : ℝ) (hd : 0 ≤ d)
    (hi : b-11*a+d+3*balance=0) (hb : balance=0) : b ≤ 11*a := by linarith

theorem strict_balance (a b d balance : ℝ) (hd : 0 < d)
    (hi : b-11*a+d+3*balance=0) (hb : balance=0) : b < 11*a := by linarith

theorem conformal_curvature_coefficient : (3+(5/2)*9 : ℝ)=51/2 := by norm_num

theorem Weyl_symbol_nonzero (q : ℝ) (hq : q ≠ 0) : (51/2:ℝ)*q^2 ≠ 0 := by
  exact mul_ne_zero (by norm_num) (pow_ne_zero 2 hq)

end GUFormalization.WedgeShapeFactorization
