---
title: Leading D2 background excites six algebraic kernel directions from the metric source
status: exploration
doc_type: structural-result
created: '2026-12-17'
basis_revision: 1d8decf3b633c1f80f0f1aa94c7d2d44c2b8eed1
program_target: LB-CLASS
tier: T2
expected_delta: Decide leading-background multiplication preservation of the declared source span.
actual_delta: RULED OUT preservation on both fixed native charts; leakage lies entirely in six normal-kernel directions and projected source span is preserved at this order.
class_covered: D2 own-wedge zero-matter germ at constant base eta, fibre y=diag(-2,3,5,7), normals e0 and e1; coefficient of h in background multiplication only.
premises:
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/d2-source-resolvent-2026-12-17.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Actual native local coefficient with fixed reference, not full coupled evolution or SOURCE system.
kill_condition: Exact output outside V rejects V1-invariance on the declared span, not physical admissibility or a packet.
missing_object: Transported source/kernel reduction with actual higher background coefficients and coupled domain.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The small source sector couples first to algebraic kernel components

**RULED OUT in the declared class:** the actual leading background multiplication preserves the unextended source-generated span V. For both fixed native base normals, dim V=12 while dim(V+V1 V)=18.

**ESTABLISHED at this coefficient and these points:** the six additional directions are longitudinal connection one-form components, in ker P_n. With Q_n the already-owned image projector, Q_n V1 maps V back into V: it multiplies the even source by -82 and its odd principal response by -204. Projection alone therefore hides a nonzero algebraic response.

**UNDETERMINED:** an invariant source reduction for the full covariant D2 operator, its finite-coupling poles, physical modes, stability and positivity. The result does not invalidate the earlier principal-plus-mass diagnostic within its stated scope.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `INTERNAL_STRUCTURAL_ONLY`. Held K95; K77 existing control unused. No scientific matrix-cell/intersection, SOURCE, grade, ledger verdict, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: leading background preservation test; actual_delta: RULED OUT unextended V1 closure with exact kernel leakage. observer_readout_premise: not applicable to this local coefficient test.

```gu-typed-objects
result: leading D2 background multiplication on a native source span
carrier: real connection one-form coefficients and basic metric amplitudes LAYER=ambient CHIRALITY=N/A
pairing: native indefinite Hodge and scalar Clifford trace ON=local-connection-coefficients
real_structure: primary-minus real connection, faithfully complexified for sparse algebra; no extra i inserted
grading: Clifford even/odd source components, not physical chirality
action_owner: repository-construction -- same D2 own-wedge action and zero-matter germ
target: background multiplication preservation test MAP-TYPE=intertwiner
```

## 1. Selection and registered scope

Ordinary B406/LB-CLASS follows the [source-resolvent owner](d2-source-resolvent-2026-12-17.md) and the [Hawking–Page assessment](../../lab/process/hawking-page-assessment-2026-12-17.md). The paper supplied no native coefficient. The native lower-row formula and the own-wedge germ make this test ready; a full finite-coupling inverse remains unavailable. Existing class-level hosting alternatives still require their named bridges; this is a bounded bridge precursor, not a class-C decision.

[Preregistration](../../lab/process/d2-source-leakage-preregistration-2026-12-17.json) was published as14658f54b before computation. E/R/U=.35/.50/.15, verification-informed after reading the owners, predicts whether V1 preserves both fixed spans. The result is R, Brier .395. No global physical probability is assigned. The kernel location and projected multipliers below are exact diagnostic by-products, not retrospectively forecast.

The base reference is constant eta=diag(-1,1,1,1). Use the actual fibre point y=diag(-2,3,5,7) and separately n=dx0 and n=dx1. All ten symmetric basic metric amplitudes p are included. The perturbation remains basic on X; no arbitrary ambient metric field is added. The section y=eta is a zero-source control only. These fibre points are evaluations of the same homogeneous geometry, not additional action candidates or selected physical backgrounds.

## 2. Authenticate the first actual background coefficient

The [own-wedge germ](wedge-shiab-dynamics-2026-11-27.md) has Tstar=h T1+O(h²), h=1/kappa, with T1=-J=Einstein. Its leading coefficient agrees with the Riemann response authenticated in [homogeneous geometry section C1](source-action-homogeneous-analytic-vacuum-2026-11-25.md); higher W2 coefficients are not imported.

In a frame with four base legs, three diagonal traceless fibre legs4–6, trace leg7 and six off-diagonal fibre legs8–13,

    (T1)_a=t_a gamma_a,
    t_a=21/4 on base and trace; t_a=15/4 on traceless fibre.

The trace is canonical; the split into a normal and its complement is computational. In each case the first base vector is y^-1 n, completed by exact rational orthogonalization. Thus the covector's frame component r need not be1 and m0 need not be±1. The Clifford relation is gamma_a gamma_b+gamma_b gamma_a=2m_a delta_ab.

The actual lower multiplication from [kernel-lower equation3](d2-kernel-lower-2026-12-16.md) gives

    V_Tstar(t)=h V1(t)+O(h²),
    V1(t)=-(2/3) W^-1 [Theta(T1 t+t T1)
                          +(T1 t+t T1)Theta-t Theta T1-T1 Theta t].

