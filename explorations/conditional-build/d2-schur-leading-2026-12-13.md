---
title: Formal leading D2 metric Schur coefficient has native degree six
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T2
expected_delta: Evaluate the formal degree-six order-h metric coefficient from native mixed blocks and inverse mass pairing
actual_delta: ESTABLISHED nonzero local formal coefficient with p11 witness 1/288 and exact fixed-control ranks; global reduction UNDETERMINED
class_covered: Existing D2 epsilon1 zero-matter own-wedge germ, g0=eta, formal h expansion before fibre integration, three frozen fibre metrics and clocks
premises:
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-field-coordinate-2026-12-13.md
source_bridge:
  status: conditional
  reason: Existing D2 reconstruction only; no transfer to W2, printed system or SOURCE
kill_condition: Failure of the native mass contraction or formal order separation invalidates this coefficient; no physical-class kill
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# The native mixed block survives its mass contraction

program_target: LB-CLASS

tier: T2

expected_delta: distinguish a nonzero mixed map from a nonzero formal effective metric coefficient.

actual_delta: **ESTABLISHED** a nonzero local degree-six coefficient at order h in the formal metric Schur expression. **UNDETERMINED** its fibre-integrated value, boundary-compatible realization, finite-h inverse and physical mode count.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). D2, W2 and the printed system remain different constructions. The finite isotropic control tests an inference only; no conventional physics is imported.

Basis `2c85bbc9dc9a0c7302910d1ee90132b956230a1a`. [Preregistration](../../lab/process/d2-schur-leading-preregistration-2026-12-13.json) published at `67586f429` before computation. Ordinary B354/LB221, next LC355. No unfinished Tier1 acceptance; no packet/exterior cap reset. Forecast E/R/U=.75/.05/.20; local coefficient completed ESTABLISHED, Brier .105.

```gu-typed-objects
result: native formal order-h degree-six weak metric coefficient
carrier: base symmetric metric amplitudes p(x) and primary-minus ambient connection one-forms, zero matter, existing epsilon1 chart LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: native real trace/form mass pairing ReTr/128 with common nonzero ambient volume factored out; indefinite ON=local-symbol-amplitudes
real_structure: held K95, existing adapted rational orthogonal spin frame, independent bars unchanged
grading: base derivative degree and formal inverse coupling; no particle or physical mode count
action_owner: repository-construction -- unchanged D2 Sw+SF
target: leading formal metric Schur coefficient MAP-TYPE=intertwiner
```

## 1. Selection and changed premise

The [coordinate bridge](d2-field-coordinate-2026-12-13.md) shows why isolated component order is insufficient. It also corrected an important shortcut: bulk connection stationarity does not remove the full boundary acceleration pairing. This run keeps that correction and computes only a formal interior coefficient in the **original fixed-T coordinates**. It does not use the conditional global congruence as a premise.

The [primitive block](d2-primitive-blocks-2026-12-12.md) supplies the connection mass term, and the [principal-order owner](d2-principal-order-2026-12-13.md) already supplies the mixed cubic symbol. The formal leading effective functional itself is already owned in [own-wedge dynamics §3](wedge-shiab-dynamics-2026-11-27.md): it is a curvature-squared expression, with normalization stated there. We do not count that functional as new. The mixed-symbol contraction was not evaluated in those owners or the later [metric-fourth](d2-metric-fourth-2026-12-13.md) and [fibre-moment](d2-fibre-moment-2026-12-13.md) notes: those concern fixed-T metric4. This is the scoped reuse check, not a claim of novelty across the entire literature.

The ordinary class-level hosting candidates remain untyped as recorded in [drift follow-up §4a](../../lab/process/drift-followup-2026-12-11.md). This LB-CLASS step supplies the order/hosting comparison with a native coefficient, not a matrix-cell decision. The fixed-linear certificate route stays closed. No regulator, density, norm, action or admitted state is selected.

## 2. Formal elimination, not a bounded inverse

In the real variational dual, write the bosonic Hessian blocks as M (metric), N (metric from connection), L (connection from metric), and K (connection). The existing primitive formulation gives

    order M <=4,   order N,L <=3,
    K = h^-1 W + K0 + O(h),     W=*_G as a connection covector map.

Here W includes the native trace/form pairing in its dual interpretation; it is nondegenerate, not positive. On the formal ring of differential operators with coefficients expanded in h,

    K^-1_formal = h W^-1 - h² W^-1 K0 W^-1 + ... .

Each coefficient has finite differential order; the full formal series need not converge, be bounded, or have a fixed finite order at nonzero h. No finite-h resolvent is inferred.

Let C3 be the degree-three part of L at h=0, authenticated by the native Clifford contraction, and put J3=W^-1 C3. The weak derivative-degree-six coefficient at order h is

    S6_weak(p,r) = - <J3[p],J3[r]>_mass.                 (1)

In formal operator notation it comes from -N3 W^-1 L3. M has no degree-six contribution at any h because its primitive order ceiling is4. Corrections to K^-1 start at h², and corrections to N,L evaluated on Tstar=O(h) cannot affect this order-h coefficient. The zero-matter fermion action contributes no bosonic Hessian. Thus (1) exhausts this **formal local** degree-six coefficient; it is not the whole order-h effective operator or action.

The original mixed symbol uses xi as real formal derivatives, not i times Fourier covectors. A third-order operator acquires a minus sign under formal transpose, so the real-derivative Euler degree-six symbol has the opposite sign to the weak jet coefficient tabulated below. The sign table is not an energy or stability index. All coefficient derivatives remain part of the full operators; only their degree-six leading terms are extracted here.

