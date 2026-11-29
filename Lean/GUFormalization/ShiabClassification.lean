import GUFormalization.ShiabMatrix

/-! Pointwise coefficient classification. The hypotheses below are explicit
matrix identities, not a classification oracle. Their derivation from a smooth
GU action and full Spin equivariance remains a separately stated bridge.
-/
namespace GUFormalization.ShiabClassification

open Matrix GUFormalization.ShiabMatrix

variable {𝕜 : Type*} [Field 𝕜] [CharZero 𝕜]
variable {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]

def tracelessPart (X : Mat ι 𝕜) : Mat ι 𝕜 :=
  X - (trace X / (Fintype.card ι : 𝕜)) • 1

lemma trace_tracelessPart (X : Mat ι 𝕜) : trace (tracelessPart X) = 0 := by
  have hn : (Fintype.card ι : 𝕜) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  simp [tracelessPart, trace_smul, trace_one, smul_eq_mul, hn]

/-- Orthogonality to every traceless matrix characterizes the matrix center. -/
theorem central_of_traceless_orthogonal (Z : Mat ι 𝕜)
    (h : ∀ X : Mat ι 𝕜, trace X = 0 → trace (X * Z) = 0) :
    ∃ c : 𝕜, Z = c • (1 : Mat ι 𝕜) := by
  refine ⟨trace Z / (Fintype.card ι : 𝕜), ?_⟩
  apply Matrix.ext_iff_trace_mul_left.mpr
  intro X
  have hx := h (tracelessPart X) (trace_tracelessPart X)
  simp only [tracelessPart, sub_mul, smul_mul_assoc, one_mul, trace_sub, trace_smul,
    smul_eq_mul] at hx
  simp only [mul_smul_comm, mul_one, trace_smul, smul_eq_mul]
  rw [sub_eq_zero.mp hx]
  ring

