import Mathlib

/- Finite algebra and arithmetic only. PDE, native representation bridge,
   topology, bordism and APS are reviewed prose/literature inputs. -/
namespace GUFormalization.CubicGlobalCheck

theorem cancellation_polynomial (l n z : ℂ) :
    (l^2+n^2) * (z+l-(z-Complex.I*n)) =
    (l+Complex.I*n)^2*(l-Complex.I*n) := by
  have hi := Complex.I_mul_I
  calc
    _ = (l^2+n^2)*(l+Complex.I*n) := by ring
    _ = (l+Complex.I*n)^2*(l-Complex.I*n) := by
      linear_combination ((l+Complex.I*n)*n^2) * hi

theorem rational_cancellation (l n z : ℂ)
    (h : l+Complex.I*n ≠ 0) :
    (l+Complex.I*n)/((l+Complex.I*n)*(l-Complex.I*n)*(z-Complex.I*n)*(z+l)) =
    1/((l-Complex.I*n)*(z-Complex.I*n)*(z+l)) := by
  rw [show (l+Complex.I*n)*(l-Complex.I*n)*(z-Complex.I*n)*(z+l) =
    (l+Complex.I*n)*((l-Complex.I*n)*(z-Complex.I*n)*(z+l)) by ring]
  simpa only [mul_one] using mul_div_mul_left 1 ((l-Complex.I*n)*(z-Complex.I*n)*(z+l)) h

theorem stable_RS_coefficient (q : ℚ) :
    1-(4+q)/24=(20-q)/24 := by ring

theorem stable_tangent_ranks : (6-2 : ℤ)=5-1 ∧ (5-1 : ℤ)=4 := by norm_num

theorem virtual_trace_zero (q c₁ c₃ p₁ : ℚ) (h₁:c₁=0) (h₃:c₃=0) :
    (4+q)*c₃+(20-q)*p₁*c₁/24=0 := by simp [h₁,h₃]

theorem even_RS_factor (a b : ℤ) : (a*(2*b)) % 2=0 := by
  rw [show a*(2*b)=2*(a*b) by ring]
  omega

theorem branching144 : (48+2*36+3*8 : ℕ)=144 ∧ (36+4*8 : ℕ)=68 := by norm_num

theorem native_pair_gaps :
    (3461/18-(26/3)^2 : ℚ)=2109/18 ∧
    ((26/3)^2-53/18 : ℚ)=1299/18 := by norm_num

theorem stable_third_packet : (7^2+(3/4)^2-(13/4)^2 : ℚ)=39 ∧ (39-3 : ℚ)=6^2 := by norm_num

theorem final_threshold : (7^2+(3/4)^2-(37/4)^2 : ℚ)= -36 := by norm_num

end GUFormalization.CubicGlobalCheck
