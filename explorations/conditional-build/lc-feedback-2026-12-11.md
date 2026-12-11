---
title: A derivative-sensitive test for coupled mean feedback
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: BET-MASS-GAP
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Replace unspecified feedback smallness by the exact effective normal derivative and a sufficient expansion bound, with sharp countercontrols.
actual_delta: ESTABLISHED conditional graph-normal identity and expansion criterion; small feedback values or graph invariance alone do not settle expansion. Native coupled stability and the quantum mass gap remain UNDETERMINED.
class_covered: C1 coupled amplitude and finite growing-mean equations in a fixed auxiliary product Euclidean normal chart, with the twelve owned leading rates. No native PDE domain or physical norm adopted.
premises:
- lab/process/lc-feedback-preregistration.json
- explorations/conditional-build/lc-mean-graph-2026-12-11.md
- explorations/conditional-build/secular-modulation-2026-12-11.md
source_bridge:
  status: conditional
  reason: The leading printed K95 rate blocks are owned; a common coupled amplitude/mean domain and invariant graph with these estimates are not supplied.
kill_condition: A counterexample to the sufficient bound refutes this conditional criterion only; no physical mass-gap or SOURCE kill is attempted.
---

# What feedback would have to do to change the normal growth

program_target: BET-MASS-GAP

tier: T2

expected_delta: a precise derivative obligation for coupled feedback, beyond the already proved triangular graph.

actual_delta: conditional expansion criterion and countercontrols ESTABLISHED; native coupled transfer UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Basis `e0a19f3f0`; prospective criteria and forecast published at `cf99b725a` before computation. This is the final 24th MASS-GAP run, not an extension. [Geometry/physics routing](../../GEOMETER-VS-PHYSICS-OBJECTS.md) keeps the frozen printed equation, action-owned D2 realization and W2 stationary branch separate.

```gu-typed-objects
result: conditional graph-normal feedback identity and derivative bound
carrier: amplitude chart times finite real growing-mean coordinates, using rates from frozen printed K95 LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: fixed product Euclidean coordinate norm for the finite normal factors; auxiliary, not physical energy ON=normal_coordinates
real_structure: realification of conjugate-paired coefficients; no physical adjoint
family: C1 vector fields and C1 graphs on an open product chart, with a convex normal tube
boundary: none in the finite conditional theorem; no PDE trace or boundary law supplied
action_owner: repository-construction -- conditional differential identity; native rates inherited from source-print, not D2 Euler evolution
target: graph-normal correction and growth estimate MAP-TYPE=homomorphism
```

## 1. Selection and what is new

The [previous LC owner](lc-mean-graph-2026-12-11.md) already proves exact local graphs of the leading triangular lift and their normal repulsion. Its arbitrary transverse trace functions do not select a preparation. Repeating that calculation cannot test the omitted feedback. The [secular owner](secular-modulation-2026-12-11.md) supplies a nonparallel cubic polarization change and its mean return, but only as jets; it does not supply an integrated corrected flow. The [complete residual](mean-residual-2026-12-09.md) distinguishes the frozen error response from the coupled error equation.

This run addresses a narrower, usable question: **which derivative must a future coupled construction bound to transfer the triangular repulsion?** No novelty is claimed for the chain rule or differential inequalities. The native transfer remains an obligation rather than a hypothetical numerical estimate.

Planning lenses: dynamical systems (PRINCIPLE/high), operator inequalities (PRINCIPLE/high), singular perturbation (PRINCIPLE/high), native coefficient custody (DIRECT/high), and adversarial scope (PRINCIPLE/high). Their convergence selects a class-level criterion instead of another preparation variant; the lenses are not evidence.

## 2. Exact normal equation, including the sloping graph

Let a belong to a real Banach amplitude chart and u to a finite real normal coordinate space. Assume a C1 vector field on an open product neighborhood,

    a_dot = f(a,u),
    u_dot = Lambda u + b(a) + g(a,u),

with Lambda diagonal in these fixed coordinates, repeating lambda_j=6/sqrt(j), j=1,...,12 as required by multiplicity. We do not assert that a native PDE generates such a C1 flow on a common domain. Let h be C1, z=u-h(a), and define

    d(a) = Lambda h+b+g(a,h)-Dh f(a,h),
    C(a,u) = partial_u g(a,u)-Dh(a) partial_u f(a,u).

The chain rule and fundamental theorem of calculus give the exact identity

    z_dot = d(a) + [Lambda+Cbar(a,z)]z,
    Cbar(a,z) = integral_0^1 C(a,h(a)+theta z) dtheta.          (1)

All line segments must lie in the declared chart. The graph is invariant exactly when d=0 (with local existence/uniqueness for the stated C1 system). On an invariant graph (d=0), its infinitesimal normal equation uses C(a,h). For a noninvariant graph this is only the normal partial derivative, not a closed variational cocycle: a differentiable defect also contributes Dd times the amplitude variation. Its finite-tube equation uses the average Cbar. The term **-Dh partial_u f** cannot be omitted: a mean perturbation can change the amplitude motion and hence the graph value being subtracted.

## 3. Sufficient expansion criterion and its limits

In the fixed auxiliary product Euclidean normal norm, suppose d=0 and

    sup_tube ||C(a,u)||_op <= eta < sqrt(3).                   (2)

Then, while the trajectory remains in that tube,

    (1/2) d/dt ||z||^2
      = <z,Lambda z> + <z,Cbar z>
      >= (sqrt(3)-eta)||z||^2,
    ||z(t)|| >= exp[(sqrt(3)-eta)t] ||z(0)||.                  (3)

