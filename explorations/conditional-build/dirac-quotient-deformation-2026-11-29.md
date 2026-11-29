---
title: A resonant obstruction to deforming the native Dirac quotient
status: exploration
doc_type: structural-result
created: '2026-11-29'
program_target: LB-CLASS
tier: T1
expected_delta: Decide the first-order deformation of the horizontal Dirac quotient under a constant normal interaction, then characterize its control and history boundaries.
actual_delta: A native resonant witness excludes every differentiable stationary deformation of the seed Dirac quotient for C4(T45), at every nonzero axial momentum; the principal-only tangent survives. The ten-normal-control witness detector has real rank six with a maximal null four-plane kernel. Moving quotients survive with a forced secular first-order correction.
class_covered: Complex-linear quotient and generator families differentiable at zero on the full held completed K95 E1920 carrier, F0=3GammaH zetaH-5nu, M(k)=-ikN1+L, D0=-ik gamma0 gamma1, constant V=-C4(T45), or the stated real normal-control class. All real axial k nonzero; no general Fourier-domain or source physical-state claim.
premises:
- explorations/conditional-build/compact-invariant-state-2026-11-29.md
- explorations/conditional-build/layer-aware-observer-synthesis-2026-11-29.md
- explorations/conditional-build/moving-view-current-2026-11-29.md
- explorations/conditional-build/fermion-common-module-2026-11-29.md
source_bridge:
  status: conditional
  reason: The completed K95 coefficient operator, full-carrier physical admission and seed physical quotient are not source-selected. Source p46 equations9.16-20 supplies primitive independent-bar grammar but does not require this smooth stationary reduction.
kill_condition: A discarded native eigenvector and a retained left eigenrow at the same frequency have nonzero interaction receiver; then the first-order intertwining equation has no solution, irrespective of positivity or current choices.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: DIRAC-QUOTIENT-C1-STATIONARY-DEFORMATION
target_claim_verdict: EXCLUDED_FOR_DECLARED_NORMAL_CONTROL_CLASS
canon_verdict_change: none
matrix_or_ledger_effect: Conditional-build LB-CLASS evidence only; no source, scientific matrix-cell, ledger or pillar verdict change.
---

# A quotient can fail to deform even when its readout is allowed to change

**GU* conditional-build result; internal acceptance is recorded in the evidence.**
This answers the finite test proposed by the layer-aware synthesis. It does not
construct or exclude a physical GU state space. The state being reduced remains
the full indefinite coefficient carrier. No global positive observer is assumed.

| State | Finding |
|---|---|
| ESTABLISHED | An exact native resonance makes the first-order stationary quotient equation inconsistent. The principal-only equation has an explicit tangent solution. A moving quotient exists and must incur a linearly growing first-order readout correction. |
| RULED OUT | Every differentiable stationary deformation through this seed under the displayed constant normal control, at each nonzero axial frequency; also every nonzero real C4/C5 combination. Positivity is not needed for the exclusion. |
| NOT MODELED / UNDETERMINED | Physical state/current/reality, another seed, restricted states, singular deformations, a.e. Fourier-domain admission, nonlinear coupled parents, and whether the witness-blind controls admit an actual deformation. |

```gu-typed-objects
result: stationary quotient deformation obstruction and moving-control boundary
carrier: held completed K95 E=(S128)^15 and quotient S128 LAYER=ambient BRIDGE=completed-frozen-coefficient-reference CHIRALITY=S-FULL-DIRAC
pairing: independent dual evaluation; no positive form needed for obstruction ON=full-held-coefficient-carrier
real_structure: complex coefficient algebra QQ(i,sqrt2,sqrt3); real connection-control parameters; no K77 transfer
grading: auxiliary Clifford/form grade only; no physical generation count
action_owner: repository-construction -- completed frozen fermion operator and native primitive insertion grammar
target: interaction-dependent stationary or moving readout MAP-TYPE=intertwiner
```

## 1. Reuse and predeclared test

