import Mathlib

/-! Exact real scalar polarization/variational core only. The all-n matrix proof,
functional calculus and native GU typing are in the accompanying note. -/
namespace GUFormalization.PositiveGraphVariation

/-- One complex coordinate, real action, arbitrary complex scalar generator a+ib. -/
theorem real_graph_density_identity (x y vx vy p dp a b : ℝ) :
    p * (x * (vx - (a*x-b*y)) + y * (vy - (b*x+a*y))) =
    (p*(x*vx+y*vy) + dp*(x*x+y*y)/2) -
      (dp+2*a*p)*(x*x+y*y)/2 := by ring

theorem transported_graph_density (x y vx vy p dp a b : ℝ)
    (h : dp + 2*a*p = 0) :
    p * (x * (vx - (a*x-b*y)) + y * (vy - (b*x+a*y))) =
    p*(x*vx+y*vy) + dp*(x*x+y*y)/2 := by
  rw [real_graph_density_identity, h]
  ring

/-- Real canonical two-form vanishes on p=conjugate(u) times a real scalar. -/
theorem scalar_graph_isotropic (p dx dy ex ey : ℝ) :
    (p*dx)*ex - (p*dy)*(-ey) - (p*ex)*dx + (p*ey)*(-dy) = 0 := by ring

/-- The stable two-coordinate rotation has a nonzero off-shell witness. -/
theorem rotation_off_shell (t : ℝ) : (1, -t) ≠ (0, 0) := by
  intro h
  have hh := congrArg Prod.fst h
  norm_num at hh

example : 4*1920 = 7680 ∧ 2*1920 = 3840 := by norm_num
end GUFormalization.PositiveGraphVariation
