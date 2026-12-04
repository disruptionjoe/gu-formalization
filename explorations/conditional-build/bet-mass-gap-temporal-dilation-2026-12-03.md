---
title: Temporal-frequency dilation of the owned two-input lattice
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-MASS-GAP
tier: T2
expected_delta: Test active temporal-frequency scaling of two owned seed resonance shells at fixed
  printed equation.
actual_delta: Only unit positive time-frequency scaling preserves both owned input shells, even allowing
  every owned nonzero spectral branch.
class_covered: Frozen K95 low-Phi printed connection operator at kappa12; exact19 nonzero squared-symbol
  branches and zero Jordan sector; two selected lattice inputs, fixed spatial covectors and metric.
premises:
- explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md
- explorations/conditional-build/bet-mass-gap-resonant-feedback-2026-12-03.md
source_bridge:
  status: conditional
  reason: Frozen printed leading coefficient diagnostic; no own-wedge phase-space or physical mass/energy
    transfer.
kill_condition: A nonunit positive temporal scaling retaining both inputs on any owned shell defeats
  this exclusion.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counters/evidence only; no scientific cell, source, ledger, pillar or adopted
  physical choice.
---

# Temporal-frequency dilation of the owned two-input lattice

program_target: BET-MASS-GAP
tier: T2
expected_delta: Test active temporal-frequency scaling of two owned seed resonance shells at fixed printed equation.
actual_delta: Only unit positive time-frequency scaling preserves both owned input shells, even allowing every owned nonzero spectral branch.

```gu-typed-objects
result: two-input temporal-frequency resonance scaling
carrier: frozen printed connection polarizations on two lattice covectors LAYER=ambient BRIDGE=frozen-printed-symbol CHIRALITY=N/A
pairing: Lorentzian covector quadratic form, not physical energy ON=frequency_covectors
real_structure: real coefficient symbol with declared Fourier convention
grading: connection form degree and spectral branch, not particles
action_owner: repository-construction -- frozen realization of printed equation; no own-wedge transfer
target: common resonance-shell preservation MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING.** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). Standard symplectic/Noether/FP machinery is a comparator until the native map and domain are supplied. No single global positive observer or unchanged positive full-carrier readout is assumed. Property layer: frozen printed frequency/symbol resonance, not physical phase space. This result does not identify those with coefficient F/M/J maps.


**RULED OUT in class:** a nontrivial common positive rescaling of the two temporal frequencies alone, with spatial frequencies, metric and kappa=12 fixed, preserving the frozen linear resonance set. This is not a natural lift, a quotient test or a mass-gap verdict.

Owned inputs p=(27/2,21/2,6), m=(-9,-3,-6) in coordinates(0,4,5) both have q=-36. Set k0 -> lambda k0, lambda>0; q_p=585/4−729 lambda²/4 and q_m=45−81 lambda². The complete owned nonzero squared-symbol branch list is A={1,12,22,30,36,40,42,−1,−2,...,−12}. The scalar12 equation requires q=−36/a on branch a; the zero symbol branch has Jordan length at most2, and (12I+N) has inverse I/12−N/144 there.

For each of the361 pairs (a,b), solve

    lambda²=(585/4+36/a)/(729/4)=(45+36/b)/81.

The only positive common solution is (a,b,lambda²)=(1,1,1). An independent reduction gives b=9a/(5a+4). Positive a>1 puts b strictly between1 and2; negative a in [−12,−1] puts b in [27/14,9], none in A. Only a=1 gives b=1. Enumeration is exact rational arithmetic, not a near-resonance threshold. Since preserving the whole selected lattice requires preserving its two inputs, this is a necessary-condition exclusion for that active scaling. It does not exclude simultaneous geometric coordinate/fibre/field transport, altered kappa, or other input pairs. No changed amplitude norm, gauge classification or physical energy follows.

Stage `lc`: four exact controls including the exhaustive pair comparison. One specialist review; T2, no LC-to-SOURCE absorption. Attempt count for resonance4 at registration (historical coverage lower bound). Operational Brier .035. Counter243->244; MASS-GAP15->16,8 runs remaining. Next: dilation packet wave1, not another fixed-frequency rescaling census.


## Reproduction and claim ceiling

Use `python tests/program-focus/dilation_status_probe.py STAGE --write` with the stage named below. [Certificate](../../lab/process/dilation-status-certificates.json), [forecast](../../lab/process/scientific-forecasts.json), [packet](../../lab/process/work-packets/dilation-status-2026-12-03.md). Exact controls verify only their named algebra; they do not evaluate the complete native Omega/chi chain, functional boundary phase space or physical charge. Limited [Lean algebra](../../Lean/GUFormalization/DilationStatus.lean) is not a formalization of covariant phase space. [Internal review](../../lab/process/hostile-reviews/2026-12-03-dilation-status-review.md) states the accepted scope. Forecasts were frozen in df3ced98e before these calculations. No physical choices adopted.
