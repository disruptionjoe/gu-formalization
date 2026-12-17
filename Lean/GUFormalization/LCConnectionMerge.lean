-- Limited arithmetic controls only; exact Clifford checks live in Python.
namespace GUFormalization.LCConnectionMerge
theorem old_rank : 4*128=512 := by decide
theorem new_rank : 6*128=768 := by decide
theorem additional_rank : 768-512=256 := by decide
theorem kernel_rank : 1920-768=1152 := by decide
theorem blade_square_scalar : -(2*2 : Int) = -4 := by decide
theorem response_invertible_scalar : (-4 : Int) != 0 := by decide
theorem fixed_clock_control : (403 : Nat)%4=3 := by decide
end GUFormalization.LCConnectionMerge
