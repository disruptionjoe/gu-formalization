import Mathlib

/-! Finite linear factorization and scalar canonical controls only.
No supermanifold, PDE domain, native Clifford lift or physical state is formalized. -/
namespace GUFormalization.FermionCanonicalView

variable {E V : Type*} [AddCommGroup E] [Module ℂ E]
  [AddCommGroup V] [Module ℂ V]

theorem factor_of_kernel (O : E →ₗ[ℂ] V) (J : V →ₗ[ℂ] E)
    (C : E →ₗ[ℂ] E) (oj : ∀ v, O (J v) = v)
    (hn : ∀ n, O n = 0 → O (C n) = 0) (x : E) :
    O (C x) = O (C (J (O x))) := by
  have hz : O (x - J (O x)) = 0 := by simp [oj]
  have h := hn (x - J (O x)) hz
  simpa only [map_sub, sub_eq_zero] using h

theorem kernel_of_factor (O : E →ₗ[ℂ] V) (C : E →ₗ[ℂ] E)
    (K : V →ₗ[ℂ] V) (h : ∀ x, O (C x) = K (O x))
    (n : E) (hn : O n = 0) : O (C n) = 0 := by
  rw [h, hn, map_zero]

theorem factor_iff_kernel (O : E →ₗ[ℂ] V) (J : V →ₗ[ℂ] E)
    (C : E →ₗ[ℂ] E) (oj : ∀ v, O (J v) = v) :
    (∃ K : V →ₗ[ℂ] V, ∀ x, O (C x) = K (O x)) ↔
      (∀ n, O n = 0 → O (C n) = 0) := by
  constructor
  · rintro ⟨K,h⟩ n hn
    exact kernel_of_factor O C K h n hn
  · intro hn
    exact ⟨(O.comp C).comp J, fun x => factor_of_kernel O J C oj hn x⟩

theorem independent_dual_current (O : E →ₗ[ℂ] V) (C : E →ₗ[ℂ] E)
    (K : V →ₗ[ℂ] V) (h : ∀ x, O (C x) = K (O x))
    (lam : V →ₗ[ℂ] ℂ) (x : E) :
    (lam.comp O) (C x) = lam (K (O x)) := by
  simpa using congrArg lam (h x)

theorem response_defect_excludes_factor (O : E →ₗ[ℂ] V)
    (C : E →ₗ[ℂ] E) (lam : V →ₗ[ℂ] ℂ) (n : E)
    (hn : O n = 0) (hd : lam (O (C n)) ≠ 0) :
    ¬ ∃ K : V →ₗ[ℂ] V, ∀ x, O (C x) = K (O x) := by
  rintro ⟨K,h⟩
  apply hd
  rw [kernel_of_factor O C K h n hn, map_zero]

theorem cotangent_gluing (ap am bp bm df da db : ℂ) :
    ap*df + bp*(da+db) + am*df + bm*(da-db) =
      (ap+am)*df + (bp+bm)*da + (bp-bm)*db := by ring

theorem dual_split_invisible (ap am sigma df : ℂ) :
    (ap+sigma)*df + (am-sigma)*df = (ap+am)*df := by ring

theorem graph_and_current_force_stationary (d a b : ℝ)
    (transport : d+a+b=0) (current : a+b=0) : d=0 := by linarith

theorem positive_square_excludes_skew (vv cv cvv : ℝ)
    (pos : 0 < vv) (nonneg : 0 ≤ cv) (square : cvv=vv/8)
    (skew : cv+cvv=0) : False := by linarith

theorem native_receiver_inverse : (3/16 : ℂ) * (8/3) * 2 = 1 := by norm_num

end GUFormalization.FermionCanonicalView
