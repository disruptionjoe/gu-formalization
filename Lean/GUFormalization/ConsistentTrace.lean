import Mathlib

/-! Elementary affine/projector controls only; not a formalized pencil or PDE theorem. -/
namespace GUFormalization.ConsistentTrace
variable {V : Type*} [AddCommGroup V] [Module ℂ V]

theorem affine_preserves_algebraic_part (J : V →ₗ[ℂ] V) (a v : V)
    (ha : J a = a) (hv : J v = 0) : J (a+v)=a := by
  rw [map_add, ha, hv, add_zero]

theorem difference_is_free (J : V →ₗ[ℂ] V) (a h k : V)
    (hh : J h = a) (hk : J k = a) : J (h-k)=0 := by
  rw [map_sub, hh, hk, sub_self]

theorem complement_fixes_free (J : V →ₗ[ℂ] V) (v : V)
    (hv : J v = 0) : ((LinearMap.id : V →ₗ[ℂ] V)-J) v=v := by
  simp [hv]

theorem native_dimension_refinement :
    (122864 : ℕ)-114660=8204 ∧ 229376-114660=114716 := by norm_num
end GUFormalization.ConsistentTrace
