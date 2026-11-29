import Mathlib

/- Finite algebra only. Native constant rank and semialgebraic growth are prose. -/
namespace GUFormalization.CWStateLifting

theorem compatible_lift {V : Type*} (p g r : V → V) (y : V)
    (hp : ∀ x, p (p x)=p x) (hg : ∀ x, g (p x)=g x)
    (hr : g (r y)=y) : p (p (r y))=p (r y) ∧ g (p (r y))=y := by
  exact ⟨hp (r y), (hg (r y)).trans hr⟩

theorem lift_freedom {V : Type*} [AddCommGroup V] [Module ℂ V]
    (g : V →ₗ[ℂ] V) (x y : V) (h : g x=g y) : g (x-y)=0 := by
  rw [map_sub, h, sub_self]

theorem projected_injectivity {V : Type*} [Zero V] (p a v : V → V)
    (h : ∀ x, p x=v (a x)) (hv : v 0=0) (x : V)
    (hp : p x=x) (ha : a x=0) : x=0 := by
  rw [← hp, h, ha, hv]

theorem forced_rows {R : Type*} [Ring R] (a c h0 h1 vv x dx f df ddf : R)
    (h1zero : a*h1=0) (hcross : a*h0+c*h1=0)
    (hid : c*h0+a*vv=1) (hdyn : a*dx+c*x= -(a*vv*f)) :
    a*(dx-h0*df-h1*ddf)+c*(x-h0*f-h1*df)= -f := by
  have hz : a*h1*ddf=0 := by rw [h1zero, zero_mul]
  have hc : a*h0*df+c*h1*df=0 := by rw [← add_mul, hcross, zero_mul]
  have hi : c*h0*f+a*vv*f=f := by rw [← add_mul, hid, one_mul]
  calc
    _ = (a*dx+c*x)-(a*h0*df+c*h1*df)-a*h1*ddf-c*h0*f := by
      simp only [mul_sub, ← mul_assoc]
      abel
    _ = -(a*vv*f)-c*h0*f := by rw [hdyn, hc, hz]; simp
    _ = -(c*h0*f+a*vv*f) := by abel
    _ = -f := by rw [hi]

theorem algebraic_offset_invisible {V : Type*} [AddCommGroup V] [Module ℂ V]
    (p : V →ₗ[ℂ] V) (x a b : V) (hx : p x=x)
    (ha : p a=0) (hb : p b=0) : p (x-a-b)=x := by
  rw [map_sub, map_sub, hx, ha, hb, sub_zero, sub_zero]

theorem companion_threshold (y : ℂ) : (y, (0:ℂ))=(0,0) ↔ y=0 := by
  simp

theorem companion_positive_denominator (l : ℝ) : 0 < (1+l^2)^2 := by positivity

theorem multiplicity_sum :
  (45057+13+78+286+715+1287+1716+78+286+715+1287+1716+1716+1287+715+286+78+13+1 : ℕ)=57330 := by norm_num

theorem descriptor_dimension : (2*57330+114716 : ℕ)=229376 := by norm_num

end GUFormalization.CWStateLifting
