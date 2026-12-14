import Mathlib
/-! Limited scalar controls only; no native operator or PDE domain formalization. -/
namespace GUFormalization.BoundarySteelmen
 theorem residual_complete (a b c d : ℝ) :
   (-a-b+c=0 ∧ -a+b+d=0) ↔ (c=a+b ∧ d=a-b) := by constructor <;> intro h <;> constructor <;> linarith [h.1,h.2]
 theorem incomplete_accepts : -(0:ℚ)-0+0=0 := by norm_num
 theorem full_rejects : -(0:ℚ)+0+1 ≠ 0 := by norm_num
 def trace (x : ℝ × ℝ × ℝ × ℝ) : ℝ × ℝ × ℝ × ℝ :=
   (x.1,x.2.1,x.1+x.2.1,x.1-x.2.1)
 theorem filling_ambiguity (a b t u : ℝ) :
   trace (a,b,0,t) = trace (a,b,0,u) := rfl
 theorem minus_loop (a b : ℝ) (h : (-a,-b)=(a,b)) : a=0 ∧ b=0 := by
   have h1 := congrArg Prod.fst h
   have h2 := congrArg Prod.snd h
   simp only at h1 h2
   constructor <;> linarith
 theorem phase_visible (a b : ℝ) (h:a+b=0) : a-b= -2*b := by linarith
 theorem phase_form (f a b : ℝ) : f^2+a^2+(-b)^2=f^2+a^2+b^2 := by ring
end GUFormalization.BoundarySteelmen
