import Mathlib

/-! Generic algebraic interface lemmas, not a native GU state construction.
The positive space H and the map h are supplied hypotheses. No PDE domain,
physical star, boundary law, or trajectory existence is constructed here. -/
namespace StateInterface

section Linear
variable {𝕜 E V : Type*} [Field 𝕜]
  [AddCommGroup E] [Module 𝕜 E] [AddCommGroup V] [Module 𝕜 V]

/-- A linear realization factors through the declared quotient exactly when
it kills the declared null subspace. -/
theorem quotient_descent_iff (N : Submodule 𝕜 E) (r : E →ₗ[𝕜] V) :
    (∃ R : (E ⧸ N) →ₗ[𝕜] V, R.comp N.mkQ = r) ↔ N ≤ LinearMap.ker r := by
  constructor
  · rintro ⟨R, hR⟩ x hx
    have hz : N.mkQ x = 0 := by simpa using hx
    have he : R (N.mkQ x) = r x := LinearMap.congr_fun hR x
    simpa [hz] using he.symm
  · intro h
    exact ⟨N.liftQ r h, N.liftQ_mkQ r h⟩

/-- Faithful quotient realization requires equality, not merely inclusion. -/
theorem faithful_quotient_iff (N : Submodule 𝕜 E) (r : E →ₗ[𝕜] V)
    (hd : N ≤ LinearMap.ker r) :
    Function.Injective (N.liftQ r hd) ↔ LinearMap.ker r = N := by
  constructor
  · intro hi
    apply le_antisymm _ hd
    intro x hx
    have he : N.liftQ r hd (N.mkQ x) = N.liftQ r hd 0 := by
      simpa using hx
    have hz := hi he
    simpa using hz
  · intro he
    apply LinearMap.ker_eq_bot.mp
    exact N.ker_liftQ_eq_bot r hd he.le

/-- Equality of realized states determines the h-coordinate exactly when the
realization kernel is contained in the h-kernel. -/
theorem representative_iff_kernel {H : Type*} [AddCommGroup H] [Module 𝕜 H]
    (r : E →ₗ[𝕜] V) (h : E →ₗ[𝕜] H) :
    (∀ x y, r x = r y → h x = h y) ↔ LinearMap.ker r ≤ LinearMap.ker h := by
  constructor
  · intro hp x hx
    have he := hp x 0 (by simpa using hx)
    simpa using he
  · intro hk x y he
    have hz : x - y ∈ LinearMap.ker r := by simp [LinearMap.mem_ker, he]
    have hh := hk hz
    simpa [LinearMap.mem_ker, map_sub, sub_eq_zero] using hh
end Linear

section Pairing
variable {E V H : Type*} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup V] [Module ℝ V] [NormedAddCommGroup H] [InnerProductSpace ℝ H]

/-- The supplied positive pairing is independent of representatives in im r
iff r loses no h-information. This does not construct a native positive h. -/
theorem pairing_descent_iff (r : E →ₗ[ℝ] V) (h : E →ₗ[ℝ] H) :
    (∀ x x' y y', r x = r x' → r y = r y' →
      inner ℝ (h x) (h y) = inner ℝ (h x') (h y')) ↔
      LinearMap.ker r ≤ LinearMap.ker h := by
  constructor
  · intro hp x hx
    have hr : r x = r 0 := by simpa using hx
    have hz := hp x 0 x 0 hr hr
    have hn : inner ℝ (h x) (h x) = 0 := by simpa using hz
    exact (inner_self_eq_zero.mp hn)
  · intro hk x x' y y' hx hy
    have hp := (representative_iff_kernel r h).mpr hk
    rw [hp x x' hx, hp y y' hy]

/-- Together, quotient descent and pairing descent demand exactly ker r=ker h. -/
theorem combined_descent_iff (r : E →ₗ[ℝ] V) (h : E →ₗ[ℝ] H) :
    ((∃ R : (E ⧸ LinearMap.ker h) →ₗ[ℝ] V,
        R.comp (LinearMap.ker h).mkQ = r) ∧
      (∀ x x' y y', r x = r x' → r y = r y' →
        inner ℝ (h x) (h y) = inner ℝ (h x') (h y'))) ↔
      LinearMap.ker r = LinearMap.ker h := by
  rw [quotient_descent_iff, pairing_descent_iff]
  exact ⟨fun hs => le_antisymm hs.2 hs.1, fun he => ⟨he.ge, he.le⟩⟩
end Pairing

/-- Domain guarantees compose; this asserts neither nonemptiness nor existence
of trajectories that stay inside the domain. -/
theorem domain_composition {X Y Z : Type*} (D : Set X) (E : Set Y) (F : Set Z)
    (f : X → Y) (g : Y → Z) (hf : Set.MapsTo f D E) (hg : Set.MapsTo g E F) :
    Set.MapsTo (g ∘ f) D F := fun _ hx => hg (hf hx)

/-- A supplied intertwining transports a supplied invariant subspace. -/
theorem transported_invariance {𝕜 E V : Type*} [Field 𝕜]
    [AddCommGroup E] [Module 𝕜 E] [AddCommGroup V] [Module 𝕜 V]
    (S : Submodule 𝕜 E) (K : E →ₗ[𝕜] E) (A : V →ₗ[𝕜] V)
    (r : E →ₗ[𝕜] V) (hK : ∀ x ∈ S, K x ∈ S)
    (hi : A.comp r = r.comp K) :
    ∀ y ∈ S.map r, A y ∈ S.map r := by
  rintro y ⟨x, hx, rfl⟩
  exact ⟨K x, hK x hx, (LinearMap.congr_fun hi x).symm⟩

#print axioms quotient_descent_iff
#print axioms faithful_quotient_iff
#print axioms representative_iff_kernel
#print axioms pairing_descent_iff
#print axioms combined_descent_iff
#print axioms domain_composition
#print axioms transported_invariance
end StateInterface
