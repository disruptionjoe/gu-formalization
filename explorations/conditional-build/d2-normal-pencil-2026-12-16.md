---
title: D2 Clifford parity cancels the fifth normal Schur coefficient
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: 0670ba340ec04732ce626c4c409edd7bd94a044d
program_target: LB-CLASS
tier: T2
expected_delta: Exact full fifth normal Schur coefficient test.
actual_delta: ESTABLISHED native parity cancels the entire formal fifth normal metric Schur coefficient.
class_covered: D2 compatible geometry, zero-matter own-wedge germ, compact local chart with nonnull foliation conormal, full real connection carrier, small h=1/kappa.
premises:
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
source_bridge:
  status: conditional
  reason: Local linearized D2 equation reduction, not a physical domain or SOURCE system.
kill_condition: A nonzero native full fifth normal coefficient or failure of the grade-two source identification invalidates the cancellation.
missing_object: An admitted coupled reduced domain with well-posedness, current and canonical constraint classification.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Native parity removes the apparent fifth normal derivative

**ESTABLISHED:** after the owned exact algebraic kernel reduction, the formal normal metric Schur operator has order at most four: its apparent degree-five coefficient vanishes as a full bilinear matrix. This is a Clifford parity identity, not just vanishing on diagonal inputs.

**UNDETERMINED:** the actual degree-four coefficient, an admitted coupled domain and its well-posedness, canonical reduction and physical positivity. A formal inverse below is not a constructed resolvent.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Same D2 K95, not W2 or printed. K77 remains an unused existing control. No scientific cell, intersection, ledger verdict, grade, cap, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: fifth normal Schur coefficient; actual_delta: ESTABLISHED full parity cancellation.

## Selection and fixed class

Ordinary B392/LB249 follows [reduced equations](d2-reduced-symbol-2026-12-16.md) (fc27ff9a5). The previously recommended full characteristic calculation still requires an admitted fibre domain: the metric is basic on X and its Euler row is fibre-integrated. We do not replace that row with an unlicensed pointwise square matrix. The ready predecessor here tests a concrete highest-normal-order cancellation using the already owned blocks.

[Preregistration](../../lab/process/d2-normal-pencil-preregistration-2026-12-16.json) was published as b504d8dfd before computation. Verification-informed E/R/U=.80/.05/.15; not a blind dynamics forecast. The [principal-order owner](d2-principal-order-2026-12-13.md) supplies the native grade-two reference spin-connection response; [normal kernel](d2-normal-kernel-2026-12-16.md) supplies the exact kernel/image splitting. Those identifications, not an arbitrary matrix model, are the premises.

Use the same compatible local geometry, zero-matter own-wedge small-h germ, nonnull **base** conormal, smooth coefficients, and a fixed compact fibre integration region on which the previous kernel inverse exists. The connection germ need not solve the metric Euler equation; its residual remains in the forcing. Tangential derivatives and all boundary terms remain in the underlying equations. The original fibre-face mixed terms have base order at most two and cannot contribute to the fifth-normal coefficient tested here.

```gu-typed-objects
result: full fifth normal formal metric Schur coefficient vanishes
carrier: basic metric variations and full real u(H)-valued one-forms on Y14 LAYER=ambient CHIRALITY=N/A
pairing: native indefinite Hodge mass and real trace/top-form variational dual ON=local-linearized-fields
real_structure: primary-minus real connection carrier, faithful complexification for exact Clifford controls
grading: even/odd Clifford degree, not particle chirality or a physical quotient
action_owner: repository-construction -- unchanged D2 Sw+SF, own-wedge zero-matter background
target: formal normal Schur coefficient MAP-TYPE=intertwiner
```

## Exact leading identity

Write the reduced blocks as Atilde,Ntilde,Mtilde,Etilde, whose normal orders are bounded by (4,3,3,1). Let P=P_n, Pi be its kernel projector, Q=I-Pi, and

    G = i1 (P restricted to im P)^(-1) Q,    PG=GP=Q.

