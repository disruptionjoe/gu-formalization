import Mathlib

/-! Finite algebra only. Native ranks and PDE/section identities are external
exact/reviewed arguments, not certified here. -/
namespace NativeJointCurrent
variable {A : Type*} [Ring A]
def comm (a b : A) : A := a*b-b*a

theorem ward_product (p q g u : A) :
    -(p*g)*q*u + p*q*(g*u) = p*(comm q g)*u := by
  unfold comm
  noncomm_ring

theorem conjugate_cancellation (q g : A) : comm q g + comm g q = 0 := by
  unfold comm
  noncomm_ring

theorem identity_balance (g : A) : comm 1 g = 0 := by simp [comm]

theorem graph_covariance (r l q dl : A) (h : dl = r*l-l*q) :
    r*l = dl+l*q := by rw [h]; noncomm_ring

theorem two_jet_obstruction {V W Z : Type*} [AddCommGroup V] [AddCommGroup W]
    [AddCommGroup Z] (f : V →+ W) (g : V →+ Z)
    (h : ∀ v, f v = 0 → g v = 0 → v = 0)
    (v : V) (hv : v ≠ 0) : f v ≠ 0 ∨ g v ≠ 0 := by
  by_contra hn
  push Not at hn
  exact hv (h v hn.1 hn.2)

theorem first_witness : (11/72 : ℚ) ≠ 0 := by norm_num

theorem second_witness : (-5/144 : ℚ) ≠ 0 := by norm_num

theorem scalar_section_cancellation (h a : A) : h*a + (-(h*a)) = 0 := by simp
end NativeJointCurrent
#print axioms NativeJointCurrent.ward_product
#print axioms NativeJointCurrent.two_jet_obstruction