Products are ordered matrix wedges. The compatible covariant derivative, moving projectors and tangential derivatives are distinct terms in the actual operator; this calculation does not set them to zero. In particular a failure of V1-invariance is not by itself a proof that no transported or deformed invariant bundle exists.

## 3. Exact span calculation and short witness

Construct b(p)=Q_n b2(p) from the owned primitive metric response, and form V=span{b(p),P_n b(p)}. The sparse exterior/Clifford product evaluates the entire V1 output before any projection. The inverse Hodge map is authenticated against the independently owned P_n formula for every source amplitude. Exact rational row reduction then compares V with V+V1V.

| Normal in base coordinates | rank b | dim V | dim(V+V1V) | kernel leakage rank | dim(V+Q_n V1V) |
|---|---:|---:|---:|---:|---:|
| dx0, timelike |6|12|18|6|12|
| dx1, spacelike |6|12|18|6|12|

For a particularly short witness take n=dx0 and p_11=1, all other p entries0. In the adapted frame m0=-1/2, m1=3, m8=-4/3. The only source components are

    b_1=-(1/16) gamma_0 gamma_8,
    b_8=(1/36) gamma_0 gamma_1.

The exact output is

    (V1 b)_0=(1/16) gamma_1 gamma_8,
    (V1 b)_1=(41/8) gamma_0 gamma_8,
    (V1 b)_8=-(41/18) gamma_0 gamma_1.

Every element of V has zero one-form component0. The linear functional extracting component(0,gamma_1 gamma_8) annihilates all V but returns1/16 on V1b. This proves non-membership without a floating tolerance or rank heuristic. The spacelike control has the analogous witness1/24; the certificate records both complete sparse outputs and annihilators.

All six even nonzero source columns leak. Their transverse parts equal -82b. The odd columns satisfy V1(P_n b)=-204 P_n b with no extra output. Every leaked vector lies in the longitudinal slot, which P_n annihilates. Thus Q_n V1 b=-82b and Q_n V1(P_n b)=-204P_n b for every p in each fixed chart. These are exact finite-span statements, not universal geometry identities inferred from two normals.

The native source vanishes at y=eta. Its trivially invariant zero space is not evidence against the off-section witness. Likewise the source eigenpair theorem P_n²b=4q b remains correct: V1, not P_n, supplies the new coupling.

## 4. What algebraic elimination does and does not repair

The [kernel-lower owner](d2-kernel-lower-2026-12-16.md) already supplies

    C_h q_kernel = Pi f-Pi M[p]
                   -Pi sum_i P^i nabla_i r-Pi V_Tstar r,
    C_h=kappa I+G_n+Pi V_Tstar Pi.

For the contribution of the newly computed multiplication alone, Pi V_Tstar r=h Pi V1 r+O(h²), while C_h^-1=h I+O(h²) locally. It contributes

    q_kernel = -h² Pi V1 r+O(h³)

to that substitution. Other forcing and transport terms remain and may enter earlier. This order statement concerns only the displayed summand, not the full kernel solution. Deleting the leaked component instead of solving its row would lose this determined response.

The projected diagonal corrections do **not** establish the replacement pencil obtained by shifting the two masses to kappa-82h and kappa-204h. Such a pencil would omit kernel return, transport, actual higher coefficients and metric coupling. No corrected pole location or fixed kappa12 spectral conclusion is claimed. Dim18 is a necessary first enlargement for closure under V1, not a proved closed18-dimensional system or a physical degree count.

## 5. Acceptance and next step

[Probe](../../tests/program-focus/d2_source_leakage_probe.py), [certificate](../../lab/process/d2-source-leakage-certificates.json), [T2 specialist review](../../lab/process/hostile-reviews/2026-12-17-d2-source-leakage-review.md). The exact output is reproducible from the full ordered cubic derivative and rational native source; all ten amplitudes in both charts are tested. The noncommutative derivative control detects deletion of the middle terms. No new action, norm, state, density or boundary realization is supplied.

Next native discriminator: insert this source-to-kernel map into the already-owned algebraic substitution and test its return to the source/complement, retaining projector transport and stating which h order is actually controlled. The current result locates the extra directions; it does not justify an arbitrary large-matrix census. Before the next ordinary B continuation, LC407 is due under the existing rule. Full coupled inverse/domain and physical tilt/trace typing remain UNDETERMINED.

Plain English: the actual background sends some metric-driven response into six connection components that the simple inverse left out. Those components have equations we already know how to solve locally. The useful next step is their feedback, not treating the original small inverse as the full answer. No physical instability, gauge classification or SOURCE conclusion follows.

Acceptance: 51 exact checks plus48 inherited projector checks; full deterministic replay passes. T2 specialist accepted after explicit actual-projector, full odd-output and dependency-hash checks. Counter406->407, LB260->261; discovery bets unchanged. No matrix cell/intersection or shrinkage estimate changed.

Native process, forecast, frontmatter, comparator routing, hygiene and link gates pass. Typed-carrier audit retains exactly81 historical defects with no additions; it is not globally clean. The carrier declaration was clarified as connection coefficients after the automated checker mistook End(S) for a spinor-state carrier. No Lean certification is claimed for this T2 coefficient result.
