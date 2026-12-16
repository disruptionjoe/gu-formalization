-- Arithmetic controls only; native Clifford/current identities are separately checked.
namespace D2ConnectionKinetic
 theorem paired_minor_nonzero : (64 : Int) ≠ 0 := by decide
 theorem alternating_determinant : (64 : Int) * 64 = 4096 := by decide
 theorem paired_dimension : 6 + 6 = (12 : Nat) := by decide
end D2ConnectionKinetic
