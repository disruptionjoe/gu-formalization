---
title: 'Analytic shielding pays a whole-branch cost'
status: exploration
doc_type: conditional_structural_result
created: '2026-11-28'
program_target: BET-MASS-GAP
tier: T1
expected_delta: Decide whether analytic constraints can hide only the low-mass end of the actual A1 continuum while retaining its observable higher-mass states
actual_delta: Analytic packet-complete shielding is all-or-nothing on the A1 continuum; whole-branch deletion can give a linear modal gap, but an unchanged scalar selector retaining the owned trace pair fails quadratic closure
class_covered: Connected frozen K95 A1 common-CW shell, finite analytic Fourier-local constraints and readout, modal L2 with measure equivalent to Lebesgue and localized kernel-section packet admission; separate constant-coefficient scalar-selector closure test on the same printed system
premises:
- explorations/conditional-build/bet-mass-gap-observed-threshold-2026-11-28.md -- actual A1 observation and packets
- explorations/conditional-build/bet-mass-gap-cw-symmetry-domain-2026-11-27.md -- full modal factors and actual opposed trace force
- explorations/conditional-build/k1136-polynomial-constraint-symbol-dense-open-vanishing-2026-10-05.md -- analytic identity theorem reuse
- lab/sources/source-claim-register.yaml -- source custody
source_bridge:
  status: conditional
  reason: The printed template does not select the low-Phi K95 realization, analytic physical constraints/readout, packet-complete state space or positive physical spectral measure
kill_condition: Low-band invisibility plus observable A1 continuum contradicts the declared analytic packet-complete class; unchanged scalar filters with p(kappa²/48)=0 and p(0)!=0 fail C2 closure if the owned trace packets are admitted; neither kills GU or the bet
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: 'INTERNAL_TARGET: analytic partial A1 shielding and unchanged scalar full-field selection'
canon_verdict_change: none
matrix_or_ledger_effect: Nonabsorbed lane-C evidence only; scientific matrix and ledger verdicts unchanged
---

# Keep an observable light branch, or remove its whole continuum

program_target: BET-MASS-GAP
tier: T1
expected_delta: Classify analytic shielding and calibrate whole-branch deletion.
actual_delta: Whole-A1 continuum cost; a linear gapped selector survives, while its unchanged nonlinear full-field use fails.

**ESTABLISHED:** for the declared analytic, Fourier-local, packet-complete class, retaining any nonzero ordinary-L2 observable A1 state entails observable support at arbitrarily small positive modal mass. Hiding an open low-mass interval hides the entire A1 continuum almost everywhere. Rank-drop exceptions do not carry ordinary modal L2 states.

**ESTABLISHED countercontrol:** local equations can remove the whole light branch and retain heavier branches with a positive auxiliary modal gap. Thus a general claim that local constraints cannot produce a gap would be false.

**RULED OUT:** partial continuum shielding within the stated analytic class; separately, unchanged scalar full-field filters with the stated trace-pair premises. **NOT MODELED / UNDETERMINED:** a source-selected physical quotient, particle poles, positive residues, interacting quantum gap and a nonlinear completion of the linear selector. GU remains INCOMPLETE.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact borders a conventional spectral comparator. Ordinary mode mass, coefficient L2 and scalar branch filters are not the source's physical quantum gauge sector. Read `lab/methods/source-native-comparator-routing.md`; source Higgs/VEV, vector-mass, chirality and observation constructions require their own typed bridges.

```gu-typed-objects
result: analytic A1 continuum shielding dichotomy and scalar-selector closure criterion
carrier: selected frozen T*Y tensor End_C(S128), A1 subbundle and full printed modal branches LAYER=ambient+observed BRIDGE=held-frozen-section-contraction CHIRALITY=N/A
pairing: ordinary modal L2 with measure equivalent to Lebesgue, not physical energy ON=declared_frozen_modal_carrier
real_structure: K95 primary-minus paired real quadratures; K77 and optional Sp not transferred
grading: A1 spectral factor and Clifford degree, not physical family chirality
action_owner: source-print -- selected low-Phi endpoint realization, not W2 or wedge Euler action
target: admissible states and contraction readout MAP-TYPE=restriction
```

## 1. Custody, reuse and advance outcomes

