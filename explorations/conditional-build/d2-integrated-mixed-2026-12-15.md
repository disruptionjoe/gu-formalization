---
title: Independent fibre profiles retain the integrated D2 mixed saddle
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: a6c79deab3e9505371a15d6fcb54d6c817c4902d
program_target: LB-CLASS
tier: T1
expected_delta: Transfer the owned rank-six mixed minor to an integrated local coefficient restriction.
actual_delta: ESTABLISHED integrated mixed functional rank at least six and a weighted restriction with inertia(6,6), on the declared unrestricted local test core.
class_covered: Smooth real variational coefficients on a fixed compact product regulator containing the owned minor point; basic metric amplitudes and arbitrary compact fibre-interior connection tests; base orders(4,3,1).
premises:
- explorations/conditional-build/d2-weighted-saddle-2026-12-15.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
source_bridge:
  status: conditional
  reason: Reconstructed D2 local test core, not an admitted physical domain or a SOURCE-required positivity criterion.
kill_condition: A counterexample to the integrated-rank assertion with the declared independent compact tests and nonzero minor intact.
missing_object: Same-action physical admission and conserved pairing on a completed coupled domain.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Integration cannot erase a mixed map tested by independent fibre profiles

**ESTABLISHED:** for every fixed compact product regulator whose interior contains the owned mixed-minor point, the unrestricted local D2 test core has an integrated mixed functional of rank **at least six**. Its weighted leading action coefficient has a twelve-dimensional complex Fourier restriction with inertia **(6,6)**, independently of the integrated metric fourth-order block.

**RULED OUT in this class:** making that unreduced weighted coefficient definite by cancelling the integrated metric block alone, while retaining these independent connection tests and the owned derivative orders. This is not an exclusion of physical positivity.

**UNDETERMINED:** the same-action physical admission and conserved pairing on a completed coupled domain. No physical norm, regulator, boundary law, amplitude restriction or state is selected. No canonical count, instability or physical-energy conclusion follows.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 only an existing control. No SOURCE, grade, ledger verdict, scientific matrix-cell status, cap, priority or physical-choice change.

program_target: LB-CLASS; tier: T1; expected_delta: integrated mixed-rank bridge; actual_delta: ESTABLISHED rank-at-least-six and active paired coefficient; observer_readout_premise: not applicable, no autonomous-observer or physical-positive-action premise.

## 1. Selection, prior coverage and new content

Basis a6c79deab, ordinary B384/LB243. Prior T1 work is accepted and no LC slot is due. The [weighted-saddle owner](d2-weighted-saddle-2026-12-15.md) left integration explicitly open. The [principal-order owner](d2-principal-order-2026-12-13.md) §4 already proves that one nonzero mixed pairing survives by localized connection testing. **Localization alone is reused**, not claimed new. The added result is full rank-six integrated detection and its paired-saddle consequence.

The broad P-row alternatives still lack the hosting/graded-domain maps identified in [readiness §4a](../../lab/process/drift-followup-2026-12-11.md); no new ready packet step appeared. The new LC support theorem concerns a different frozen matter readout, not this bosonic Hessian. This structural bridge is ready from owned local equations and tests. Repeating a metric-only correction or another regulator sample would not answer it. It addresses the integrated realization leg of the empty-class tally's common-realization obligation, but discharges no whole tally obligation or matrix cell: definiteness of this action coefficient is not established as necessary for P1.

[Preregistration](../../lab/process/d2-integrated-mixed-preregistration-2026-12-15.json) ac5338359 was published before computation. E/R/U=.80/.05/.15, outcome E, operational Brier .065. The localization argument was expected; this is verification-informed and excluded from blind discovery calibration.

