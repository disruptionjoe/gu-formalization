---
title: Tangential derivatives and kernel return enlarge the native D2 source sector
status: exploration
doc_type: structural-result
created: '2026-12-18'
basis_revision: 4c01e08d8b9a1d68098d91c651b2910a66b40a68
program_target: LB-CLASS
tier: T2
expected_delta: Test full tangential principal preservation and identify isolated algebraic-kernel return.
actual_delta: RULED OUT unextended source-sector preservation; exact nonzero derivative and multiplication return coefficients.
class_covered: D2 zero-matter germ, constant base eta, fibre diag(-2,3,5,7), normal dx0; independent source-sector connection amplitudes at one point.
premises:
- explorations/conditional-build/d2-source-leakage-2026-12-17.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
source_bridge:
  status: conditional
  reason: Local native coefficients only, no full coupled domain or SOURCE identification.
kill_condition: Tangential output outside V rejects preservation of this unextended coefficient sector only.
missing_object: Same-action covariant reduced operator on a specified domain, with all kernel forcing and geometric transport retained.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The source sector is not a closed differential system

**RULED OUT in the declared class:** preservation of the inherited twelve-dimensional source span V by all tangential principal coefficients. Even after the normal image projection Q, six tangential directions enlarge V to dimension15. **ESTABLISHED:** the six leading algebraic kernel responses return through nonzero tangential derivative coefficients and background multiplication. **UNDETERMINED:** closure of a covariantly deformed/reduced sector, its full poles, stability and positive physical pairing.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `INTERNAL_STRUCTURAL_ONLY`. K95 held, K77 unused control. No action, state, norm, boundary or physical datum adopted. No scientific matrix cell/intersection, SOURCE, grade, ledger verdict, cap or priority change.

program_target: LB-CLASS; tier: T2; expected_delta: tangential preservation and kernel return; actual_delta: RULED OUT fixed-sector preservation. observer_readout_premise: not applicable to this local coefficient test.

```gu-typed-objects
result: native tangent principal coefficients and isolated kernel return
carrier: real connection one-form coefficients and basic metric amplitudes LAYER=ambient CHIRALITY=N/A
pairing: native indefinite Hodge and scalar Clifford trace ON=local-connection-coefficients
real_structure: primary-minus real connection, sparse Clifford complexification only
grading: Clifford even/odd source components, not physical chirality
action_owner: repository-construction -- same D2 own-wedge action and zero-matter germ
target: fixed source-sector preservation MAP-TYPE=intertwiner
```

## Selection, construction and criterion

B408 follows completed LC407. [Preregistration](../../lab/process/d2-kernel-feedback-preregistration-2026-12-18.json), published76837156c before computation, fixes E/R/U=.15/.70/.15. Outcome R, Brier .135. These are verification-informed odds for coefficient preservation, not odds for the theory.

Reuse the [source-leakage owner](d2-source-leakage-2026-12-17.md): base eta=diag(-1,1,1,1), fibre y=diag(-2,3,5,7), normal dx0, all ten basic metric amplitudes. V=span{b(p),P_n b(p)}, dim12. The rational adapted frame has metric entries listed in the certificate; P^j below means the coefficient of its frame covector e^j, not an unconverted coordinate derivative. Directions1–3 are base tangent,4–6 diagonal traceless fibre,7 trace,8–13 off-diagonal fibre. Q is the owned normal image projector, Pi=1-Q. V consists of independent connection amplitudes for this test, not the solution set of metric constraints.

## Exact tangent test

The independent sparse wedge evaluation computes

    P^j v = -W^(-1)[Theta(e^j wedge v)+(e^j wedge v)Theta].

It reproduces the inherited normal coefficient on all20 source/response columns, and annihilates each parallel one-form derivative. Exact rational rank and annihilator witnesses give:

