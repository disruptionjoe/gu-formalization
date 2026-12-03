import Mathlib

/- Finite coefficient checks only. No ODE, PDE, cosmology or source theorem. -/
namespace GUFormalization.CosmologyGRSector

theorem two_modes_force_E (E V k₁ k₂ : ℝ)
    (h₁ : E * k₁ ^ 2 - V = 0) (h₂ : E * k₂ ^ 2 - V = 0)
    (hne : k₁ ^ 2 ≠ k₂ ^ 2) : E = 0 := by
  have hp : E * (k₁ ^ 2 - k₂ ^ 2) = 0 := by nlinarith [h₁, h₂]
  rcases mul_eq_zero.mp hp with h | h
  · exact h
  · exact False.elim (hne (sub_eq_zero.mp h))

theorem reduced_D_coefficient (p dp ddp r dr Q dQ : ℝ)
    (hE : 2 * dp = p ^ 2) (hdE : ddp = p * dp) :
    ddp + 2 * dr - p * dp - p * r + (-Q - 2 * dp + p^2 - r) * p + dQ
      = 2 * (dr - p * r) - p * Q + dQ := by
  rw [← hE, hdE]
  ring

theorem reduced_scalar_coefficient (p dp r dr ddr Q : ℝ)
    (hE : 2 * dp = p ^ 2) :
    ddr - p * dr + (-Q - 2 * dp + p^2 - r) * r
      = ddr - p * dr - (Q+r)*r := by
  rw [← hE]
  ring

theorem transported_potential (p r dr Q dQ : ℝ) :
    2 * dr + dQ - p * (2*r+Q) = 2*(dr-p*r)-p*Q+dQ := by ring

end GUFormalization.CosmologyGRSector
