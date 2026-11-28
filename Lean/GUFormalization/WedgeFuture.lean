import Mathlib

/- Finite algebra/sign cores only. The nonlinear stable manifold, asymptotics,
full metric rows and source/physical interpretation are reviewed in prose. -/
namespace GUFormalization.WedgeFuture

theorem rate_window (H g mu : ℝ) (hH : 0 < H) (hg : 0 < g)
    (heq : g^2 + 3*H*g = mu) (hmu : mu < 4*H^2) : g < H := by
  by_contra hn
  have hge : H ≤ g := le_of_not_gt hn
  have hp : 0 ≤ (g-H)*(g+4*H) := mul_nonneg (sub_nonneg.mpr hge) (by linarith)
  nlinarith

theorem stable_rate (H g : ℝ) (hg : 0 < g) (hgh : g < H) :
    -4*H < -3*H-g ∧ -3*H-g < -3*H := by constructor <;> linarith

theorem positive_F (b H g : ℝ) (hb : 0 < b) (hH : 0 < H)
    (hg : 0 < g) (hgh : g < H) : 0 < 6*b*(H-g)*(g+4*H) := by positivity

theorem scalar_coefficient (P H g F : ℝ) (hP : 0 < P) (hH : 0 < H)
    (hg : 0 < g) (hF : 0 < F) : 0 < P*(3*H+g)*(4*H+g)/F := by positivity

theorem dust_coefficient (P k a : ℝ) (hP : 0 < P) (hk : 0 < k)
    (ha : 0 < a) : -(1+P*k/a) < 0 := by
  have hp : 0 < P*k/a := by positivity
  linarith

theorem crossing_identity (H g Cs Cm Cr S M R : ℝ)
    (hz : Cs*S-Cm*M+Cr*R=0) :
    (-3*H-g)*Cs*S+3*H*Cm*M-4*H*Cr*R = -g*Cm*M-(H-g)*Cr*R := by
  calc
    _ = (-3*H-g)*(Cs*S-Cm*M+Cr*R)-g*Cm*M-(H-g)*Cr*R := by ring
    _ = _ := by rw [hz]; ring

theorem critical_radiation (P k F : ℝ) (hF : F ≠ 0) (h : P*k=F) :
    (4:ℝ)/3*(P*k/F-1)=0 := by rw [h]; field_simp; ring

theorem normalized_ratio (N d P H : ℝ) (hd : d ≠ 0) (hP : P ≠ 0)
    (hH : H ≠ 0) : (N/(3*P*H^2))/(d/(3*P*H^2))=N/d := by field_simp

theorem native_rate_bound : (13068:ℝ)/3995 < 4 := by norm_num

theorem double_crossing_core :
    -1+3*(1:ℝ)-2*1^2=0 ∧
    -1+3*((1:ℝ)/2)-2*((1:ℝ)/2)^2=0 ∧
    -(1:ℝ)/2*(3-4*1)>0 ∧
    -(1:ℝ)/2*((1:ℝ)/2)*(3-4*((1:ℝ)/2))<0 := by norm_num

end GUFormalization.WedgeFuture
