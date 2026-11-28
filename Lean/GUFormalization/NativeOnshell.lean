import Mathlib

/- Finite evaluation, descent and algebraic cores. Analytic CK, the differential
current argument and physical transfer are reviewed prose, not axiomatized here. -/
namespace GUFormalization.NativeOnshell

theorem relation_from_surjective_evaluation {P V : Type*} (ev : P → V)
    (hs : Function.Surjective ev) (f : V → ℝ)
    (h : ∀ p, f (ev p) = 0) : ∀ v, f v = 0 := by
  intro v
  obtain ⟨p, hp⟩ := hs v
  rw [← hp]
  exact h p

theorem witness_from_surjective_evaluation {P V : Type*} (ev : P → V)
    (hs : Function.Surjective ev) (f : V → ℝ) (v : V) (hv : f v ≠ 0) :
    ∃ p, f (ev p) ≠ 0 := by
  obtain ⟨p, hp⟩ := hs v
  exact ⟨p, by simpa [hp] using hv⟩

theorem independent_pair_evaluation {P Q V W : Type*} (e : P → V) (f : Q → W)
    (he : Function.Surjective e) (hf : Function.Surjective f) :
    Function.Surjective (fun z : P × Q => (e z.1, f z.2)) := by
  intro z
  obtain ⟨p, hp⟩ := he z.1
  obtain ⟨q, hq⟩ := hf z.2
  exact ⟨(p,q), by simp [hp,hq]⟩

theorem separating_descent_injective {V Q I W : Type*} (q : V → Q) (j : I → V → W)
    (sep : ∀ x y, (∀ i, j i x = j i y) → x = y)
    (desc : ∀ i, ∃ f : Q → W, ∀ x, j i x = f (q x)) : Function.Injective q := by
  intro x y h
  apply sep x y
  intro i
  obtain ⟨f, hf⟩ := desc i
  rw [hf x, hf y, h]

theorem left_inverse_annihilator {R : Type*} [MonoidWithZero R]
    (l e k : R) (hi : l * e = 1) (hk : e * k = 0) : k = 0 := by
  calc
    k = 1 * k := (one_mul k).symm
    _ = (l * e) * k := by rw [hi]
    _ = l * (e * k) := mul_assoc l e k
    _ = 0 := by rw [hk, mul_zero]

theorem right_inverse_annihilator {R : Type*} [MonoidWithZero R]
    (l e k : R) (hi : e * l = 1) (hk : k * e = 0) : k = 0 := by
  calc
    k = k * 1 := (mul_one k).symm
    _ = k * (e * l) := by rw [hi]
    _ = (k * e) * l := (mul_assoc k e l).symm
    _ = 0 := by rw [hk, zero_mul]

theorem semisimple_F (a : ℝ) : a+13*(-a/12)= -a/12 := by ring

theorem triple_F (a : ℝ) : a+13*(-a)= -12*a := by ring

theorem pole_distinct (k : ℝ) (hk : k ≠ 0) : -k/6 ≠ k/6 := by
  intro h
  apply hk
  linarith

theorem residue_norm (x y : ℝ) (h : x^2+y^2=0) : x=0 ∧ y=0 := by
  constructor <;> nlinarith [sq_nonneg x, sq_nonneg y]

theorem residue_partition (p : ℝ) : (1+p)/2+(1-p)/2=1 := by ring

theorem pole_denominator (k w : ℝ) : (k+6*w)*(k-6*w)=k^2-36*w^2 := by ring

theorem stable_scalar_root (H g : ℝ) :
    (-3*H-g)^2+3*H*(-3*H-g)-(g^2+3*H*g)=0 := by ring

theorem stable_scalar_negative (H g : ℝ) (hH : 0 < H) (hg : 0 < g) :
    -3*H-g < 0 := by linarith

end GUFormalization.NativeOnshell