```gu-typed-objects
result: localized mixed functional rank and integrated weighted action-coefficient inertia
carrier: basic real metric amplitudes and fibre-profiled real connection amplitudes, complexified for Fourier analysis LAYER=ambient CHIRALITY=N/A
pairing: actual native bosonic trace/top-form second variation ON=local-primitive-test-core
real_structure: primary-minus real connection tangent, real metric; Fourier conjugate-pair reality
grading: auxiliary base derivative weights metric2 connection1
action_owner: repository-construction -- unchanged D2 Sw plus SF, zero-matter bosonic restriction
target: finite restriction of fibre-integrated action coefficient MAP-TYPE=restriction
```

## 2. General integrated-rank theorem

Let V have nonempty interior, with smooth positive density rho on a coordinate neighbourhood. Let C(y):R^p -> R^q be a smooth mixed coefficient there. The metric amplitude p is **independent of y**. For connection tests t in C_c^infinity(V interior,R^q), set

    B(t,p) = integral_V t(y)^T C(y) p rho(y) dy.

The elementary test-function lemma gives

    ker[p -> B(.,p)] = intersection over y in V interior of ker C(y).

Indeed vanishing against every compact test means each smooth component of C(y)p is zero; the converse is immediate. Boundary points are not included unless continuity through them is separately assumed. This tests the entire mixed functional, not the ordinary matrix moment integral C rho.

Suppose a selected r-by-r minor C_s(y0) is invertible at an interior point. Continuity supplies an open neighbourhood U compactly contained in the interior on which it remains invertible. Choose a nonnegative smooth bump chi compactly supported in U, normalized by integral chi rho=1. In the selected connection coordinates take the r profiles

    t_a(y) = chi(y) C_s(y)^(-T) e_a,    a=1,...,r,

extended by zero outside U and outside the selected rows. They are smooth compact tests, and their pairing with the fixed r metric columns is **exactly I_r**:

    integral t_a(y)^T C_s(y) rho(y) dy = e_a^T.

This is a choice of vectors to test a pre-existing form, not an adopted field law, regulator or positivity tuning. All such local tests already belong to the declared unrestricted variation core. No neighbourhood radius or numerical native quadrature is needed for this existence proof.

The full integrated functional can have rank greater than the largest pointwise rank. For example C(y)=[1,y] on(-1,1) has pointwise rank1 but tests chi and y chi, with an even nonnegative smooth interior bump chi, detect both basic amplitudes. Thus the native conclusion is **at least six**, not a computed total rank.

## 3. Integrated saddle on fixed profiles

Freeze the base point and real base covector, then keep the selected smooth fibre profiles fixed as the base frequency R tends to infinity. Suppose the action's base derivative orders are gg<=4, mixed<=3 and TT<=1. After fibre integration and restriction to the r basic metric amplitudes and r connection profiles, let A=A* be the finite integrated metric4 block. The actual real variational transpose gives the weighted limit

    diag(R^-2 I,R^-1 I) H(R xi) diag(R^-2 I,R^-1 I)
        -> S = [[A, i I],[-i I, 0]].

The mixed normalization is from §2. Vertical derivatives of these fixed smooth profiles have fixed coefficients and add no base powers of R; lower terms vanish in this limit. A simultaneous shrinking-support or frequency-dependent-profile limit is **not** used. Integration is over a fixed compact smooth-coefficient domain, so the finite coefficient integrals exist. No global evolution semigroup is asserted.

The substitution t=-i z makes the quadratic form p*Ap+2Re(z*p). Setting z=w-Ap/2 gives 2Re(w*p), hence inertia(r,r,0), as proved in the preceding weighted-saddle owner. This is the finite restricted coefficient, not necessarily an invariant subspace or a consistent truncation of solutions. Real fields realize the relative i by sine/cosine phases; these are not twice as many real canonical degrees of freedom.

If TT has degree2, its block survives the weighting and can alter the conclusion: [[2,1],[1,2]] is a positive countercontrol. If connection tests are restricted to constant fibre profiles, even the mixed rank can disappear: C(y)=y C0 integrates to zero on(-1,1), while the interval control profile t(y)=y z detects (2/3)z^T C0 p. These polynomial interval controls illustrate the algebra; the theorem's localized tests are smooth bumps with compact interior support.

