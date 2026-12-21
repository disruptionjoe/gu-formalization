namespace GUFormalization.D2ClockMetric

-- Only the zero-transport obstruction is formalized. Native source evaluation
-- and the geometric transport hypotheses are supplied by the exact owner.
theorem not_invariant_of_zero_nonzero {V W : Type}
    (transport : V → W) (zeroV : V) (zeroW : W)
    (source0 : V) (source1 : W)
    (htransport : transport zeroV = zeroW)
    (hzero : source0 = zeroV) (hnonzero : source1 ≠ zeroW) :
    source1 ≠ transport source0 := by
  intro hinvariant
  apply hnonzero
  rw [hinvariant, hzero, htransport]

theorem annihilated_source_not_invariant {X V : Type}
    (source : X → V) (orbit : X → X) (transport : V → V)
    (zero : V) (x : X) (htransport : transport zero = zero)
    (hzero : source x = zero) (hnonzero : source (orbit x) ≠ zero) :
    ¬ (∀ z, source (orbit z) = transport (source z)) := by
  intro hinvariant
  exact not_invariant_of_zero_nonzero transport zero zero (source x)
    (source (orbit x)) htransport hzero hnonzero (hinvariant x)

theorem rank_count : 10 - 6 = 4 := by decide
theorem next_lc : 435 % 4 = 3 := by decide

end GUFormalization.D2ClockMetric
