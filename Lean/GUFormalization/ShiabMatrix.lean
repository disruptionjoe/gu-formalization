import Mathlib

/-! Universal matrix part of the fixed-linear Shiab classification.
No decomposition tables or scalar-quasicentroid classification are assumed.
The parity operation is conjugation by a supplied diagonal involution.
-/
namespace GUFormalization.ShiabMatrix

open Matrix

variable {𝕜 : Type*} [Field 𝕜] [CharZero 𝕜]
variable {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]

abbrev Mat (ι : Type*) (𝕜 : Type*) := Matrix ι ι 𝕜

def bracket (X Y : Mat ι 𝕜) : Mat ι 𝕜 := X * Y - Y * X

lemma self_bracket_zero (D : Mat ι 𝕜 → Mat ι 𝕜)
    (qc : ∀ X Y, bracket (D X) Y = bracket X (D Y)) (X : Mat ι 𝕜) :
    bracket (D X) X = 0 := by
  have h := qc X X
  ext i j
  have hij := congrFun (congrFun h i) j
  simp only [bracket, Matrix.sub_apply] at hij ⊢
  simp only [Matrix.zero_apply]
  linear_combination (1 / 2 : 𝕜) * hij

lemma parity_fixed_of_commute (P Z : Mat ι 𝕜) (hP : P * P = 1)
    (hZ : Z * P = P * Z) : P * Z * P = Z := by
  calc
    P * Z * P = Z * (P * P) := by rw [← hZ, mul_assoc]
    _ = Z := by rw [hP, mul_one]

lemma parity_generator_killed (D : Mat ι 𝕜 → Mat ι 𝕜) (P : Mat ι 𝕜)
    (hP : P * P = 1)
    (qc : ∀ X Y, bracket (D X) Y = bracket X (D Y))
    (odd : ∀ X, P * D X * P = -D (P * X * P)) : D P = 0 := by
  have hc : D P * P = P * D P := sub_eq_zero.mp (self_bracket_zero D qc P)
  have hf := parity_fixed_of_commute P (D P) hP hc
  have ho := odd P
  have hp3 : P * P * P = P := by rw [hP, one_mul]
  rw [hp3, hf] at ho
  ext i j
  have hij := congrFun (congrFun ho i) j
  simp only [Matrix.neg_apply] at hij
  simp only [Matrix.zero_apply]
  linear_combination (1 / 2 : 𝕜) * hij

lemma image_parity_fixed (D : Mat ι 𝕜 → Mat ι 𝕜) (P : Mat ι 𝕜)
    (hP : P * P = 1)
    (qc : ∀ X Y, bracket (D X) Y = bracket X (D Y))
    (odd : ∀ X, P * D X * P = -D (P * X * P)) (X : Mat ι 𝕜) :
    P * D X * P = D X := by
  have hp0 := parity_generator_killed D P hP qc odd
  have h := qc P X
  simp only [hp0, bracket, zero_mul, mul_zero, sub_self] at h
  exact parity_fixed_of_commute P (D X) hP (sub_eq_zero.mp h.symm).symm

lemma even_input_killed (D : Mat ι 𝕜 → Mat ι 𝕜) (P : Mat ι 𝕜)
    (hP : P * P = 1)
    (qc : ∀ X Y, bracket (D X) Y = bracket X (D Y))
    (odd : ∀ X, P * D X * P = -D (P * X * P))
    (X : Mat ι 𝕜) (hx : P * X * P = X) : D X = 0 := by
  have h := odd X
  rw [hx, image_parity_fixed D P hP qc odd X] at h
  ext i j
  have hij := congrFun (congrFun h i) j
  simp only [Matrix.neg_apply] at hij
  simp only [Matrix.zero_apply]
  linear_combination (1 / 2 : 𝕜) * hij