The native Clifford parity Gamma anticommutes with P. Its kernel and image are therefore graded; Pi and Q commute with Gamma and G anticommutes with Gamma. The native mass trace pairing W pairs even and odd Clifford components to zero. This is an indefinite variational pairing, not a chosen Hilbert adjoint.

The metric-to-reference-connection second-base-jet response b2 is Clifford grade two. Thus

    M3=P b2,             N3=-M3^t W.

Kernel elimination does not change these leading normal mixed coefficients: the kernel-projected mixed terms have at most two normal derivatives and the off-diagonal connection blocks have no normal derivatives. The minus sign is the third-order formal variational transpose.

Let lambda be a formal normal derivative symbol with tangential frequencies fixed. The image block has a formal large-normal-frequency inverse with leading term lambda^(-1)G. Coefficient derivatives and tangential terms affect subleading coefficients; they are not discarded from the full operator. The apparent degree-five coefficient of Atilde-Ntilde Etilde^(-1) Mtilde is

    S5 = -N3 G M3 = M3^t W G M3 = -b2^t W P b2 = 0.

The last equality holds for **every pair** of metric amplitudes: b2 is even and P b2 is odd. Equivalently M3 is odd and GM3=Qb2 is even. The identity is pointwise before fibre integration, so any fixed owned scalar density integrates zero to zero. Derivatives of varying coefficients lower the normal degree and cannot restore degree five. The formal normal order is consequently at most four, with no all-covector homogeneous or resolvent claim.

Skewness P^t W=-WP alone would make the quadratic diagonal zero, but could leave a nonzero antisymmetric matrix on two metric amplitudes. The even-source identification is essential.

## Exact controls and limits

[Probe](../../tests/program-focus/d2_normal_pencil_probe.py) and [certificate](../../lab/process/d2-normal-pencil-certificates.json) contain 233 exact grouped checks. For each normal sign and each of fourteen transverse subset sizes, the owned 26-dimensional Clifford blocks verify parity, W-skewness, graded projectors, the generalized image inverse, and the whole even-source coefficient matrix. These are representative native block controls supporting the invariant proof, not an exhaustive new carrier rank census. The full faithful complexification tests native real identities without selecting a new real form.

A mixed-parity source countercontrol in a native block gives S5=[[0,-2],[2,0]]: diagonal zero is not full cancellation. A separate two-dimensional formal-inverse control uses P=[[0,1],[-1,0]], W=I, E=lambda P+kappa I and an even source. Its effective term is kappa lambda^6/(kappa^2+lambda^2): degree five vanishes but degree four survives. This is a control only, not an alternative D2 action or a computed native degree-four coefficient. Variable even sources and fixed weighted integration retain zero. An initial symbolic inverse assertion needed rational simplification rather than structural expression equality; the corrected exact equality passes.

[T2 review](../../lab/process/hostile-reviews/2026-12-16-d2-normal-pencil-review.md) records independent scrutiny. No Lean or external-expert certification is claimed. Four negative differentiation directions are not the eliminated connection coefficient fields; this result removes none of them.

## Continuation and closeout

Outcome ESTABLISHED; forecast Brier .065. Counter392->393; LB249->250. Both active bets remain5/24; LC395 remains the next due LC slot. No matrix-cell status, intersection or shrinkage movement follows.

The next informative calculation is the **actual degree-four formal normal coefficient**, retaining the image block's lower coefficient, derivatives of coefficients and kernel Schur corrections. First type its basic-metric/fibre-integrated row and boundary terms; do not infer a pointwise square characteristic operator. Full domain and resolvent construction remain separate obligations.

Plain English: coupling to the connection does not add the apparent fifth normal derivative to the metric equation. The cancellation comes from the native Clifford grading. The fourth-order equation, its admitted data and whether its evolution is stable remain to be determined.