`program_target: LB-CLASS`; `tier: T1`; `expected_delta:` decide the proposed
C1 quotient deformation; `actual_delta:` the exclusion and boundaries above.
Basis47a79116200d2b17dffdd04a4cb14abeac7d5a7e; directed continuation from
counter181, no due LC or unfinished T1. No new choice family is adopted.

The owned [compact quotient](compact-invariant-state-2026-11-29.md) obeys
F M=D F and has positive horizontal Dirac bookkeeping. The earlier nonzero
F V on ker F only excluded **fixed** F. Here F itself may deform arbitrarily;
no finite ansatz for its first derivative is imposed. This is the actual
premise change requested by the [synthesis](layer-aware-observer-synthesis-2026-11-29.md).

Outcomes were stated before computation: exact first-order inconsistency
closes this seed/deformation class; a tangent survivor requires separate norm,
current, reality and further-interaction checks. The current is not defined
by declaring i g D1 to be the source current. Native current extraction remains
an alternative for different state/observable classes, not a cure for an
inconsistent intertwining identity.

**Observer premise.** A stationary quotient intertwining total dynamics is
required here. That is an autonomous reduced evolution assumption for this
candidate. Cooperating partial views need not each have that property, so this
is not a general partial-view exclusion. No unchanged literal readout, full old-O
retention, simultaneous unchanged-current admission or positivity is assumed.

## 2. The finite resonance lemma

Let F M=D F. Suppose a nonzero w and a linear row ell satisfy

    M w=lambda w,    F w=0,    ell D=lambda ell,
    c=ell F V w !=0.

If F_epsilon and D_epsilon are differentiable at zero, with F_0=F, D_0=D,
and F_epsilon(M+epsilon V)=D_epsilon F_epsilon, differentiation gives

    F1 M + F V = D F1 + D1 F.                         (1)

Apply (1) to w, then ell. Both F1 terms cancel and D1 Fw=0, forcing c=0.
Contradiction. This excludes **all** such complex-linear first derivatives,
without assumptions of onto maps, positivity,
current reality or a prescribed F1 basis. Constant invertible output re-basing
cannot remove the obstruction: transform F,D,ell together.

This is elementary linear algebra, not a world-novel theorem claim. The new
work is its exact native witness, frequency family and control filter.

## 3. Exact native witness and all axial frequencies

Use the held Gram

    horizontal=(-1,1,1,1),
    normal=(2,2,2,2,6,12,-2,-2,-2,-4).

N_a=A0^{-1}A_a and L=-A0^{-1}C_raw include the complete owned lower geometry.
For momentum (k,0,0), M(k)=-ikN1+L; F=3Gamma_H zeta_H-5nu;
D(k)=-ik gamma0 gamma1. The fixed-form compact generator is
T45=gamma4 gamma5/4 and V=-N4 T_hat45. Normal covectors are raised with d_a^{-1}.

The seven-factor Pauli realization has alpha=-gamma0 gamma1=Z on the first
horizontal bit. Therefore output-coordinate row1 satisfies ell D(k)=ik ell.
The probe fixes one explicit 16-entry normal spinor r (not a physical-state
selection); its coefficients and all constructed components are in the
[certificate](../../lab/process/dirac-quotient-deformation-certificates.json).
Write horizontal bit labels |00>,|01>,|10>. Define w0 by

    zeta0=zeta1=|10>r,  zeta2=-i|01>r,  zeta3=|01>r,
    nu=-(12i/5)|00>r,  zeta4=gamma4 nu/6,

with other normal components zero. Define w1 with only

    zeta4=-|01> P_- r,    zeta13=-i|10>r,

where P_- selects the first normal Pauli bit equal to one. Exact algebraic-field
arithmetic verifies the coefficient identities

    Fw0=Fw1=0,  N1 w0=-w0,  Lw1=0,
    -iN1 w1+Lw0=i w1.                                (2)

