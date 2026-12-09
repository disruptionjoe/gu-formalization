import Mathlib
namespace GUFormalization.CosmologyRollTensor
-- Finite algebra core only; the nonautonomous ODE proof remains analytic.
theorem tensor_factor (r H q : ℝ) :
 r^4+6*H*r^3+(11*H^2-q)*r^2+(6*H^3-3*q*H)*r =
 r*(r+3*H)*(r^2+3*H*r+2*H^2-q) := by ring

theorem plateau_mass (H : ℝ) : 68*H^2-2*H^2=66*H^2 := by ring

theorem cone_margin (H : ℝ) :
 68*H^2-2*((4:ℝ)/3*H)^2-6*H*(6*H+3*((4:ℝ)/3*H))=40/9*H^2 := by ring

theorem cone_positive (H : ℝ) (h : 0<H) : 0<(40:ℝ)/9*H^2 := by positivity

theorem root_positive (r : ℝ) (hr : 0≤r) (eq : r^2+3*r=66) : 6<r := by nlinarith
end GUFormalization.CosmologyRollTensor