## 4. Native D2 bridge and boundary limits

The [primitive blocks](d2-primitive-blocks-2026-12-12.md) and [principal order](d2-principal-order-2026-12-13.md) keep g basic on X and T=varpi independent on Y, in a smooth local primary-minus real frame. A basic metric test is not fibre-compact. Independent connection tests can have compact support in the product interior. We do not replace T by A=B[g]+T while forgetting the transported traces.

At the inherited y*=eta+ww^T/16, w=(1,1,0,0), xi=dt, the [actual trace-dual certificate](../../lab/process/d2-weighted-saddle-certificates.json) has

    det C_s(y*) = 4913/391378894848000000 != 0.

The real frame and its grade1 trace-dual tests extend smoothly near y*: the local frame pivots are nonzero. Thus the profiles in §2 remain allowed real connection variations. Multiplication by any nonzero smooth native volume factor preserves invertibility. Use the **bosonic trace/top-form density** in the coefficient; a positive coordinate density may be used with orientation/sign absorbed in C. The fermionic rho0 weight is not substituted. Normalizing a test bump changes no action measure.

For any fixed regulator in the existing local class with y* in its interior, the neighbourhood can be chosen inside that regulator. This is a conditional quantifier, not a claim about the unspecified physical regulator, all regions of the fibre, singular measures on the quartic zero locus, or a completed moving exterior.

The owned orders are(4,3,1). The retained C13 fibre-boundary Hessian has metric base order<=3 and mixed order<=2. Compact connection profiles also vanish near the fibre face. The metric boundary terms are not thrown away; they remain lower order in the declared weighted limit. Pure metric A includes the actual integrated fourth-order coefficient, with its geometric second-chain terms; no cancellation or sign is assumed.

Consequently the integrated mixed functional has rank at least6, and this chosen12-dimensional complex Fourier restriction has exactly6 positive and6 negative directions. Additional directions may exist. The action need not be on shell for the local variational coefficient statement; no stationary solution, canonical reduction or interacting conserved state is inferred from it.

## 5. What this changes and what survives

A cancellation of the metric4 moment, or even of an ordinary mixed matrix average, does not cancel independent fibre response. A proposal that wants to remove this saddle must change the retained connection-profile class, the mixed map, or the derivative-order hypotheses. It cannot accomplish that by changing the integrated gg block alone. This does **not** show that removing the saddle is physically necessary.

Preserved constrained amplitudes, nonlocal physical reductions, other admitted domains and different physical pairings remain open. No gauge generator, current, quantum state, positivity mechanism, full finite-coupling exterior or class-C membership is supplied. The four negative differentiation directions are not being eliminated as coefficient fields. Requirements(i)-(iii), LT-SM8 and SOURCE retain their existing statuses.

[Probe](../../tests/program-focus/d2_integrated_mixed_probe.py) and [certificate](../../lab/process/d2-integrated-mixed-certificates.json):58 exact controls, including actual inherited dual inverse, variable-coefficient normalization, moment-cancellation countercontrol, joint-rank countercontrol and arbitrary-A congruences. The universal smooth theorem is the proof above, not extrapolation from polynomial controls. [Lean](../../Lean/GUFormalization/D2IntegratedMixed.lean) verifies only three arithmetic statements. [Reviews](../../lab/process/hostile-reviews/2026-12-15-d2-integrated-mixed-review.md) independently check localization, native variation/boundary typing and claim scope.

B384->385, LB243->244; bets unchanged and LC next due at387. No scientific cell/intersection/shrinkage movement. The next informative object is an action-derived restriction on the independent connection profiles with preservation and current, or an eligible class-level bridge; another metric-only moment cancellation is not decisive for this coupled coefficient.

Plain English: integration does not wash out this coupling when the connection is allowed to respond independently at different fibre points. Six pairs of opposite signs remain in the integrated action coefficient. That closes a local integration gap, but the physical rule still has to say which variations and solutions are admitted and what their conserved pairing is.