/-- A linear map killing traceless inputs and having central outputs is
incompatible with odd chirality parity unless it is zero. -/
theorem central_remainder_zero (K : Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (p : ι → 𝕜) (hp : ∀ i, p i * p i = 1)
    (kill : ∀ X, trace X = 0 → K X = 0)
    (central : ∀ X, ∃ c : 𝕜, K X = c • (1 : Mat ι 𝕜))
    (odd : ∀ X, diagonal p * K X * diagonal p = -K (diagonal p * X * diagonal p)) :
    K = 0 := by
  have hP := diagonal_involution p hp
  obtain ⟨c, hc⟩ := central (1 : Mat ι 𝕜)
  have heven : diagonal p * K 1 * diagonal p = K 1 := by
    rw [hc]
    simp only [mul_smul_comm, smul_mul_assoc, mul_one, hP]
  have ho := odd (1 : Mat ι 𝕜)
  simp only [mul_one, hP] at ho
  rw [heven] at ho
  have h1 : K 1 = 0 := by
    ext a b
    have h := congrFun (congrFun ho a) b
    simp only [Matrix.neg_apply] at h
    simp only [Matrix.zero_apply]
    linear_combination (1 / 2 : 𝕜) * h
  apply LinearMap.ext
  intro X
  have ht := kill (tracelessPart X) (trace_tracelessPart X)
  simpa [tracelessPart, map_sub, map_smul, h1] using ht

/-- Full pointwise classification: the three cyclic trace-adjoint identities,
principal Helmholtz identity and chirality parity leave only zero.
External index type may in particular be Fin 14, and matrix indices Fin 128.
The trace adjoints are tested against traceless inputs; no input/output grade
or irreducible decomposition is asserted by its name. -/
theorem coefficient_classification {ο : Type*}
    (K : ο → ο → ο → Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (D : ο → ο → ο → Mat ι 𝕜 → Mat ι 𝕜)
    (p : ι → 𝕜) (hp : ∀ i, p i * p i = 1)
    (trD : ∀ i j k X, trace (D i j k X) = 0)
    (cyclic : ∀ i j k X Y, bracket (D i j k X) Y = bracket X (D j k i Y))
    (oddD : ∀ i j k X,
      diagonal p * D i j k X * diagonal p = -D i j k (diagonal p * X * diagonal p))
    (adj : ∀ i j k X Y, trace Y = 0 →
      trace (X * K i j k Y) = trace (D i j k X * Y))
    (helmholtz : ∀ i j k X Y,
      trace (X * K i j k Y) = -trace (Y * K k j i X))
    (oddK : ∀ i j k X,
      diagonal p * K i j k X * diagonal p = -K i j k (diagonal p * X * diagonal p)) :
    ∀ i j k, K i j k = 0 := by
  have dz : ∀ i j k X, D i j k X = 0 := by
    intro i j k
    exact three_cyclic_zero (D i j k) (D j k i) (D k i j) p hp
      (trD i j k) (trD j k i) (trD k i j)
      (cyclic i j k) (cyclic j k i) (cyclic k i j) (oddD i j k)
  have kill : ∀ i j k Y, trace Y = 0 → K i j k Y = 0 := by
    intro i j k Y hy
    apply Matrix.ext_iff_trace_mul_left.mpr
    intro X
    simpa [dz] using adj i j k X Y hy
  intro i j k
  apply central_remainder_zero (K i j k) p hp (kill i j k) _ (oddK i j k)
  intro Y
  apply central_of_traceless_orthogonal
  intro X hx
  simpa [kill k j i X hx] using helmholtz i j k X Y

def tracePair : LinearMap.BilinForm 𝕜 (Mat ι 𝕜) :=
  LinearMap.mk₂ 𝕜 (fun X Y => trace (X * Y))
    (by intros; simp [add_mul]) (by intros; simp [smul_mul_assoc])
    (by intros; simp [mul_add]) (by intros; simp [mul_smul_comm])

lemma tracePair_nondegenerate : (tracePair (ι := ι) (𝕜 := 𝕜)).Nondegenerate := by
  constructor
  · intro X h
    apply Matrix.ext_iff_trace_mul_right.mpr
    intro Y
    simpa [tracePair] using h Y
  · intro Y h
    apply Matrix.ext_iff_trace_mul_left.mpr
    intro X
    simpa [tracePair] using h X

noncomputable def traceAdjoint (K : Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜) :
    Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜 :=
  tracePair.leftAdjointOfNondegenerate tracePair_nondegenerate K

lemma traceAdjoint_pair (K : Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜) (X Y : Mat ι 𝕜) :
    trace (traceAdjoint K X * Y) = trace (X * K Y) := by
  exact tracePair.isAdjointPairLeftAdjointOfNondegenerate tracePair_nondegenerate K X Y

lemma tracelessPart_pair (X Y : Mat ι 𝕜) :
    trace (tracelessPart X * Y) = trace (X * tracelessPart Y) := by
  simp only [tracelessPart, sub_mul, mul_sub, smul_mul_assoc, mul_smul_comm,
    one_mul, mul_one, trace_sub, trace_smul, smul_eq_mul]
  ring

lemma tracelessPart_of_trace_zero (X : Mat ι 𝕜) (hx : trace X = 0) :
    tracelessPart X = X := by simp [tracelessPart, hx]

lemma trace_bracket (X Y : Mat ι 𝕜) : trace (bracket X Y) = 0 := by
  simp [bracket, trace_mul_comm X Y]

lemma trace_bracket_pair (X Y Z : Mat ι 𝕜) :
    trace (bracket X Y * Z) = trace (X * bracket Y Z) := by
  simp only [bracket, sub_mul, mul_sub, trace_sub]
  rw [← mul_assoc X Y Z, trace_mul_cycle Y X Z, trace_mul_comm (Z * Y) X]

noncomputable def centeredAdjoint (K : Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜) (X : Mat ι 𝕜) :=
  tracelessPart (traceAdjoint K X)

lemma centeredAdjoint_pair (K : Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (X Y : Mat ι 𝕜) (hy : trace Y = 0) :
    trace (centeredAdjoint K X * Y) = trace (X * K Y) := by
  rw [centeredAdjoint, tracelessPart_pair, tracelessPart_of_trace_zero Y hy,
    traceAdjoint_pair]

lemma adjoint_cyclic (K L : Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (cyclic : ∀ X Y Z, trace (X * K (bracket Y Z)) = trace (Y * L (bracket Z X))) :
    ∀ X Y, bracket (centeredAdjoint K X) Y = bracket X (centeredAdjoint L Y) := by
  intro X Y
  apply Matrix.ext_iff_trace_mul_right.mpr
  intro Z
  calc
    trace (bracket (centeredAdjoint K X) Y * Z)
        = trace (centeredAdjoint K X * bracket Y Z) := trace_bracket_pair _ _ _
    _ = trace (X * K (bracket Y Z)) := centeredAdjoint_pair _ _ _ (trace_bracket _ _)
    _ = trace (Y * L (bracket Z X)) := cyclic X Y Z
    _ = trace (centeredAdjoint L Y * bracket Z X) :=
      (centeredAdjoint_pair _ _ _ (trace_bracket _ _)).symm
    _ = trace (bracket (centeredAdjoint L Y) Z * X) := (trace_bracket_pair _ _ _).symm
    _ = trace (X * bracket (centeredAdjoint L Y) Z) := trace_mul_comm _ _
    _ = trace (bracket X (centeredAdjoint L Y) * Z) := (trace_bracket_pair _ _ _).symm

lemma parity_pair (P X Y : Mat ι 𝕜) :
    trace ((P * X * P) * Y) = trace (X * (P * Y * P)) := by
  calc
    trace ((P * X * P) * Y) = trace (P * (X * (P * Y))) := by simp only [mul_assoc]
    _ = trace ((X * (P * Y)) * P) := trace_mul_comm _ _
    _ = trace (X * (P * Y * P)) := by simp only [mul_assoc]

lemma trace_parity (P X : Mat ι 𝕜) (hp : P * P = 1) :
    trace (P * X * P) = trace X := by
  simpa only [mul_one, hp] using parity_pair P X 1

lemma tracelessPart_parity (P X : Mat ι 𝕜) (hp : P * P = 1) :
    tracelessPart (P * X * P) = P * tracelessPart X * P := by
  simp [tracelessPart, trace_parity P X hp, mul_sub, sub_mul,
    mul_smul_comm, smul_mul_assoc, hp]

lemma tracelessPart_neg (X : Mat ι 𝕜) : tracelessPart (-X) = -tracelessPart X := by
  simp only [tracelessPart, trace_neg, neg_div, neg_smul, sub_neg_eq_add, neg_sub]
  abel

lemma traceAdjoint_odd (K : Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜) (P : Mat ι 𝕜)
    (odd : ∀ X, P * K X * P = -K (P * X * P)) :
    ∀ X, P * traceAdjoint K X * P = -traceAdjoint K (P * X * P) := by
  intro X
  apply Matrix.ext_iff_trace_mul_right.mpr
  intro Y
  have hk : K (P * Y * P) = -(P * K Y * P) := by rw [odd Y]; simp
  calc
    trace ((P * traceAdjoint K X * P) * Y)
        = trace (traceAdjoint K X * (P * Y * P)) := parity_pair _ _ _
    _ = trace (X * K (P * Y * P)) := traceAdjoint_pair _ _ _
    _ = -trace (X * (P * K Y * P)) := by rw [hk]; simp
    _ = -trace ((P * X * P) * K Y) := congrArg Neg.neg (parity_pair _ _ _).symm
    _ = -trace (traceAdjoint K (P * X * P) * Y) :=
      congrArg Neg.neg (traceAdjoint_pair _ _ _).symm
    _ = trace ((-traceAdjoint K (P * X * P)) * Y) := by simp

lemma centeredAdjoint_odd (K : Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜) (P : Mat ι 𝕜)
    (hp : P * P = 1) (odd : ∀ X, P * K X * P = -K (P * X * P)) :
    ∀ X, P * centeredAdjoint K X * P = -centeredAdjoint K (P * X * P) := by
  intro X
  unfold centeredAdjoint
  rw [← tracelessPart_parity P _ hp, traceAdjoint_odd K P odd X, tracelessPart_neg]

/-- Classification directly from raw variational trace identities and parity.
Adjoints and their tracelessness/cyclic compatibility are constructed and proved,
not premises of this theorem. -/
theorem variational_classification {ο : Type*}
    (K : ο → ο → ο → Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (p : ι → 𝕜) (hp : ∀ i, p i * p i = 1)
    (cubic : ∀ i j k X Y Z,
      trace (X * K i j k (bracket Y Z)) = trace (Y * K j k i (bracket Z X)))
    (quadratic : ∀ i j k X Y,
      trace (X * K i j k Y) = -trace (Y * K k j i X))
    (parity : ∀ i j k X,
      diagonal p * K i j k X * diagonal p = -K i j k (diagonal p * X * diagonal p)) :
    ∀ i j k, K i j k = 0 := by
  apply coefficient_classification K (fun i j k => centeredAdjoint (K i j k)) p hp
  · intros; exact trace_tracelessPart _
  · intros i j k; exact adjoint_cyclic _ _ (cubic i j k)
  · intros i j k
    exact centeredAdjoint_odd _ _ (diagonal_involution p hp) (parity i j k)
  · intros; exact (centeredAdjoint_pair _ _ _ ‹_›).symm
  · exact quadratic
  · exact parity

/-- The explicitly expanded derivative pairing of the quadratic response.
This finite polynomial model precedes the separate smooth-action bridge. -/
def responseHessian {ο : Type*} [Fintype ο]
    (K : ο → ο → ο → Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (T b c : ο → Mat ι 𝕜) : 𝕜 :=
  ∑ i, ∑ j, ∑ k,
    trace (c i * K i j k (bracket (b j) (T k) + bracket (T j) (b k)))

lemma responseHessian_single {ο : Type*} [Fintype ο] [DecidableEq ο]
    (K : ο → ο → ο → Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (i j k : ο) (X Y Z : Mat ι 𝕜) :
    responseHessian K (Pi.single k Z) (Pi.single j Y) (Pi.single i X) =
      trace (X * K i j k (bracket Y Z)) + trace (X * K i k j (bracket Z Y)) := by
  classical
  have bz : ∀ A : Mat ι 𝕜, bracket 0 A = 0 := by intro A; simp [bracket]
  have zb : ∀ A : Mat ι 𝕜, bracket A 0 = 0 := by intro A; simp [bracket]
  simp only [responseHessian, map_add, mul_add, trace_add, Finset.sum_add_distrib]
  simp only [Pi.single_apply, apply_ite, ite_mul, mul_ite, bz, zb,
    map_zero, zero_mul, mul_zero, trace_zero]
  simp
  congr 1
  · rw [Finset.sum_eq_single j]
    · simp
    · intro b _ hb
      simp [hb, bz]
    · simp
  · rw [Finset.sum_eq_single k]
    · simp
    · intro b _ hb
      simp [hb, bz]
    · simp

/-- Hessian symmetry yields every cubic coefficient identity, including
repeated exterior indices; no distinct-index assumption is hidden. -/
theorem cubic_of_hessian {ο : Type*} [Fintype ο] [DecidableEq ο]
    (K : ο → ο → ο → Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (skew : ∀ i j k, K i k j = -K i j k)
    (symm : ∀ T b c, responseHessian K T b c = responseHessian K T c b) :
    ∀ i j k X Y Z,
      trace (X * K i j k (bracket Y Z)) = trace (Y * K j k i (bracket Z X)) := by
  intro i j k X Y Z
  have h := symm (Pi.single k Z) (Pi.single j Y) (Pi.single i X)
  rw [responseHessian_single, responseHessian_single] at h
  have anti : ∀ A B : Mat ι 𝕜, bracket B A = -bracket A B := by
    intros; simp [bracket]
  rw [skew i j k, anti Y Z, skew j k i, anti Z X] at h
  simp only [LinearMap.neg_apply, map_neg, neg_neg, mul_neg, trace_neg] at h
  linear_combination (1 / 2 : 𝕜) * h

/-- Fixed-linear finite variational classification with cubic compatibility
derived from the expanded Hessian, not supplied as a coefficient oracle. -/
theorem hessian_variational_classification {ο : Type*} [Fintype ο] [DecidableEq ο]
    (K : ο → ο → ο → Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (p : ι → 𝕜) (hp : ∀ i, p i * p i = 1)
    (skew : ∀ i j k, K i k j = -K i j k)
    (symm : ∀ T b c, responseHessian K T b c = responseHessian K T c b)
    (quadratic : ∀ i j k X Y,
      trace (X * K i j k Y) = -trace (Y * K k j i X))
    (parity : ∀ i j k X,
      diagonal p * K i j k X * diagonal p = -K i j k (diagonal p * X * diagonal p)) :
    ∀ i j k, K i j k = 0 :=
  variational_classification K p hp (cubic_of_hessian K skew symm) quadratic parity

/-- The full solution set of the stated coefficient conditions is the
singleton zero family. Nonzero admissible coefficients therefore do not exist. -/
theorem admissible_iff_zero {ο : Type*}
    (K : ο → ο → ο → Mat ι 𝕜 →ₗ[𝕜] Mat ι 𝕜)
    (p : ι → 𝕜) (hp : ∀ i, p i * p i = 1) :
    ((∀ i j k X Y Z,
      trace (X * K i j k (bracket Y Z)) = trace (Y * K j k i (bracket Z X))) ∧
     (∀ i j k X Y, trace (X * K i j k Y) = -trace (Y * K k j i X)) ∧
     (∀ i j k X,
      diagonal p * K i j k X * diagonal p = -K i j k (diagonal p * X * diagonal p))) ↔
    ∀ i j k, K i j k = 0 := by
  constructor
  · rintro ⟨cubic, quadratic, parity⟩
    exact variational_classification K p hp cubic quadratic parity
  · intro h
    simp only [h, LinearMap.zero_apply, mul_zero, zero_mul, trace_zero, neg_zero,
      implies_true, and_self]

end GUFormalization.ShiabClassification
