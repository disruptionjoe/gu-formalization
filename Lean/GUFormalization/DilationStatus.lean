import Mathlib
/-! Limited coefficient identities, not a native covariant phase-space theorem. -/
namespace GUFormalization.DilationStatus

theorem fibre_dilation_norm (a : ℝ) : (2*a)^2 - (2*a)^2/2 = 2*a^2 := by ring

theorem trace_relative_lapse_time (a : ℝ) : a/2*(3-(-1))=2*a := by ring

theorem trace_relative_lapse_space (a : ℝ) : a/2*(1-1)=0 := by ring

-- A nonzero contraction is compatible with invariance of its Hamiltonian charge.
theorem hamiltonian_dilation_charge (q p : ℝ) : q*p+(-p)*q=0 := by ring

-- Regular auxiliary elimination cancels this factor, not all other sector measures.
theorem reduction_jacobian (d : ℝ) (h : d ≠ 0) : |d| / |d| = 1 := by
  exact div_self (abs_ne_zero.mpr h)

-- Scalar determinant bookkeeping for one canonical second-class pair.
theorem bracket_pair_det (d e : ℝ) : 0*e-d*(-d)=d^2 := by ring

-- Product-rule decomposition retains the bulk term; it does not set it to zero.
theorem surface_remainder (dlk ldk sk : ℝ) :
    (dlk+ldk)+(sk-ldk)=dlk+sk := by ring

end GUFormalization.DilationStatus
