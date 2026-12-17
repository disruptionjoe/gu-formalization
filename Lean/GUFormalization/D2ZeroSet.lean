-- Limited arithmetic only; no full D2 tensor/formal theorem claimed.
namespace GUFormalization.D2ZeroSet
theorem residual_cleared : (-6 : Int)*1 + (-3)*(-6) + 2*3 + 3*(-6) = 0 := by decide
theorem mu_cleared : (-3 : Int)*(-1) + 5*1 + (-5)*(-1) = 13 := by decide
theorem nonzero_mu : (13 : Int) != 0 := by decide
theorem positive_mu : (13 : Int) > 0 := by decide
theorem timelike_rank_one : (-2 : Int) - (-1) = -1 := by decide
end GUFormalization.D2ZeroSet
