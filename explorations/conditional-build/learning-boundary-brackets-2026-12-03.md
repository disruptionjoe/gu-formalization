---
title: Native free-boundary obstruction and an exact preservation coefficient
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Resolve native physical-state requirements and distinguish universal
  geometry from GU-specific completion.
actual_delta: Free connection traces fail on the native branch; chi has exact -p0
  temporal coefficient. Complete Omega/chi and lapse/tilt classification remain UNDETERMINED.
class_covered: GU* K95 own-wedge large-|kappa| analytic stationary branch, native
  fixed fibre box, closed base, natural free connection trace diagnostic and formal
  bulk canonical jets; no chosen boundary domain.
premises:
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
- explorations/conditional-build/dirac-residual-boundary-2026-12-03.md
- lab/process/work-packets/learning-packet-2026-12-03.md
source_bridge:
  status: conditional
  reason: Declared GU* realization and comparison family; no source-selected physical
    state, boundary or measure.
kill_condition: A failed exact identity excludes only the declared comparison or boundary
  class; missing domain or uncomputed owned coefficients remain UNDETERMINED.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: No scientific cell, SOURCE, ledger, pillar or adopted choice
  change.
---

# Native free-boundary obstruction and an exact preservation coefficient

program_target: LB-CLASS
tier: T1
expected_delta: Resolve native physical-state requirements and distinguish universal geometry from GU-specific completion.
actual_delta: Free connection traces fail on the native branch; chi has exact -p0 temporal coefficient. Complete Omega/chi and lapse/tilt classification remain UNDETERMINED.

**Wave1/4; partial completion of the requested brackets.** K95, closed base R×T3, fixed native-volume compact fibre box in the owned uniformly nonnull witness neighborhood. No new boundary condition is adopted. The branch already solves both primitive interior metric and connection rows; no missing metric background is alleged.

**GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). ADM/HKT are comparators. `observer_readout_premise`: no global positive observer or autonomous view assumed. `property_layer`: bosonic boundary/canonical phase space, not fermion physical positivity.

```gu-typed-objects
result: free-boundary branch exclusion and native preservation coefficient
carrier: own-wedge primitive metric jets and connection displacement on K95 LAYER=ambient BRIDGE=own-wedge-action CHIRALITY=N/A
pairing: native real trace/form integrated with original volume ON=bosonic_fields
real_structure: primary-minus real coefficients
grading: temporal jets and Clifford blades, not particles
action_owner: repository-construction -- owned own-wedge action
target: boundary Euler covector and residual preservation MAP-TYPE=intertwiner
```

## 1. Fixed success criteria

Evaluate actual Euler coefficients, not an imported ADM count. A full classification requires the complete native Omega/chi and subsequent chain on a differentiable boundary domain. HKT passes only for derived first-class generators with spatial-diffeomorphism closure and the normal-deformation metric structure functions on that same domain. For the unmodified free-trace control, pass requires the stationary branch's normal Euler covector vanish. A nonzero analytic leading coefficient rules out that boundary realization. Neither failed free traces nor Xi=0 settles other trace laws.

## 2. Actual boundary Euler coefficient

The owner gives theta_T=(1/2)tr[deltaT(Theta T−T Theta)]. At fixed geometry and arbitrary tangent connection trace, its contracted covector is, up to overall outward-orientation sign, (1/2)sigma_P(nu)T. The branch and homogeneous transport are owned by [wedge dynamics](wedge-shiab-dynamics-2026-11-27.md) §§2–3, using [homogeneous geometry](source-action-homogeneous-analytic-vacuum-2026-11-25.md) §§A1–A4 and [spin-LC normalization](source-action-wave2-construction-2026-11-25.md) §3. In particular T1=−J=Einstein. The same native branch is

    T_w=h T1+O(h²), h=1/kappa,
    T1=sum_a t_a e^a gamma_a,
    t_a=21/4 (a=0..3,13), 15/4 (a=4..12), sum t_a=60.

For a pure fibre conormal nu=sum_(b=4..13)nu_b e^b, exact sparse Clifford/Hodge multiplication gives in horizontal output slot0 the distinct blades gamma_(0,b):

    [sigma_P(nu)T1]_(0;0b)=−2 eta_b(60−t0−tb)nu_b.

The 10×10 submatrix is diag(−102 six times, +102 three times, +99). It has determinant 99·102^9 and rank10. Thus **every nonzero fibre conormal**, including a null one, has nonzero leading free-boundary Euler covector. This concerns conormals at the flat-base homogeneous geometry in its adapted orthonormal frame; natural transport identifies other fibre points. In particular the actual box face dy00 is nonzero and is covered without pretending it equals a pure trace conormal.