## 3. Native inverse Hodge and exact witness

Use the same diagonal native y controls and rational orthogonal frame as the principal-order owner. Let m_i be its14 diagonal frame metric entries, and V the common nonzero volume factor, factored out consistently. For a one-form basis element,

    (*e^i)/V = (-1)^i (1/m_i) e^(all except i).

Invert this exact map to recover J3 from C3; no connection PDE is inverted. The source is Clifford grade1, so for its coefficients j_(i,a), the normalized mass pairing is

    <J3[p],J3[r]>_mass = sum_(i,a) j_(i,a)[p] j_(i,a)[r] m_a/m_i.   (2)

The probe independently contracts the one-form with the original thirteen-form using Clifford multiplication and checks (2) for the complete matrix, not merely its diagonal.

At the frozen first off-section point y=diag(-2,3,5,7), xi=e0 and p11=1, the existing cubic covector is

    C3[p11] = (1/24)e^(except8) gamma1 - (1/24)e^(except1) gamma8.

Since m1=3 and m8=-1/3,

    J3[p11] = (1/8)e^1 gamma8 - (1/72)e^8 gamma1,
    <J3[p11],J3[p11]> = -1/288,
    S6_weak(p11,p11) = +1/288.                          (3)

Thus this coefficient does not disappear through an isotropic mass contraction. The opposite Euler-symbol coefficient is -1/288 under the real-derivative convention. The familiar fixed-T metric4 coefficient -13/48 is a different derivative degree; it cannot cancel (3) as a polynomial symbol coefficient. These numbers do not compare physical energies.

## 4. Frozen controls: rank and signature

All10 symmetric base amplitudes are retained in order (00,01,02,03,11,12,13,22,23,33). Each entry is exact rational arithmetic. Signature counts below are (positive,negative,zero) of **S6_weak**, not a reduced physical pairing.

| Fibre metric | xi | Rank | Signature |
|---|---|---:|---|
| eta | e0, e1, e0+e1 | 0 each | (0,0,10) each |
| diag(-2,3,5,7) | e0 | 6 | (6,0,4) |
| same | e1 | 6 | (2,4,4) |
| same | e0+e1 | 6 | (6,0,4) |
| diag(-3,2,4,9) | e0 | 6 | (6,0,4) |
| same | e1 | 6 | (2,4,4) |
| same | e0+e1 | 6 | (2,4,4) |

The four vectors p_ab=xi_a v_b+xi_b v_a lie in every tested kernel. This is the existing algebraic gauge-symbol kernel, **not** a first-class generator classification or a quotient by physical gauge flows. No rank claim beyond the fixed points/clocks is made. In particular e0+e1 is eta-null, but its fibre pairing differs between the two y points; do not call it a universal physical null sector.

The [probe](../../tests/program-focus/d2_schur_leading_probe.py) and [certificate](../../lab/process/d2-schur-leading-certificates.json) contain218 exact assertions: Hodge inversion and grade checks for each amplitude, complete Clifford/component Gram equality, symmetry, kernel, exact inertia, source cubic scaling and coefficient degree-six scaling. An isotropic control v=(1,1), diag(1,-1) has rank1 as a map but zero Gram; it prevents inferring (3) from mixed rank alone. Wrong Euclidean pairing and Hodge sign are separately distinguished. These are exact mathematical countercontrols, not a software mutation harness. Independent T2 review is in the [review record](../../lab/process/hostile-reviews/2026-12-13-d2-schur-leading-review.md).

## 5. What this does not settle

- **UNDETERMINED: fibre-integrated coefficient.** p=p(x), so it cannot be localized independently in y. A nonzero point coefficient is not a theorem about the unspecified fixed regulator integral. Prior metric4 genericity and matrix-cone results concern different coefficients and are not imported here.
- **UNDETERMINED: same-domain elimination.** W^-1 is algebraic. The full K inverse, its domain/range and boundary conditions are separate. The [coordinate bridge](d2-field-coordinate-2026-12-13.md) retains the acceleration boundary term, and elimination itself may carry boundary terms. Nothing here cancels them or completes the exterior.
- **UNDETERMINED: finite-coupling order and modes.** A nonzero formal h coefficient does not determine an actual finite-h nonlocal operator, its characteristic roots or physical degrees of freedom. No small-h uniform spectral/remainder bound is supplied.
- **UNDETERMINED: class-C membership, positive physical state/current, requirements (i)–(iii).** No order convention is adopted and no SOURCE conclusion follows.

One ordinary B credit354->355/LB221->222; scientific cells/intersections, ledger, class, SOURCE, caps, bets, priorities and choices unchanged. Observer/readout premise: no physical retained view, pairing positivity or autonomous dynamics assumed. Native order evidence can be reused, but a common physical realization remains separate.

**Next action:** LC355 takes precedence under the existing most-remaining-time-box rule. For the later ordinary B comparison, the new question is the formal coefficient's actual fibre integral or a separately supplied same-domain inverse—not another mixed-rank calculation or a mode count from (3). No cap is reopened.

Plain English: the first formal elimination step produces a genuine local sixth-derivative coefficient; the indefinite mass pairing does not erase it at the tested native points. That is more information than a derivative-order upper bound, but it does not count ghosts or establish a finite-coupling instability. The integrated coefficient and boundary-compatible inverse remain UNDETERMINED, and the next due run is LC.
