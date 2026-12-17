-- Arithmetic controls only, not a formalization of the D2 proof.
namespace GUFormalization.D2GlobalZero
theorem real_zero_relation : (2-1 : Int)*(6-2)=2^2 := by decide
theorem real_block_discriminant : (1-6 : Int)^2-4*2^2=9 := by decide
theorem jordan_boundary : (1-3 : Int)^2-4*1^2=0 := by decide
theorem jordan_zero_relation : (2-1 : Int)*(3-2)=1 := by decide
theorem transverse_positive : (-6 : Int)*2*(1-6)*(1+6)*(6-2)=1680 := by decide
theorem positive_control : (1680 : Int)>0 := by decide
theorem full_zero_distinction : (13 : Int)!=0 := by decide
end GUFormalization.D2GlobalZero