lemma diagonal_unit_even (p : ι → 𝕜) (hp : ∀ i, p i * p i = 1) (i : ι) :
    diagonal p * single i i 1 * diagonal p = (single i i 1 : Mat ι 𝕜) := by
  ext a b
  simp only [diagonal_mul, mul_diagonal, single_apply]
  split_ifs with h
  · obtain ⟨rfl, rfl⟩ := h
    simpa using hp i
  · simp

lemma diagonal_involution (p : ι → 𝕜) (hp : ∀ i, p i * p i = 1) :
    (diagonal p : Mat ι 𝕜) * diagonal p = 1 := by
  rw [diagonal_mul_diagonal]
  simpa only [hp] using (diagonal_one : (diagonal (fun _ : ι => (1 : 𝕜))) = 1)

lemma image_offdiagonal_zero (D : Mat ι 𝕜 → Mat ι 𝕜) (p : ι → 𝕜)
    (hp : ∀ i, p i * p i = 1)
    (qc : ∀ X Y, bracket (D X) Y = bracket X (D Y))
    (odd : ∀ X, diagonal p * D X * diagonal p = -D (diagonal p * X * diagonal p))
    (X : Mat ι 𝕜) (i j : ι) (hij : i ≠ j) : D X i j = 0 := by
  have he := even_input_killed D (diagonal p) (diagonal_involution p hp) qc odd
    (single j j 1) (diagonal_unit_even p hp j)
  have h := qc X (single j j 1)
  rw [he] at h
  have hentry := congrFun (congrFun h i) j
  simpa [bracket, hij, hij.symm] using hentry

lemma image_diagonals_equal (D : Mat ι 𝕜 → Mat ι 𝕜)
    (qc : ∀ X Y, bracket (D X) Y = bracket X (D Y))
    (off : ∀ X i j, i ≠ j → D X i j = 0)
    (X : Mat ι 𝕜) (i j : ι) : D X i i = D X j j := by
  by_cases hij : i = j
  · simp [hij]
  have hs := self_bracket_zero D qc (single i j 1)
  have he := congrFun (congrFun hs i) j
  have de : D (single i j 1) i i = D (single i j 1) j j := by
    simpa [bracket, sub_eq_zero] using he
  have h := congrFun (congrFun (qc X (single i j 1)) i) j
  have diag : D (single i j 1) = diagonal (fun k => D (single i j 1) k k) := by
    ext a b
    by_cases hab : a = b
    · subst b; simp
    · simp [diagonal_apply, hab, off _ a b hab]
  have rhs : bracket X (D (single i j 1)) i j =
      X i j * D (single i j 1) j j - D (single i j 1) i i * X i j := by
    conv_lhs => rw [diag]
    simp [bracket, mul_diagonal, diagonal_mul]
  rw [rhs, de] at h
  have hh : D X i i - D X j j = 0 := by
    simpa [bracket, mul_comm] using h
  exact sub_eq_zero.mp hh

/-- A parity-odd quasicentroid has only central outputs. No linearity or
irreducible-decomposition premise is used. -/
theorem odd_quasicentroid_central (D : Mat ι 𝕜 → Mat ι 𝕜) (p : ι → 𝕜)
    (hp : ∀ i, p i * p i = 1)
    (qc : ∀ X Y, bracket (D X) Y = bracket X (D Y))
    (odd : ∀ X, diagonal p * D X * diagonal p = -D (diagonal p * X * diagonal p))
    (X : Mat ι 𝕜) : ∃ c : 𝕜, D X = c • (1 : Mat ι 𝕜) := by
  let i := Classical.choice (inferInstance : Nonempty ι)
  refine ⟨D X i i, ?_⟩
  ext a b
  by_cases hab : a = b
  · subst b
    simpa using image_diagonals_equal D qc (image_offdiagonal_zero D p hp qc odd) X a i
  · simp [hab, image_offdiagonal_zero D p hp qc odd X a b hab]