The boundary-form identity is nu∧theta_T(deltaT)=−(1/2)tr[deltaT∧*sigma_P(nu)T], up to orientation. Choose deltaT=e^0 gamma_(0,b), multiplied by a compactly supported real test function on the face patch where the corresponding coefficient is nonzero. It is tangential to every fibre face, primary-minus real (grade2 is skew), and its Clifford trace square is proportional to eta_b≠0. Thus it detects the Euler covector. This uses a conormal-density pairing, never a unit normal or a nondegenerate induced boundary metric, so it also covers null conormals.

Analyticity of T_w in compact C^m norms makes the tail uniformly O(h²) on a compact boundary patch. Normalize conormals in any auxiliary coordinate norm for this estimate only. Injectivity provides a positive lower singular-value bound; |h|c−M h²>0 for 0<|h|<c/M. Hence the exact branch violates the natural free-trace boundary equation for all sufficiently large finite |kappa| on that patch. No numerical kappa threshold is claimed.

**RULED OUT in class:** the unmodified action with unrestricted free connection traces and no compensating boundary dynamics has this branch as a stationary boundary solution. **UNDETERMINED:** fixed, isotropic, mixed, transported or extended trace laws. Fixing the boundary trace to the branch trace evades this particular exclusion; compatibility of that alternative is untested. Interior stationarity with compact connection variations survives. This is a new evaluated branch boundary covector, not just the earlier nonzero symplectic curl.

## 3. What can be evaluated in the residual chain without a boundary choice

With the already-owned exact Xi=0, Rm L1=D2 L1=0 and zero cross-acceleration block, the temporal linear coefficient simplifies to

    ell_theta=B2_R,theta† w + A21_theta,* Q1 + A20_theta,* Q0.

Here all A coefficients include fibre integration and transverse formal adjoints. The six-row elimination does not change ell_theta. It gives

    H0=p0·Q1+Hrest(w,Q0,Q1,p1_s),
    psi_a=p1_a−ell_a, a in theta.

Therefore one complete native coefficient of chi is exactly

    partial chi_a / partial p0_b = −delta_ab, a,b in theta.

No unknown lower coefficient can cancel it: ell is momentum-independent and Hrest has no p0. The previous pi_theta and psi_theta constraints are independent of p0. Thus on a constant-rank stratum any left-null basis n of Omega produces independent new compatibility constraints n†chi=0 (at this formal stage), rather than an identity or a consequence of the preceding constraints. In a finite homogeneous realization with rank Omega=r, there are 4−r such independent constraints. This is not a full field-theory constraint count.

The remaining formal Omega is still

    Omega=A21_theta,theta†−A21_theta,theta
                + B2_R,theta† P_R^-1 B2_R,theta,

with the appropriate operator adjoints; its entries and the remaining chi coefficients have **not** been evaluated here. Their computation is still owed from the owned action, not an absent source formula. The free-boundary failure prevents presenting that diagnostic as an available full Hamiltonian domain; it does not excuse or purport to finish the formal bulk contraction.

## 4. Classification and controls

| Requested object | Three-state result |
|---|---|
| Lapse; each tilt | UNDETERMINED: full native Omega/chi, further preservation and compatible boundary trace realization required |
| Full bracket rank / pairs | UNDETERMINED; only inherited formal spatial rank12, six second-class pairs |
| Xi | ESTABLISHED zero, reused, not gauge |
| Natural free traces on T_w | RULED OUT at sufficiently large finite absolute kappa, evaluated above |
| Null-Omega preservation branch | ESTABLISHED new independent p0 constraints at the next formal stage |
| HKT / microlocal step4 | UNDETERMINED, gated: no first-class or clear reduced class supplied |

**L5 mass control:** the owned one-channel mass-only comparator changes its gauge chain at zero mass; it is not this native full lower/boundary system. T_w is known near 1/kappa=0, not kappa=0. Native massless classification remains UNDETERMINED without an owned background/domain. A scalar mass term is covariant and alone selects no preferred frame.

**L7:** the 99/102 coefficients and branch are K95-specific. The chi momentum identity is canonical and signature-independent. No K77 branch is inferred.

## Verification and learning

[Shared harness](../../tests/program-focus/learning_packet_probe.py), boundary stage:41 exact checks; [certificate](../../lab/process/learning-packet-certificates.json). Limited [Lean](../../Lean/GUFormalization/LearningPacket.lean) certifies only finite coefficient/independence algebra; the analytic tail, full Clifford provenance and functional boundary argument are reviewed mathematics. [Review](../../lab/process/hostile-reviews/2026-12-03-learning-packet-review.md).

`linkage`: same action, stationary branch and first-order symbol now rule out the otherwise tempting free-trace realization. No object yet supplies boundary gauge status, physical quotient or positivity. Expected full brackets were not completed; actual learning is an evaluated boundary exclusion and a forced next-stage coefficient, with the remaining work exposed. Counter232→233; learning1/4, old budgets unchanged. Continue the independent universality comparison; do not run microlocal admission on an unnamed reduced space. [Living requirements](../../docs/positivity-physical-state-requirements.md).