Basis `bac8358984721688efe2de256157c1b9e3ceac68`. Counter155 is mandatory LC. MASS-GAP has8/24 used, other bets9/24; remaining budgets are derived from these counters. T1 is used for the scoped class exclusions, without a bet-wide kill or B/ledger absorption.

SC-ACT-02, draft p45 eq9.8, supplies the endpoint template; SC-ACT-06 p65 item x concerns reduced Euclidean ellipticity. SC-META-52 TOE01:17:10 acknowledges the ultrahyperbolic debt; SC-META-53 TOE01:22:30 is UNCERTAIN on compact shielding. None supplies the physical state/quotient/norm used here. Geometer T02/T04/T07/T09/T11/T12/T13/T15/T16 apply. Observation is contraction, not an arbitrary KK projection; a compact coefficient is not an interacting compact gauge sector.

K1136 already proves that an analytic matrix vanishing on an open set vanishes identically. The new question is different: the **readout on a varying constraint kernel**, including rank jumps. The actual A1 light mode, compact coefficient, curl, off-shell primitive detector and packet construction are reused from the observed-threshold result. All19 factors and the actual trace-pair force are reused from the CW-core result. No full symbol census or new native vertex is claimed.

Outcomes fixed before execution: a generic visible kernel gives low-mass packets; generic invisibility removes the continuum; exceptional-shell states change the measure/domain. Whole-branch deletion must be retained as a possible linear gap mechanism. Its nonlinear closure is a distinct test. The strongest eligible alternative is an actual source-selected physical quotient/current map, which is still missing. One bounded wave; no adopted action, coupling, reference or state rule.

## 2. The analytic shell and exact admission premises

Fix kappa>0. With n=(n_plus,n_minus) in R6+R4, put

    N=|n_plus|²-|n_minus|²,
    M={ (p,n): N>kappa²/4 },
    omega=sqrt(|p|²+N-kappa²/4),  mu=N-kappa²/4.

M is a connected13-dimensional real-analytic manifold: n_plus has radius greater than sqrt(kappa²/4+|n_minus|²) and direction in connected S5. Every `0<mu<epsilon` is nonempty open. `mu` is the auxiliary four-dimensional mass squared; omega stays positive. At fixed p!=0, mu→0 is not a temporal zero-frequency/Jordan threshold.

The owned A1 bundle E over M is analytic. In the physical covector convention q(xi)=kappa²/4, the transverse projector is

    h_xi(alpha)=alpha-<alpha,xi>xi/q(xi).

The image of `(kappa-P(i xi)) beta(h_xi^wedge2 eta)` supplies analytic local frames; redundant constant two-form seeds can avoid choosing a global frame. Nonzero kappa and its grade-one component ensure injection on the transverse two-form family. Bundle rank78 is reused, not recounted.

Let A:E→F be any finite analytic constraint map and R:E→G any finite analytic readout before section integration. Both may have rank jumps. Constraints must be Fourier-local in this frozen model: translation-invariant finite-order differential constraints are included, as are supplied analytic multipliers. Variable-coefficient equations, nonlinear constraints and frequency-coupled conditions are not silently included.

The admissible linear state class includes every compactly supported smooth local section of ker A, with its reality-compatible conjugate on the negative-frequency branch. An imposed global restriction on those packets changes this premise. The reference modal measure has a smooth strictly positive density, or an equivalent locally finite positive density, relative to Lebesgue measure. Exceptional surface measures and distributional amplitudes are different carriers. The actual section is the held constant section; a curved section's zero first jet supplies only a pointwise control.

## 3. Generic-rank dichotomy, including rank jumps