/-- The universal real/complex matrix exclusion used in the Shiab argument. -/
theorem odd_quasicentroid_traceless_zero (D : Mat ι 𝕜 → Mat ι 𝕜) (p : ι → 𝕜)
    (hp : ∀ i, p i * p i = 1)
    (qc : ∀ X Y, bracket (D X) Y = bracket X (D Y))
    (odd : ∀ X, diagonal p * D X * diagonal p = -D (diagonal p * X * diagonal p))
    (tr : ∀ X, trace (D X) = 0) : ∀ X, D X = 0 := by
  intro X
  obtain ⟨c, hc⟩ := odd_quasicentroid_central D p hp qc odd X
  have ht := tr X
  rw [hc, trace_smul, trace_one, smul_eq_mul] at ht
  have hn : (Fintype.card ι : 𝕜) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  have hz := (mul_eq_zero.mp ht).resolve_right hn
  simp [hc, hz]

lemma central_of_commutes (Z : Mat ι 𝕜) (hc : ∀ X, X * Z = Z * X) :
    ∃ c : 𝕜, Z = c • (1 : Mat ι 𝕜) := by
  have hz : Z ∈ Set.center (Mat ι 𝕜) := by
    simpa only [Semigroup.mem_center_iff] using hc
  rw [Matrix.center_eq_scalar_image] at hz
  obtain ⟨c, _, hc⟩ := hz
  refine ⟨c, hc.symm.trans ?_⟩
  ext i j
  simp [Matrix.scalar, Matrix.diagonal_apply, Matrix.one_apply, Pi.algebraMap_apply]

lemma traceless_bracket_separation (U V : Mat ι 𝕜)
    (hu : trace U = 0) (hv : trace V = 0)
    (h : ∀ X, bracket X U = bracket X V) : U = V := by
  have hc : ∀ X, X * (U - V) = (U - V) * X := by
    intro X
    have hx := h X
    unfold bracket at hx
    ext i j
    have hentry := congrFun (congrFun hx i) j
    simp only [Matrix.sub_apply] at hentry
    simp only [mul_sub, sub_mul, Matrix.sub_apply]
    linear_combination hentry
  obtain ⟨c, hc⟩ := central_of_commutes (U - V) hc
  have ht : trace (U - V) = 0 := by simp [hu, hv]
  rw [hc, trace_smul, trace_one, smul_eq_mul] at ht
  have hn : (Fintype.card ι : 𝕜) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  have hz := (mul_eq_zero.mp ht).resolve_right hn
  apply sub_eq_zero.mp
  simp [hc, hz]

/-- The three variational cyclic receivers collapse, on actual matrices,
without postulating centerlessness or a scalar classification. -/
theorem three_cyclic_zero (D E F : Mat ι 𝕜 → Mat ι 𝕜) (p : ι → 𝕜)
    (hp : ∀ i, p i * p i = 1)
    (trD : ∀ X, trace (D X) = 0) (trE : ∀ X, trace (E X) = 0)
    (trF : ∀ X, trace (F X) = 0)
    (h₁ : ∀ X Y, bracket (D X) Y = bracket X (E Y))
    (h₂ : ∀ X Y, bracket (E X) Y = bracket X (F Y))
    (h₃ : ∀ X Y, bracket (F X) Y = bracket X (D Y))
    (odd : ∀ X, diagonal p * D X * diagonal p = -D (diagonal p * X * diagonal p)) :
    ∀ X, D X = 0 := by
  have swapped : ∀ X Y, bracket (E X) Y = bracket X (D Y) := by
    intro X Y
    have h := h₁ Y X
    unfold bracket at h ⊢
    ext i j
    have hentry := congrFun (congrFun h i) j
    simp only [Matrix.sub_apply] at hentry ⊢
    linear_combination hentry
  have hDF : D = F := by
    funext Y
    apply traceless_bracket_separation _ _ (trD Y) (trF Y)
    intro X
    exact (swapped X Y).symm.trans (h₂ X Y)
  have qc : ∀ X Y, bracket (D X) Y = bracket X (D Y) := by
    intro X Y
    simpa only [← hDF] using h₃ X Y
  exact odd_quasicentroid_traceless_zero D p hp qc odd trD

end GUFormalization.ShiabMatrix
