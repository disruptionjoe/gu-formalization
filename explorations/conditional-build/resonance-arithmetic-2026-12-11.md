---
title: Owned resonance pairs have distinct arithmetic automorphs
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS
tier: T3
expected_delta: Classify owned seed-pair automorphs and resonance orbits
actual_delta: ESTABLISHED exact arithmetic for eight catalogued pairs; dynamics relation UNDETERMINED
class_covered: Reviewed real seed pairs of frozen K95 printed kappa12 tensor equation, not action Euler or physical hierarchy
premises:
- lab/process/resonance-arithmetic-preregistration.json
source_bridge:
  status: conditional
  reason: Printed K95 coefficient equation; no SOURCE identification
kill_condition: None; no GU or physical class exclusion
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
---

# General resonance arithmetic, not a universal Fibonacci rule

program_target: LB-CLASS

tier: T3

expected_delta: exact automorph and orbit classification, with covariance and dynamics limits.

actual_delta: ESTABLISHED on the explicit catalog; whole-repository pair exhaustiveness and dynamical correlation UNDETERMINED.

<!-- GU-COMPARATOR-ROUTING -->

Classification: `INTERNAL_STRUCTURAL_ONLY`. Musical and number-field analogies are comparators, not evidence about SOURCE GU; no conventional mechanism is substituted. See [routing method](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: integral frequency-lattice automorphs and kinematic shell orbits
carrier: real covectors in frozen K95 flat coefficient frame LAYER=ambient CHIRALITY=N/A
pairing: inverse ambient metric Gram form ON=frequency_covectors, not physical energy
real_structure: real rational input frequencies; complex amplitudes separate
grading: integer harmonic labels, not generations or particles
action_owner: source-print -- frozen kappa12 low-Phi tensor P,Q; not own-wedge Euler or completed fermion evolution
target: lattice-to-frequency embedding V MAP-TYPE=conditional-construction
```

## Criteria, provenance and coverage

Basis8a076cc22; [preregistration](../../lab/process/resonance-arithmetic-preregistration.json) and forecast committed4bb4454ad before computation. No new numerical input pair was invented. The catalog includes the first Fibonacci pair, CW n=3 and its already-owned boost, CW n=4, three native quadratic John pairs, and the paired single-phase John input. Coefficient task maps are not detectors. Exact code and hashes are in [probe](../../tests/program-focus/resonance_arithmetic_probe.py) and [certificate](../../lab/process/resonance-arithmetic-certificates.json).

Owner revisions:
- `explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md` @ `de793f7d4`
- `explorations/conditional-build/music-geometry-probes-2026-12-03.md` @ `69ef8dae1`
- `explorations/conditional-build/music-geometry-reassessment-2026-12-04.md` @ `f392f135d`
- `explorations/conditional-build/full-john-preservation-2026-12-04.md` @ `82597cfa5`
- `explorations/conditional-build/native-graph-preservation-2026-12-01.md` @ `f2ef79384`
- `explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md` @ `4186f265c`

Coverage search: `rg -l 'Gram|input pair|input pairs|two.phase|two phase'` over conditional-build John, mass-gap, music and CW notes, plus the explicit frequency declarations in native_graph_preservation_probe and cw_fullsystem_domain_probe. Generated Fibonacci lattice pairs are derived from the first lattice, not new seed pairs. The general trace family is handled parametrically below. This is a transparent reviewed-corpus catalog, **not a certificate that every file in the repository has been parsed**. Exhaustiveness outside that corpus is UNDETERMINED; no silent all-repo claim.

## General fact — LITERATURE

For a primitive integral binary form [a,b,c], D=b²−4ac>0 nonsquare, its proper automorphs are **±T^j**, j∈Z. The positive-eigenvalue component (or quotient by ±I), rather than the whole proper group, is infinite cyclic. With the smallest positive integral solution t²−Du²=4,

```
T = [[(t-bu)/2, -cu], [au, (t+bu)/2]],  ε=(t+u sqrt(D))/2.
```

Integrality/parity is required. Normalize the rational Gram form by content first. See Cormac O'Sullivan, *Topographs for binary quadratic forms and class numbers*, §8, Proposition8.1 and Lemma8.3 ([LITERATURE](https://fsw01.bcc.cuny.edu/cormac.osullivan/Research/topographs-revised.pdf)). This is standard arithmetic, not new GU physics. Definite, square-discriminant and rank-one forms require separate treatment.

## Exact per-pair result

The form column is native scale times primitive [a,b,c]. Orbit counts are modulo the **full proper group ±T^Z**, including nonprimitive points; they are shell-frequency counts, not proof that every possible nonlinear vertex is nonzero.

| Owned pair | Native form | D | Fundamental proper automorph / eigenvalue | Resonant orbits |
|---|---|---:|---|---:|
| fibonacci | -36 × [1, -3, 1] | 5 | [[3, -1], [1, 0]]; ε≈2.61803398875 | 2 |
| trace3 | 3 × [1, -14, 1] | 192 | [[14, -1], [1, 0]]; ε≈13.9282032303 | 3 |
| trace3_boost | 3 × [1, -14, 1] | 192 | [[14, -1], [1, 0]]; ε≈13.9282032303 | 3 |
| trace4 | 1 × [3, -70, 3] | 4864 | [[13387577776, -574811055], [574811055, -24680174]]; ε≈13362897602 | 6 |
| john1 | 4 × [9, 17, 9] | -35 | [[-1, 0], [0, -1]]; ε≈-1 | 4 |
| john2 | 4 × [9, 19, 9] | 37 | [[-155, -216], [216, 301]]; ε≈145.993150364 | 9 |
| john3 | 4 × [9, 17, 9] | -35 | [[-1, 0], [0, -1]]; ε≈-1 | 4 |
| john_rank1 | 36(n-l)^2 | rank one | no Pell generator | n-l=±1 |

For Fibonacci our generator is B inverse, hence the same group as the owner. For the two definite John pairs Aut={±I}; there is no expanding Pell unit. The rank-one pair's labels have kernel span(1,1); its physical frequency line has resonances ±p and infinitely many redundant label lifts. Do not apply the nondegenerate theorem to that label kernel.

**CW n=4 verifies the chat arithmetic exactly:** t=13362897602, u=191603685, D=4864. Writing t=2x gives x²−19(8u)²=1. Continued fractions certify the fundamental Z[sqrt19] unit170+39sqrt19; the first four powers have sqrt19 coefficient residues7,4,1,0 modulo8. Thus the first admissible power is the fourth, not just the smallest found in a search. ε≈1.3362897602×10^10 and log ε≈23.3158 (decimal scout); φ² has log≈0.962424. Exact values, not decimal approximations, certify the result.

The owned generic trace pair (ω,p,n),(-ω,-p,n), p²−ω²=n²+3 has native Gram [[3,-(2n²+3)],[-(2n²+3),3]]. For integral n normalize content and use D=16n²(n²+3)/content². This states the algorithm for the owned symbolic family, not new sampled modes. Rational parameters first clear denominators. n=0 is degenerate; square D uses the split/rational case, not the Pell theorem; other hypotheses must be checked before application.

## Complete shell orbits, not a finite-window guess

Native shell values are q=−36/a for a∈{1,12,22,30,36,40,42,−1,…,−12}. If q=sQ with primitive integral Q and native scale s, only integer m=q/s can occur. The certificate lists every such m, including empty solution sets, and all representatives.

Proof of completeness for each indefinite nonsquare form: put x=2an+bl, y=l, K=4am and z=x+y sqrtD. Then x²−Dy²=K. Under ±T^Z choose z>0 and the half-open fundamental interval |K|/ε≤z²<|K|ε. Since y=(z−K/z)/(2sqrtD), every representative satisfies |y|≤sqrt(|K|ε/D)<sqrt(|K|t/D). The probe enumerates that finite bound, exact integer squares and congruence x≡by mod2a, with exact quadratic-surd comparisons. This proves finite orbit completeness even for the huge CW unit. Definite forms instead satisfy x²+|D|y²=4am and have a direct finite bound. A separate [-12,12] label-box check confirms membership in the listed orbits; that check is a control, not the completeness argument.

CW n=4 has two proper orbits on q=3 and four on q=12; all its other native shell-value sets are empty. Representatives on q=3: (0,-1),(1,0). On q=12: (-427,-9945),(0,-2),(2,0),(9945,427). Fibonacci has one orbit each on Q=±1. Full tables for the remaining pairs are machine-readable in the certificate.

## Ambient covariance and fixed-clock admission

For every nondegenerate catalogued Gram G=V^T η V, the exact extension

```
S=I+V(T-I)G^-1 V^T η
```

satisfies S^TηS=η, SV=VT and detS=1. The positive hyperbolic generator on the indefinite two-plane is connected to identity; the definite -I is a plane rotation. Reuse the existing tensor covariance of frozen printed P,Q, transporting amplitudes too: these are **equation-level Lorentz covariances in that same frozen tensor construction**, not only formal lattice symmetries. They are not symmetries of a fixed prescribed polarization, completed lower fermion operator, state, action-owned Euler system or observer readout without further bridges.

The fixed-clock CW condition must then be intersected with each orbit: for v=±T^j v0 require (ω_row·v)²+s m>36. The certificate retains each pair's exact clock row. This inequality, rather than invariance, is the truncation rule. For the first lattice the earlier owner proves every resonant point passes. For the trace family ω=ω0(n-l), so the condition is ω0²(n-l)²+q>36. The n=3 pair has the same arithmetic after its owned boost but a different ω0 (2 versus26/3), demonstrating the distinction: seed q=3 has r²=7 before and703/9 after, failing then passing CW. The resonant point (1,1), q=-36, fails in both frames. No boost-invariant admitted domain is inferred.

## Consequences and closeout

| Question | Outcome at scope |
|---|---|
| Automorphs and shell orbits of the explicit catalog | ESTABLISHED |
| A universal Fibonacci index map | RULED OUT in the already-tested owned pairs; replacement is pair-specific binary-form arithmetic |
| Correlation of unit spacing with feedback, mean sources or secular growth | UNDETERMINED: no matched evolution/polarization/amplitude/readout comparison across these arithmetic orbits |
| NI8 dimensionless large number | ESTABLISHED arithmetic unit of the chosen CW input lattice; physical hierarchy UNDETERMINED |
| MG4/NI8 physical selection, MG1/MG5 gauge claims | UNDETERMINED; not promoted |

A physical hierarchy would need an owned, input-independent selection mechanism and a map from this unit to a dimensionless physical observable, preserved by admitted dynamics. Neither follows from Pell arithmetic. Log ε measures orbit spacing in an embedding, not a probability density or growth rate. Different input pairs cannot establish a causal correlation.

Plain-English closeout: the Fibonacci pattern is one case of a standard arithmetic mechanism, and the CW pair really does have an enormously larger fundamental step. Other owned John pairs have no expanding arithmetic step at all. This gives exact input-specific structure, not a physical hierarchy or explanation of instability. The single most informative next test would compare transported nonlinear vertices on one fixed arithmetic orbit, with the same normalization and readout; it is not started or reprioritized here.

Forecast outcome ESTABLISHED for the catalog target, Brier0.125; corpus-wide completeness and dynamics remain explicitly UNDETERMINED. Regular333→334/LB205→206; no bet, packet cap, SOURCE status, grade, ledger verdict, priority or physical-choice change. MG2 controls unchanged; MG1/MG5 remain gated on proved boundary-compatible generators.

## Documentary annotation — shared sqrt(5), not an icosahedral selection (2026-12-12)

**Adapt Item 2** of Joe's Poincare-sphere consider note: the existing §1 of [resonant-lattice](bet-mass-gap-resonant-lattice-2026-12-03.md) and §3 of [resonant-feedback](bet-mass-gap-resonant-feedback-2026-12-03.md) already settle the arithmetic provenance; no new calculation. **ESTABLISHED:** the chosen triad satisfies `q(p)=q(m)=-36`, `q(p+m)=36`, forcing `p.m=54` and the primitive form `[1,-3,1]`, discriminant5. Thus sqrt(5) is structural for that shell-triad type, not an accidental decimal match or a universal invariant of K95. Its Pell automorph is an infinite-order hyperbolic boost, not an order-five spatial rotation. The existing catalog instead has D=192 (trace3 and its boost), 4864 (trace4), -35 (john1/3), 37 (john2), and a degenerate rank-one pair. **UNDETERMINED:** an icosahedral/five-fold selection mechanism; none is supplied by these reviewed input owners, and a shared number field is not such a bridge. The proposed icosahedral association remains a comparator coincidence at this scope, with no hierarchy, flavor-symmetry, physical or SOURCE claim and no new run/forecast credit.


## 2026-12-12 documentary annotation: modular geodesic interpretation

**Adapt:** retain the exact geometric interpretation of the existing hyperbolic automorphs; do not infer new dynamics. Basis `17d1d2da00db`, Joe's direct-chat Go. This is a LITERATURE comparator annotation, not a new scientific run or claim promotion.

For a hyperbolic T in SL(2,Z), acting on the upper half-plane of curvature −1, its translation length is

    ell(T) = 2 arcosh(|tr T|/2) = 2 log epsilon,

where epsilon>1 is its expanding eigenvalue magnitude. The axis projects to a closed geodesic of the modular orbifold H²/PSL(2,Z); a power traverses the corresponding primitive geodesic repeatedly. **LITERATURE:** [trace–length theorem and modular-group specialization, §2](https://pranav.ksom.res.in/notes/teichmuller/1-04-trace-length). This is established mathematics, not a novelty claim.

**ESTABLISHED (mathematical comparator):** the owned golden matrix B=[[0,1],[-1,3]], or its inverse used in the catalog, has trace3 and epsilon=phi². Thus ell=4 log(phi), approximately1.92485, twice the boost rapidity. Integral hyperbolic traces have absolute value at least3, so it realizes the shortest positive closed-geodesic translation length in this orbifold. This is not a claim about a shortest arbitrary loop, cusp paths, or an observed GU spacetime.

The same interpretation applies to the catalog's indefinite nonsquare pairs: golden, trace3/trace3_boost, trace4 and john2. It does not apply to the definite john1/john3 pair or the degenerate rank-one pair. Longer lengths simply restate larger logarithmic eigenvalue spacing; they are not probability densities or a demonstrated feedback law. Existing ambient-covariance and fixed-clock support qualifications above remain in force. **UNDETERMINED:** a link to native dynamics beyond the owned eigenvalues; this annotation supplies none. No additional Markov-spectrum, generation or hierarchy claim is made. The informative next test would need matched, owned dynamical data across these pairs; no new test is dispatched here.