The same proof applies to the infinitesimal normal cocycle with a bound only on the graph. Multiplicities do not change min lambda=sqrt(3). This chosen coordinate norm does not establish coercivity relative to an ambient function-space norm or a physical pairing. The statement is local in residence time; it does not prove an infinite-time runaway or supply slow-time existence.

A more informative sufficient hypothesis bounds the symmetric part directly:

    sym(C) >= -eta I.

The norm bound (2) implies this but is not necessary. Failure of (2) is **not** evidence of stabilization. A stabilizing construction must fail the positive lower bound somewhere on its relevant interval; this alone would not establish stability.

For a prospective small parameter epsilon, bounds

    ||partial_u g|| <= epsilon G,
    ||partial_u f|| <= epsilon F, ||Dh|| <= H

would imply eta<=epsilon(G+HF). Thus epsilon(G+HF)<sqrt(3) suffices. All constants must be established on the **same** domain and tube; a graph with a small value can still have a large H. No native values for F,G,H are inferred here, and epsilon is not h=1/kappa.

For an approximate graph, d is forcing. If ||d||<=D and alpha=sqrt(3)-eta>0, the scalar comparison wherever ||z||>0 gives

    ||z(t)|| >= exp(alpha t)(||z(0)||-D/alpha)+D/alpha,         (4)

under the same tube bounds. When its right side is negative it is merely a vacuous lower bound; the positive portion follows by comparison up to first zero. A small residual is insufficient to infer expansion of every nearby trajectory. This is why we do not insert a formal graph into (3).

## 4. Exact countercontrols

These fixed scalar/2D controls test the criterion, not native replacements.

1. **Threshold.** z_dot=(lambda-c)z expands for c<lambda, is neutral at equality, contracts for c>lambda. The strict lower-bound threshold cannot be replaced by equality.
2. **Graph slope matters.** Take h(a)=ka, a_dot=c(u-ka), u_dot=lambda(u-ka). The graph is exactly invariant and partial_u g=0 when b=-lambda ka. Nevertheless z_dot=(lambda-kc)z. With lambda=1,k=c=2, the normal rate is -3. The full Jacobian has eigenvalues0 and -3. Dropping the graph-slope term would predict the wrong sign.
3. **Small values are not small derivatives.** g(z)=-2lambda delta sin(z/delta) has global amplitude at most2lambda delta, but g'(0)=-2lambda. The local normal rate of z_dot=lambda z+g(z) is -lambda for every delta>0. Its graph z=0 is invariant. No assertion of global attraction is made.
4. **Residual forcing.** z_dot=lambda z+d has the stationary offset z=-d/lambda even for arbitrarily small nonzero d. Invariance defect must be controlled in the conclusion, not discarded.

The probe checks (1) on polynomial fields of degrees1 through4, their linearization, the controls, comparison-ODE identities and all twelve inherited rates. These checks supplement the written all-C1 proof; polynomial sampling is not the proof.

## 5. Native transfer inventory and bet close

| Required object | Owned status and next action |
|---|---|
| Leading triangular graph and twelve positive normal rates | ESTABLISHED by the previous LC owner; reused, not recomputed as a new scientific result. |
| Actual lower residual and cubic amplitude/mean return jets | ESTABLISHED at the secular owner's stated jet order. Their nonparallel contribution precludes replacing them by a scalar frequency shift. |
| Common coupled amplitude/mean flow with a closed domain and invariant graph | UNDETERMINED: construct the same-domain flow/graph; finite jets do not supply it. |
| Bound on partial_u g-Dh partial_u f in that domain, including other coupled sectors | UNDETERMINED: estimate this operator and the graph derivative, not just values. |
| Residency and remainder on a nonzero slow-time interval | UNDETERMINED: prove a common-domain lifespan/propagator estimate. |
| Native stabilization, positive current/state, physical quantum mass gap | UNDETERMINED. None follows from the conditional criterion. |

The elementary theorem is ESTABLISHED in its declared class. It does not rule out a physical candidate, change class C or settle a matrix/ledger row. Requirement(i), requirement(ii), requirement(iii), D2 exterior and SOURCE remain separate. The scientific mass-gap target is UNDETERMINED when its 24-run time box closes; budget exhaustion is not a scientific exclusion. No further bet or D2 wave is authorized by this closeout.

Plain English: weak feedback would leave the known expansion intact **if it is weak in the right derivative and on the same evolving graph**. Small coefficients, small residuals and even an invariant graph do not establish that. The next useful construction must supply the coupled flow and control its transverse derivative; otherwise another residual calculation cannot decide the nonlinear fate.

## Verification and accounting

[Prospective criteria](../../lab/process/lc-feedback-preregistration.json), [exact probe](../../tests/program-focus/lc_feedback_probe.py), [certificate](../../lab/process/lc-feedback-certificates.json), [internal T2 review](../../lab/process/hostile-reviews/lc-feedback-2026-12-11.md). 37 exact generation and fresh replay checks pass. One internal T2 specialist accepts after the invariant-graph cocycle qualification. The structural forecast is ESTABLISHED (Brier0.065; attempt1); native transfer remains UNDETERMINED. Regular343→344, LB213 unchanged, MASS-GAP23→24 and time box exhausted. No SOURCE, scientific matrix/ledger, grade, priority, physical choice or other packet/bet cap changes. No Lean or external certification is claimed.

Native forecast, focus, frontmatter, routing, public-path hygiene, roadmap links, evidence-delta and whitespace checks pass. Five inherited routing gaps remain unchanged. Protected matrix content, historical forecasts, other bets, retained prior bet result and local links were checked against the basis. The exact15-file footprint includes the prospective registration; no historical scientific owner was rewritten.