Thus, for **every real k!=0**,

    w(k)=w0+w1/k,
    M(k)w(k)=ik w(k),    Fw(k)=0,
    ell F V w(k)=3 sqrt(2) i/(8k).                    (3)

The nonzero receiver can also be checked directly from the owned normal row
F N_a=gamma0[6zeta_a-gamma_a(3Gamma_N zeta_N+2nu)]/d_a;
it is not inferred from numerical eigenvalues or modular zero ranks.
The all-k statement follows from (2), not from sampled frequencies.

**Domain ceiling.** This excludes a deformation required at the stated axial
fibres. The axis has measure zero in three-dimensional momentum space; it does
not by itself exclude an a.e.-defined full-spatial-L2 multiplier. No angular
transport or smooth-in-momentum extension is proved here. No k=0 conclusion,
normal-frequency PDE theorem, K77 transfer or source physical admission follows.
Nonzero constant chiral-weight transport may be reused only with the complete
owned conjugacy of M,F,V and the same domain; no new physical grading is inferred.

## 4. Why retaining the lower operator matters

There is an explicit **first-order** survivor for the principal-only comparator
M_pr=-ikN1. Put B=gamma0 gamma1, A=FV, X=B A/2, and choose a right inverse J
of F with scalar block -I/5. The exact Clifford certificate proves

    R=X N1-B X+A,    R=R J F.

Consequently F1=iX/k and D1=R J solve (1) with M_pr and D=-ikB.
This does not claim an exact finite-epsilon quotient or a physical current.
It calibrates the test and shows that a principal-symbol-only calculation would
miss the full-operator obstruction (3). Lw is nonzero. The retained shape terms
are material to this result.

The same principal tangent in the full equation leaves exactly i X L/k, with
X L nonzero and i ell X L w0=3sqrt(2)i/8. Its coefficient residual is O(1/|k|)
in this fixed finite basis. Thus exact stationary reduction is obstructed while
an approximate high-frequency reduction remains a live question. No uniform
long-time error estimate or physical scale follows from this coefficient bound.

## 5. Ten normal controls: a necessary null-plane filter

Keep T45 fixed and let V(u)=-sum_(a=4)^13 u_a N_a T_hat45 for real u.
The same witness defines R_k(u)=P_+ F V(u)w(k). All w0 resonant outputs vanish,
so R_k=R_1/k. The exact real-linear map R_1 has rank six. The certificate gives
a nonzero six-by-six minor, determinant -3sqrt(6)/2048, and four independent
kernel columns. In coordinate order (4,...,13), a basis is

    (0,0,0,1,1,4,-2,0,0,0),
    (1,0,0,0,0,0,0,1,0,0),
    (0,1,0,0,0,0,0,0,1,0),
    (0,0,0,1,1,-2,0,0,0,-2).                         (4)

Every control outside this real four-plane is excluded by the resonance lemma;
choose a nonzero output row in P_+. In particular row1 for the C4/C5 plane is
3sqrt(2)(iu4+u5)/(8k), which vanishes for real controls only at u4=u5=0.
Each of the ten individual normal legs is detected. Horizontal legs retain
the original quotient and provide genuine contrast controls.

There is a typed Clifford explanation of (4). At k=1 set
chi=T45(zeta13 of w1), gamma(u)=sum u_a gamma_a/d_a. Then exact replay gives

    R_1(u)=(3/4) gamma0 gamma13 gamma(u) chi.           (5)

The prefactor is invertible and chi!=0. Thus the blind plane is the real
Clifford annihilator of chi. Its Gram under diag(1/d_a) is zero. Dimension four
is maximal totally null in signature (6,4). Over complex controls the detector
has rank five, hence annihilator dimension five; real and complex ranks are
not interchangeable. This is a coefficient-spinor statement, not a physical
polarization or state rule.

**No false survivor credit.** Being in (4) only passes this witness's necessary
test. It does not solve the full Sylvester equation or select interactions.
Other resonant eigenspaces may further restrict it.
It is not the old four normal-null Q_h plane of the response construction:
exact joined ranks with the two axial null-covector versions are seven and six.
Neither a CW constraint, ADM constraint nor observer-gluing map is identified.

