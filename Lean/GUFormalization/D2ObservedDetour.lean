import Mathlib

/-! Limited algebraic fragment only: no differential geometry, D2 stationarity,
analytic remainder, domain, or twistor correspondence is formalized here. -/
namespace GUFormalization.D2ObservedDetour

theorem commutator_expansion {R : Type*} [Ring R] (a b : R) :
    a * (a * b - b * a) - (a * b - b * a) * a =
      a*a*b - (a*b*a + a*b*a) + b*a*a := by noncomm_ring

theorem double_commutator {R : Type*} [Ring R] (a b : R)
    (hab : b*a = -(a*b)) :
    a * (a * b - b * a) - (a * b - b * a) * a =
      a*a*b + a*a*b + a*a*b + a*a*b := by
  have hm : a*b*a = -(a*a*b) := by
    calc
      a*b*a = a*(b*a) := by rw [mul_assoc]
      _ = a*(-(a*b)) := by rw [hab]
      _ = -(a*a*b) := by simp only [mul_neg, mul_assoc]
  have hn : b*a*a = a*a*b := by
    calc
      b*a*a = (-(a*b))*a := by rw [hab]
      _ = -(a*b*a) := by rw [neg_mul]
      _ = a*a*b := by rw [hm, neg_neg]
  rw [commutator_expansion, hm, hn]
  abel

theorem raised_signature (e : ℚ) (he : e*e=1) : e*(4*e)=4 := by nlinarith

theorem four_dimensional_sum : (3:ℚ)*4=12 := by norm_num

theorem cubic_coefficient : -(12:ℚ)*(21/4)^3 = -(27783/16) := by norm_num

theorem coefficient_nonzero : (-(27783/16):ℚ) ≠ 0 := by norm_num

end GUFormalization.D2ObservedDetour