Write B=(A,R), r=max rank A and s=max rank B. Clearly s>=r. Outside a proper analytic null set, both ranks attain their maxima. In local frames this follows from nonzero maximal minors. Their exceptional zero sets have measure zero by the standard real-analytic zero-set theorem; see [Mityagin, Proposition0](https://arxiv.org/abs/1512.07276). Analytic continuation of the exterior-power bundle maps makes this statement independent of frames and propagates it across connected M. This is standard analytic geometry applied to the owned carrier, not a world-novel theorem.

At every point, finite-dimensional linear algebra gives

    R(ker A)=0  iff  rank B=rank A.                    (1)

**Case s=r.** At every rank-r point of A, equation(1) holds. Thus R kills ker A almost everywhere. Every admissible ordinary-L2 section is invisible before integration and therefore after the section contraction. Exceptional rank drops may have visible vectors but support no nonzero ordinary-L2 amplitude.

**Case s>r.** Every nonempty open U meets the common maximum-rank stratum. Near one such point, analytic row reduction gives a smooth local section w of ker A with Rw!=0. A compact smooth bump times w remains admitted. Hence every open U contains a visible packet. In particular, every low-mass band does.

Equivalently, if all admitted low-band packets are invisible, then s=r and the entire A1 L2 continuum is invisible. Conversely, any nonzero observed A1 L2 state implies s>r and hence arbitrarily light observable packets. This is not a quantitative lower bound on their normalized amplitude, nor a physical spectral-gap theorem.

A useful direct minor proof: invisibility on open U implies all (r+1)-minors of B vanish on U; analytic continuation makes them vanish globally. Do not analytically continue one arbitrarily chosen kernel vector across a rank jump. That invalid shortcut is caught by the scalar example A=mu-m0²,R=1: generic kernel zero, but a visible exceptional vector at mu=m0².

## 4. Actual observation and quotient scope

The pointwise criterion must survive normal integration. The map

    f:M→R4, (p,n)↦(omega(p,n),p)

is a submersion because dN!=0 when N>kappa²/4. Near a visible point, choose a scalar component and phase of Rw with positive real part, then a nonnegative compact bump. Coarea gives a nonzero observed Fourier density on a small f-image patch. Its support has `omega²-|p|²=mu` in the chosen band. Reality-paired branches do not cancel the separated positive-frequency contribution. This is the inherited packet/coarea mechanism applied to the new constrained kernel.

It establishes existence of smooth packets, not a bounded global L2 trace on arbitrary states. No isolated particle pole or positive physical residue follows. If a gauge map J lands in ker A and RJ=0, the same conclusion applies to the descended readout; this alone does not establish BRST cohomology, positive norm or current descent. Finite auxiliary fields do not evade the argument if the enlarged matrices remain analytic and packet-complete. Retain them before a Schur elimination so a denominator pole is not misclassified as a physical threshold.

## 5. Whole-branch deletion is a real linear survivor

The complete inherited factors are

    a in {1,12,22,30,36,40,42,-1,...,-12},
    q_a=-kappa²/(4a),  M_a²=N+kappa²/(4a).

Here q_a is the **physical covector** square. For differential covector i xi its square has the opposite sign. Define the real constant-coefficient scalar operator Q with Fourier symbol q(xi), i.e. Q=-Box in the held convention. The degree18 polynomial

    chi(q)=product_(a!=-1) (q-q_a)/(q_-1-q_a)          (2)

is1 on a=-1 and0 on every other shell. The extra equation `chi(Q)T=0` therefore deletes the whole a=-1 branch while retaining the other18 homogeneous branches. It is order36, not an adopted physical law. On the unchanged core N>kappa²/4 their auxiliary modal mass squared has infimum

    kappa²/8, attained as an infimum by a=-2.         (3)

An even cheaper control is `(Q-kappa²/48)T=0`, selecting only the existing a=-12 shell. Its modal infimum is11kappa²/48. Both calibrate against an overbroad no-gap claim. A genuine local equation can also select a lower-dimensional normal mass shell; its physical Hilbert measure would then be new, not the old ambient Lebesgue-L2 measure.

The source has not selected these equations, and modal mass is not the quantum mass-gap observable. Removing the observed A1 continuum also requires explaining the previously owned primitive current's descent on actual admitted matter states; its independent off-shell detector does not itself prove those states physical.

## 6. Interaction test: a linear selector is not a nonlinear rule

There is a stronger same-source check available without a new vertex calculation. Let p be any real scalar polynomial satisfying

    p(kappa²/48)=0,  p(0)!=0.                        (4)

Suppose the unchanged **full-field** equation p(Q)T=0 is imposed together with the selected printed nonlinear equation, and a C2 solution family admits the owned real a=-12 trace packet as a first variation. At second order the printed equation requires

    L W=-F,  p(Q)W=0.

The scalar constant-coefficient filter commutes with L, so necessarily

    p(Q)F=0.                                        (5)

The owned kappa12 fixture has physical q=3, normal N=7396/169>36, and opposed momenta `(83/13)tau+(86/13)e4` and its negative. Its actual polarized force at summed momentum0 is

    F=69696 O+82368 L_long,
    receiver_(theta1 gamma1)(F)=69696,
    L(0)=12 I.                                      (6)

For arbitrary kappa>0, put lambda=kappa/12. Scale the physical covectors and field amplitudes by lambda: xi_kappa=lambda xi_12, v_kappa=lambda v_12. The frozen first-order-plus-kappa linear equation scales by lambda² and its quadratic force obeys F_kappa=lambda² F_12. O and L_long are unchanged, V scales by lambda. Thus q_trace=kappa²/48, the strict core margin scales by lambda², and the force stays nonzero. This is homogeneity of the same owned equation, not a new vertex replay.

Thus characters violate(5) by p(0)!=0. Their forced particular is W_kappa=-F_kappa/kappa; at kappa=12 this is W=-F/12. It is regular and nonzero. This is a forced off-shell response, not a new homogeneous massless particle.

For ordinary initial L2 packets, use small compact Fourier neighborhoods of the opposed inputs, with coherent nonnegative amplitudes. The mixed output lies near zero spacetime frequency where p(q) remains nonzero with fixed sign; same-sign outputs near ±2xi are separated. The force receiver stays nonzero with a fixed real phase by continuity. Shrinking the supports gives a nonzero p(Q)F in the isolated mixed output. This argument does **not** assume a submersion at the exactly opposed sum, which is degenerate. Compact spectral localization and the nonzero weighted receiver suffice. Consequently no such unchanged filter admits the stipulated C2 family.

Both controls in §5 satisfy(4):

    chi(0)=product_(a!=-1) 1/(a+1)!=0,
    (q-kappa²/48)|q=0=-kappa²/48!=0.

**Survivor:** a nonlinear constraint can bend at second order and admit the required slaved off-shell W. Failure of the unchanged filter neither rules out that completion nor destroys its possible propagating gap. Other input domains, filters with p(0)=0, matrix-valued constraints and changed equations require their own tests. A filter with p(0)=0 passes only this necessary check, not all interactions. The prior strict-core support theorem is reused; this new scalar-filter class does not assume strict support of the full field.

## 7. Calibrations, choices and what this changes

Exact controls cover joint-rank visibility, rotating kernels, rank-drop exceptional vectors, redundant constraints, finite auxiliaries, whole-branch selectors, all19 mass shifts, nonanalytic and disconnected escapes, and the inherited-force scalar multiplier. A smooth flat cutoff and a disconnected domain can hide a low band while retaining higher states; both violate stated premises. An exceptional-shell delta is permitted on its own measure. These are controls, not adopted GU* mechanisms.

No new action or physical choice family is added. Historical10/4/net6/0 remains its original grouping. The result is STRUCTURAL over the declared analytic carrier/readout class, BUILD-CONDITIONAL in its native realization and state admission. Weakest bridge: source-selected physical state, readout/current, positive quotient and nonlinear closure. Source-necessary exclusion: false. Class-C representativeness: not established.

This lane-C result stays nonabsorbed discovery evidence in the progress map. Matrix scientific cells/intersections, physics ledger and pillar verdicts do not change. Counter155→156, MASS-GAP8→9; bet remains active. Next ordinary B selection uses current packets and shared prerequisites. Future mass-gap work needs an actual source-constrained nonlinear state/quotient or changed spectral carrier; do not rerun unconstrained A1 readout or try another analytic partial-band filter under identical premises.

## 8. Verification boundary

The exact probe verifies finite controls, not analytic continuation by sampling. Frozen inherited dependency hashes and their applicable content are checked separately by review. The known analytic identity/zero-set theorem and the written bundle/coarea proof carry the whole-class statement. Finite Lean cores cover factor-through invisibility, kernel, mass-bound and closure algebra; the analytic theorem and physical transfer are not fully formalized. Root serializes replay and Lean; two independent noncontributing specialists plus hostile review inspect the frozen report, evidence and dependencies. Counts and receipts live in `lab/process/bet-mass-gap-analytic-shielding.json`.