## 6. What survives: history and nonsmooth dependence

For a moving reduction,

    dot F_epsilon + F_epsilon M_epsilon = D_epsilon(t) F_epsilon,

assume enough joint t/epsilon differentiability to differentiate this identity,
with F_0(t)=F and D_0(t)=D. On the same witness, x(t)=ell F1(t)w obeys

    x'(t)=-c,    x(t)=x(0)-ct.                        (6)

Thus no uniformly time-bounded first-order correction exists. With unchanged
initial readout x(0)=0. The exact finite-dimensional moving survivor is

    F_epsilon(t)=exp(Dt) F exp(-M_epsilon t).

It remains onto and equals F at epsilon zero. This is time/history-dependent
readout, not a source-selected physical rule. Positivity can be assigned to
its output as before, but the source current and reality still require their
own descent. This construction does not prove records, dissipation or finality.

Equivalently, the fixed-readout response from initial w has

    partial_epsilon[ell F exp(M_epsilon t)w] at0
      = c t exp(lambda t).

This is **secular resonant transfer**, not automatically exponential growth.
The derivative need not approximate finite-epsilon evolution for arbitrarily
long times; (6) does not exclude every bounded exact moving F_epsilon at fixed
epsilon. Physical units and admitted states remain unselected.

Differentiability in interaction strength is substantive. The exact toy
M_e=[[0,1],[e,0]], F_e=[sqrt(e),1], D_e=sqrt(e), e>=0, has the same nonzero
resonance detector at zero yet an onto continuous nondifferentiable quotient.
It calibrates the exclusion's limit; it is not an adopted GU repair.

Coordinate-dependent or gauge-covariant parent/readout transformations that mix
normal fibres or change the held background also remain outside this frozen
test. A constant connection leg is not proved pure gauge for this completed
native system. The present obstruction cannot decide that separate question.

## 7. Verification, linkage and next discriminator

The probe replays the 16-entry seed directly over QQ(i,sqrt2,sqrt3), verifies
(2), the full operator and control receivers, the rank minor and explicit kernel,
the principal tangent and its full residual, and resonant/nonresonant/nonsmooth/
history controls. The concrete Pauli adapter separately verifies all fourteen
Clifford squares and all ninety-one distinct anticommutators on 128 columns.
Modular reconnaissance was used only to discover a sparse witness; no modular
zero/rank deficit enters the proof. Native functions/lower geometry are loaded
from hash-pinned owners. Eight finite Lean cores check the tangent obstruction,
rearrangements, nonzero scalar and secular derivative; the actual Clifford
carrier, C1 differentiation and PDE/physics bridge remain outside Lean.
Two specialist reviews and a hostile review are recorded separately.

`property_layer:` auxiliary full-carrier dynamics to a candidate autonomous
quotient; no positivity/current premise. `close_match:` resonant invariant-
quotient perturbation; the prior interacting-QED comparison remains unbridged.
`linkage:` the same M,F,V supply the stationary exclusion, principal-only control
and compulsory moving correction. The annihilator filter is ESTABLISHED as a
necessary coefficient condition. Physical current, CW gluing, records, Einstein
scale and 2+1 particle interpretation remain NOT MODELED / UNDETERMINED.
No physical choice or source-selected prediction is credited.

Next in this channel: test a basis of the witness-blind four-plane against the
**full** first-order equation (all resonant eigenspaces, or a direct Sylvester solve),
then test composition only if it survives. Do not repeat the excluded C4/C5
stationary seed or call a null control plane an adopted rule. A changed admitted
state space or another action-derived observable seed remains a separate route.
The current/reality check for the excluded class is not an unfinished task:
there is no stationary tangent on which to run it. Ordinary research priority,
LC cadence, source/ledger/pillar verdicts and choice budget remain unchanged.
