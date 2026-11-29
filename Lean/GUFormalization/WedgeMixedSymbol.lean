import Mathlib

/- Finite coefficient, degree and characteristic-polynomial cores.
   Geometry, reference integration, on-shell admission and PDE conclusions
   remain reviewed prose. No source/physical axioms are imported. -/
namespace GUFormalization.WedgeMixedSymbol

noncomputable def weight (b ci cj : ℝ) : ℝ := (b-cj)^2/(4*b^3*ci*cj)

theorem weight_nonnegative (b ci cj : ℝ) (hb : 0 < b) (hi : 0 < ci) (hj : 0 < cj) :
    0 ≤ weight b ci cj := by unfold weight; positivity

theorem weight_zero_iff (b ci cj : ℝ) (hb : 0 < b) (hi : 0 < ci) (hj : 0 < cj) :
    weight b ci cj = 0 ↔ b=cj := by
  have hd : 4*b^3*ci*cj ≠ 0 := ne_of_gt (by positivity)
  constructor
  · intro h
    have hh : (b-cj)^2=0 := (div_eq_zero_iff).mp h |>.resolve_right hd
    nlinarith [sq_nonneg (b-cj)]
  · intro h
    simp [weight,h]

theorem positive_square_kernel (w x : ℝ) (hw : 0 < w) (h : w*x^2=0) : x=0 := by
  have hx := (mul_eq_zero.mp h).resolve_left (ne_of_gt hw)
  nlinarith [sq_nonneg x]

theorem sum_six_kernel (a b c d e f : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) (he : 0 ≤ e) (hf : 0 ≤ f)
    (h : a+b+c+d+e+f=0) : a=0 ∧ b=0 ∧ c=0 ∧ d=0 ∧ e=0 ∧ f=0 := by
  constructor; linarith
  constructor; linarith
  constructor; linarith
  constructor; linarith
  constructor <;> linarith

theorem kernel_dimensions :
    (6-3*4/2 : ℤ)=0 ∧ (6-2*3/2 : ℤ)=3 ∧
    (6-1*2/2 : ℤ)=5 ∧ (6-0*1/2 : ℤ)=6 := by norm_num

theorem shifted_average (s h : ℝ) : (h+3*(h/3))/32=h/16 := by ring

theorem positive_temporal_cancellation (h : ℝ) :
    (2/3)*(-h/32)+(1/3)*(h/16)=0 := by ring

theorem signed_temporal_control (h : ℝ) : 32*(-h/32)-27*(-h/27)=0 := by ring

theorem full_TT_mixture (T K : ℝ) :
    (2/3)*(-T*(T-2*K)^2/16)+
    (1/3)*((210*T^3-217*T^2*K+232*T*K^2-149*K^3)/1680)=
    K*(623*T^2-608*T*K-149*K^2)/5040 := by ring

theorem spatial_remainder (K : ℝ) (hK : 0 < K) :
    K*(623*(0:ℝ)^2-608*0*K-149*K^2)/5040 < 0 := by
  have hk2 : 0 < K^2 := sq_pos_of_pos hK
  have hk3 : 0 < K*K^2 := mul_pos hK hk2
  nlinarith

theorem characteristic_brackets :
    (623*(-(1/4:ℝ))^2-608*(-(1/4:ℝ))-149)>0 ∧
    (623*(-(1/8:ℝ))^2-608*(-(1/8:ℝ))-149)<0 := by norm_num

theorem root_product_negative : (-149/623 : ℝ)<0 := by norm_num

theorem discriminant : (608^2+4*623*149 : ℝ)=4*185243 := by norm_num

theorem trace_not_gauge (q : ℝ) (hq : 0 < q) : -3*q < 0 := by linarith

theorem degree_ladder (m : ℕ) : 6 + m = (m+4)+2 := by omega

theorem fifth_not_quartic (c : ℝ) (hc : c ≠ 0) : 120*c ≠ 0 := by
  exact mul_ne_zero (by norm_num) hc

theorem formal_third_adjoint : ((-1:ℤ)^3)*(-2)=2 := by norm_num

end GUFormalization.WedgeMixedSymbol
