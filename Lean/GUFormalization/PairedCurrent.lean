import Mathlib

/- Finite algebraic cores. Native Clifford/domain/current transfer is in prose. -/
namespace GUFormalization.PairedCurrent

theorem jordan_radical_coefficient (b c : ℝ)
    (h1 : 2*b+c=0) (h2 : 4*b+4*c=0) : c=0 := by nlinarith

theorem observation_detects_nonradical {V Q : Type*} [Zero Q]
    (N : Set V) (q : V → Q) (w : V)
    (hd : ∀ x ∈ N, q x=0) (hw : q w ≠ 0) : w ∉ N := by
  intro h; exact hw (hd w h)

theorem same_pairing_obstruction {V : Type*} (B : V → V → ℝ)
    (C : V → V) (r : V) (hpos : 0 < B (C r) (C r))
    (hdescent : ∀ x, B x (C r)=0) : False := by
  have h := hdescent (C r)
  linarith

theorem real_response_difference (a b n : ℝ) :
    (a*a+b*b)*n = a^2*n+b^2*n := by ring

theorem real_response_positive (a b n : ℝ) (hn : 0<n)
    (ha : a ≠ 0 ∨ b ≠ 0) : 0 < (a^2+b^2)*n := by
  have hs : 0 < a^2+b^2 := by
    rcases ha with h | h
    · nlinarith [sq_pos_of_ne_zero h, sq_nonneg b]
    · nlinarith [sq_pos_of_ne_zero h, sq_nonneg a]
  exact mul_pos hs hn

theorem temporal_cancel (x y : ℂ) : -x-y+y+x=0 := by ring

theorem scalar_receiver_norm : (4/3:ℚ)>0 := by norm_num

theorem inverse_trace_factor : (1:ℚ)-13 = -12 := by norm_num

theorem compatible_vertex_radical {V : Type*} (B : V → V → ℝ)
    (C : V → V) (r : V)
    (hrad : ∀ x, B x r=0)
    (hcompat : ∀ x y, B x (C y)=B (C x) y) :
    ∀ x, B x (C r)=0 := by
  intro x
  rw [hcompat]
  exact hrad (C x)

theorem inverse_normalization {R : Type*} [Ring R]
    (a ai v g : R) (ha : ai*a=1) : (g*ai)*(a*v)=g*v := by
  calc
    (g*ai)*(a*v) = g*((ai*a)*v) := by noncomm_ring
    _ = g*v := by rw [ha, one_mul]

end GUFormalization.PairedCurrent
