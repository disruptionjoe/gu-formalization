import Mathlib

/- Finite full-flow and threshold cores. ODE integration, barrier ordering and
   source/clock applicability remain reviewed prose; no PDE axioms added. -/
namespace GUFormalization.WedgeMatterDuration

noncomputable def f (e : ℝ) : ℝ := 3/2*e*(2-e)

theorem W_flow (e X Y D J : ℝ) :
    4*e*Y-2*e*X-(4*e*D-J)=4*e*(Y-X-D)+2*e*X+J := by ring

theorem f_lower (e : ℝ) (hl : 7/5 ≤ e) (hu : e ≤ 8/5) : 24/25 ≤ f e := by
  unfold f
  have h := mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ e+8/5-2 by linarith)
  nlinarith

theorem f_upper (e : ℝ) (hl : 7/5 ≤ e) (hu : e ≤ 8/5) : f e ≤ 63/50 := by
  unfold f
  have h := mul_nonneg (sub_nonneg.mpr hl) (show 0 ≤ e+7/5-2 by linarith)
  nlinarith

theorem low_speed (W e : ℝ) (hl : 7/5 ≤ e) (hu : e ≤ 8/5) (hw : W ≤ 1/3) :
    W-f e ≤ -(47/75) := by linarith [f_lower e hl hu]

theorem high_speed (W e : ℝ) (hl : 7/5 ≤ e) (hu : e ≤ 8/5) (hw : 3 ≤ W) :
    87/50 ≤ W-f e := by linarith [f_upper e hl hu]

theorem middle_growth (e X W J : ℝ) (he : 7/5 ≤ e)
    (hX : 0 ≤ X) (hW : 0 ≤ W) (hJ : 0 ≤ J) :
    28/5*W ≤ 4*e*W+2*e*X+J := by
  have he0 : 0 ≤ e := by linarith
  have h1 := mul_nonneg (show 0 ≤ e-7/5 by linarith) hW
  have h2 := mul_nonneg he0 hX
  nlinarith

theorem positive_threshold_slope (w dw : ℝ) (hw : 0 < w) (hd : 28/5*w ≤ dw) :
    0 < dw := by linarith

theorem rational_durations :
    ((8/5-7/5)/(47/75) : ℝ)=15/47 ∧
    ((8/5-7/5)/(87/50) : ℝ)=10/87 := by norm_num

theorem three_phase_sum (t1 t2 t3 L : ℝ)
    (h1 : t1 ≤ 15/47) (h2 : t2 ≤ 5*L/28) (h3 : t3 ≤ 10/87) :
    t1+t2+t3 ≤ 15/47+5*L/28+10/87 := by linarith

theorem final_rational_bound (L : ℝ) (hL : L < 11/5) :
    15/47+5*L/28+10/87 < 827/1000 := by linarith

theorem taylor_lower_exceeds_nine :
    (1+(11/5 : ℝ)+(11/5)^2/2+(11/5)^3/6+(11/5)^4/24+
      (11/5)^5/120+(11/5)^6/720+(11/5)^7/5040+(11/5)^8/40320)>9 := by norm_num

theorem phantom_NEC (a b x : ℝ) (ha : 0 < a) (hb : 0 < b) (hx : 0 < x) :
    -3*a*x-81*b*x^2 < 0 := by
  have h1 := mul_pos ha hx
  have h2 := mul_pos hb (sq_pos_of_pos hx)
  nlinarith

theorem phantom_constant_epsilon : f (3/2) = 9/8 := by norm_num [f]

end GUFormalization.WedgeMatterDuration