| Frame tangent directions | dim(V+P^j V) | dim(V+Q P^j V) | rank(-Q P^j K restricted to V) | dim(V+return) |
|---|---:|---:|---:|---:|
|1,2,3,8,9,10|21|15|6|18|
|4,5,6,7,11,12,13|18|12|6|18|

Here K=Pi V1 restricted to V, rank6. These dimensions are **per direction**, not the span of all outputs jointly. No displayed enlargement is asserted invariant.

A short certificate uses j1 and input P_n b(p11), whose only coefficients are v_1=-(1/16)gamma8 and v_8=(1/36)gamma1. The output QP^1v has coefficient -(11/288)gamma1 gamma8 in leg1. That coefficient vanishes on every vector in V; it is an exact separating linear functional. Tangential propagation therefore leaves the fixed sector even before higher background orders. Lower multiplication/transport terms cannot cancel this first-jet coefficient for arbitrary V-valued amplitudes whose value vanishes at the test point. Constraints or a derivative-dependent kernel graph could restrict those amplitudes; their existence is not excluded here.

## What eliminating the kernel actually returns

The [actual kernel row](d2-kernel-lower-2026-12-16.md) retains

    C_h q=Pi f-Pi M[p]-Pi P^i nabla_i r-Pi V_Tstar r,
    C_h=kappa I+G_n+Pi V_Tstar Pi,
    V_Tstar=h V1+O(h²), h=1/kappa.

In the formal coefficient expansion of its isolated multiplication forcing,

    q_new=-h² K r+O(h³).

This is not all of q: source, tangential and geometric forcing can enter earlier. In particular the tangential kernel forcing already creates second-tangential-derivative terms upon substitution, as in the [reduced-symbol owner](d2-reduced-symbol-2026-12-16.md). Substitution of this one new term gives

    Q P^i nabla_i q_new
      =-h² Q P^i[(nabla_i K)r+K nabla_i r]+O(h³),
    Q V_Tstar q_new=-h³ Q V1 K r+O(h4).

The covariant derivative of K includes projector, source-basis and frame dependence; it is **retained, not evaluated or discarded**. The exact coefficient of the derivative of r, -Q P^j K, has rank6 for every tangent j1..13 and enlarges V to18. Normal return vanishes because P_n K=0. The computed unsigned algebraic coefficient Q V1 K has rank6 and also enlarges V to18; its actual substitution carries the minus sign and h³ above. The certificate records the six nonzero algebraic output columns (input indices4–9); the other fourteen vanish. Higher background coefficients and other kernel terms may contribute at the same orders. These are isolated authenticated summands, not a complete h²/h³ effective operator or corrected pole calculation.

## Acceptance and next object

[Probe](../../tests/program-focus/d2_kernel_feedback_probe.py), [certificate](../../lab/process/d2-kernel-feedback-certificates.json), [review](../../lab/process/hostile-reviews/2026-12-18-d2-kernel-feedback-review.md). Forty-five exact checks include20 independent normal-coefficient comparisons, six separating witnesses, fourteen parallel-wedge controls, source/kernel ranks, normal annihilation and a Leibniz omission control. Dependency hashes and deterministic replay support reproducibility. The Leibniz control checks algebraic retention only; it does not compute native transport.

The next informative native step is the complete principal Schur reduction at this fixed point for a general tangential covector, including the already-owned Pi P^j forcing, before enlarging a sector or claiming a full inverse. It must distinguish unconstrained coefficient closure from the coupled metric/connection solution domain. Full covariant transport and finite-coupling boundary domain remain separate; no capped exterior work is reopened.

B408->409; LB261->262. LC Joint Witness7/24 and Positive Merge7/24 remain tied17. No matrix-cell or intersection change: this supplies a local bridge obstruction and the missing return terms, not a class-C hosting theorem. No Tier1 packet kill is claimed.

Plain English: the small normal-source calculation cannot be promoted to a full response by simply throwing away its kernel. Tangential derivatives leave that small space, and the determined kernel feeds back into the retained equations. We now know which coefficients must be kept; the complete constrained reduction is still open.
