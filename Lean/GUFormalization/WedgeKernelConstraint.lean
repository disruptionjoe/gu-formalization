import Mathlib

/- Algebraic cores only. Differential transfer, covariance/rank, Rouché
   perturbation and Schwartz packet estimates remain reviewed prose. -/
namespace GUFormalization.WedgeKernelConstraint

theorem derivative_compression {R : Type*} [Ring R]
    (p a b dp : R) (hpa : p*a=0) (hd : b*p+a*dp=0) : p*b*p=0 := by
  have h := congrArg (fun x : R => p*x) hd
  simpa only [mul_add, ← mul_assoc, hpa, zero_mul, add_zero, mul_zero] using h

theorem constraint_reconstruction {R : Type*} [Ring R]
    (m g d v j : R) (hmg : m*g=1) : d*v+m*(g*(j-d*v))=j := by
  rw [← mul_assoc m g, hmg, one_mul]
  noncomm_ring

theorem range_schur_identity {R : Type*} [Ring R]
    (b e g d v j : R) :
    b*v+e*(g*(j-d*v))=(b-e*g*d)*v+e*g*j := by noncomm_ring

theorem symmetric_antisymmetric_cancel (h a : ℝ) : h*a+h*(-a)=0 := by ring

theorem conformal_null_block (b : ℝ) : b*0-1*1=(-1:ℝ) := by ring

theorem rouche_boundary_constant : (1/4:ℝ)*(2-1/4)=7/16 := by norm_num

theorem positive_disk_growth (s : ℝ) (h : |s-1|<1/4) : 3/4<s := by
  have hh := (abs_lt.mp h).1
  linarith

theorem negative_normal_shell : -(4:ℂ)^2-(5*Complex.I)^2=9 := by
  calc
    _ = -16-25*Complex.I^2 := by ring
    _ = _ := by rw [Complex.I_sq]; norm_num

theorem constrained_growth_polynomial (a b c rho lam : ℝ) :
    a*(b*c-rho^2)+c*lam^2=a*b*c-a*rho^2+c*lam^2 := by ring

theorem timelike_normal_example : ((2:ℝ)/4)*10^2-2*3=44 := by norm_num

theorem spacelike_normal_example : -((2:ℝ)/4)*10^2-2*3=(-56:ℝ) := by norm_num

end GUFormalization.WedgeKernelConstraint
