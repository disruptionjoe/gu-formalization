---
title: Frozen D2 constrained pencil admits an analytic trace-extension class
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: 560ee5e06e6d414feb439bc516df41007167df14
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Bound the complete frozen constrained propagator and characterize an analytic trace-extension class.
actual_delta: ESTABLISHED linear frozen spectral bound and sufficient analytic trace-extension graph; actual variable-coefficient domain UNDETERMINED.
class_covered: Noether-reduced constant-coefficient D2 tangent diagnostic in the imaginary connection sector at the actual zero-matter own-wedge small-h germ; nonnull base clock, full native lower matrix, whole transverse R13.
premises:
- explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md
- explorations/conditional-build/wedge-coupled-sector-2026-11-28.md
- explorations/conditional-build/d2-stationary-conjugation-2026-12-19.md
- explorations/conditional-build/d2-schur-current-2026-12-19.md
source_bridge:
  status: conditional
  reason: Frozen same-action tangent diagnostic only; no native variable-coefficient solution domain or SOURCE identification.
kill_condition: An exact in-class determinant or propagator counterexample defeats this frozen trace-extension claim only.
---

# An analytic extension class exists for the frozen constrained system

**ESTABLISHED:** the full frozen connection pencil has characteristic roots bounded by a constant times frequency, although its eliminated evolution matrix contains quadratic frequency terms. It consequently admits a two-sided local extension of exponentially Fourier-decaying compatible traces. The imaginary connection sector gives solutions of the **Noether-reduced frozen coupled linear diagnostic**, with zero metric, real-connection and matter perturbations. **UNDETERMINED:** the actual variable-coefficient coupled solution domain, physical admission, positive norm and exterior completion.

Held K95; K77 unused control. No new action, state, density, physical boundary realization, clock adoption, cap, SOURCE, grade, ledger, matrix or priority change. Fourier weights below define analytical test spaces, not physical state norms.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). Verification models below are algebra controls only.

program_target: LB-CLASS; tier: T2; expected_delta: frozen trace-extension theorem; actual_delta: ESTABLISHED frozen analytic trace extension, variable-coefficient domain UNDETERMINED.

```gu-typed-objects
result: constrained frozen propagator bound and compatible analytic trace extension
carrier: native imaginary primary-minus connection one-forms, with other tangent fields zero; complex Fourier amplitudes with conjugate reality LAYER=ambient CHIRALITY=N/A
pairing: inherited indefinite real trace/form pairing; auxiliary Euclidean norm only for estimates ON=frozen-connection-fields
real_structure: i times real Clifford grades 0,3 mod4, as a real vector space
grading: coefficient conjugation and normal kernel/image; not removal of differentiation directions
action_owner: repository-construction -- same D2 zero-matter own-wedge branch, Noether-reduced frozen quadratic equations
target: analytic traces and their local solution extension MAP-TYPE=intertwiner
```

## 1. Selection, reuse and native hypotheses

Ordinary B417/LB268 follows [current reconstruction](d2-schur-current-2026-12-19.md). One-face analytic matter extension is already [owned](native-boundary-extension-2026-12-14.md) and is not repeated. That first-order noncharacteristic theorem does not immediately apply to the eliminated connection system, whose first time derivative is coupled to second tangential derivatives. Full variable-coefficient metric/connection extension has no owned solved normal metric/domain adapter; replacing its fibre-integrated metric equation by a pointwise matrix would be invalid.

The ready narrower test is the **complete frozen constrained connection pencil**, rather than a selected source block. Its growing packets are already owned; the uncovered delta is an upper propagator bound and sufficient analytic trace class, including nonnormality. This is a local diagnostic bridge, not a new physical restriction or a matrix-cell change. P-row hosting still needs its same-action/domain bridge; LC419 remains due under the ordinary cadence. The capped exterior and the active positive-merge bet are unchanged.

[Preregistration](../../lab/process/d2-frozen-trace-preregistration-2026-12-19.json) published at `f87c1c5b5` before computation: E/R/U=.75/.05/.20, verification-informed by the rank/determinant owners. No physical odds update. The direct request authorizes this next bounded step, not a replacement boundary realization.

Fix one native point, a nonnull base conormal tau, and one sufficiently small nonzero h for which the full kernel compression is invertible. Freeze the full independent equations in the same LC/spin normal frame as the [kernel-constraint owner](wedge-kernel-constraint-2026-11-28.md), retaining

    P_tau partial_t u + sum_j P_j partial_j u + C0 u = 0,
    C0 = kappa I + N_Tw,           kappa=1/h.                (1)

The actual N_Tw is retained symbolically; no mass-only substitution, numerical coupling threshold or kappa12 assertion is made. The whole transverse R13 is a frozen coordinate diagnostic, not the actual curved metric fibre. Compact local invertibility supplies the pointwise premise, not a global flat native geometry.

The [retained-symbol owner](wedge-retained-symbol-2026-11-28.md) and [native coupled-sector owner](wedge-coupled-sector-2026-11-28.md) supply:

- Constant complex rank r>0 of P(zeta) on the nonnull open set, including on the invariant imaginary sector; semisimple zero for P_tau.
- Decomposition K=ker P_tau and R=im P_tau, with nondegenerate native pairing on each; dim R=r.
- Pi P_eta Pi=0 for every tangential eta, and invertible M=Pi C0|K for the stated h regime.
- Exact metric/imaginary-connection mixed-Hessian vanishing along the real native germ. Matter decouples at zero matter; epsilon is eliminated by its owned Noether identity **before** freezing.

The last qualification is essential: solutions below satisfy the independent frozen coupled rows and the Noether prolongation of those rows. They are not claimed to solve a separately frozen expanded epsilon equation. [Stationary conjugation](d2-stationary-conjugation-2026-12-19.md) confirms the same native branch and reality identification. The older background is jointly stationary under the fixed-product-regulator premises of [D2 §5](d2-common-functional-2026-12-08.md); later cautious statements allowing a metric residual do not withdraw that scoped result. No unrestricted stationary-background claim is needed here.

## 2. Exact full-pencil reduction

Use fixed kernel/image bases at the frozen point, with Q=I-Pi. Freeze the original independent equations first, then form the algebraic reduction below. This is not a claim that freezing commutes with the variable-coefficient differential Schur composition: derivatives of the inverse and moving projectors in the earlier native reduction cannot generally be frozen away. Let eta be real transverse Fourier frequency, and put Z(eta)=C0+i P_eta. Then

    D=Pi Z i_R,    E=Q Z i_K,    B=Q Z i_R,
    A=P_tau|R,    M=Pi C0 i_K,
    qhat=L(eta) vhat,      L=-M^-1 D,
    partial_t vhat=F(eta) vhat,
    F=-A^-1(B-E M^-1 D).                                  (2)

D,E,B are affine in eta, M and A constant invertible. Thus L has degree at most one and F at most two. This is the owned exact kernel reduction; no field equation is lost. All amplitudes of the imaginary sector are retained. Normal-radical coefficient amplitudes are reconstructed, not identified with the negative differentiation directions.

For the full pencil in kernel/image order,

    det(C0+lambda P_tau+iP_eta)
      = det M det A det(lambda I_R-F(eta)).                 (3)

This equality includes arbitrary off-diagonal lower coefficients, not merely principal terms.

## 3. Why the roots grow at most linearly

Every minor of P(zeta) larger than r vanishes on the complex nonnull open set, hence vanishes identically as a polynomial in zeta. In expanding det(C0+P(zeta)), its degree-k homogeneous part is a sum of k-minors of P(zeta) times complementary minors of C0. Therefore its **total degree in zeta is at most r**, including at null zeta. This reuses the determinant lemma from the kernel-constraint owner; the new extraction uses its whole multivariable degree, not just the leading coefficient on one growing ray.

By(3), the lambda^r coefficient is det M det A, nonzero and independent of eta. Dividing by it gives

    det(lambda I-F)=lambda^r+sum_(j=1)^r a_j(eta) lambda^(r-j),
    degree a_j <= j.                                      (4)

Let s=1+|eta|. Choose finite constants b_j bounding |a_j(eta)|/s^j. Applying the elementary monic-polynomial root bound to lambda/s gives

    |lambda| <= K s,      K=1+max_j b_j.                   (5)

For completeness, if |z|>1+B with B=max b_j, then
`sum_j b_j |z|^(r-j) <= B (|z|^r-1)/(|z|-1) < |z|^r`, excluding a root. Constants depend on the frozen point, h, bases and retained lower matrix; none is numerically certified here.

Quadratic entries of F therefore do **not** imply exp(constant |eta|^2 t) eigenvalue growth in this native class. This does not exclude the already-owned exp(c |eta| t) growth. Eigenvalue bounds alone also do not control a nonnormal propagator, so a further step is required.

## 4. Nonnormal propagator estimate

At each eta take a unitary Schur triangularization F=U(Diag+N)U*, where N is strictly upper triangular. This auxiliary positive norm is only finite-dimensional analysis. No native positive pairing, diagonalizability or uniformly bounded eigenbasis is assumed. Since ||F||<=C s^2 and (5) bounds Diag, ||N||<=C' s^2.

The iterated variation-of-constants expansion around Diag stops after r-1 factors N: any product of r strictly upper-triangular factors with diagonal factors interposed vanishes. Thus, for real t of either sign,

    ||exp(tF)|| <= exp(K s |t|)
                  sum_(j=0)^(r-1) (C' s^2 |t|)^j/j!.      (6)

The same bound holds for complex t with |t|, by integrating along the straight complex segment. For |t|<=T this is at most C_T s^(2(r-1)) exp(K s |t|). Reconstruction adds at most one power of s; any fixed number of normal derivatives adds at most two powers per derivative. These are conservative finite bounds, not optimal losses or physical counts. No continuity of the Schur basis in eta is required for the norm estimate; the original exp(tF(eta)) is a smooth matrix function of eta.

## 5. A declared trace class that really extends

Define the auxiliary Fourier-analytic scale

    A_a^s = {v0: integral exp(2a |eta|) (1+|eta|)^(2s)
                         |vhat0(eta)|^2 d eta < infinity}, a>0.  (7)

The superscript here is a Sobolev weight, unrelated to the frequency bound's s. Take v0 in A_a^s and qhat0=L vhat0. Formula(2) gives the exact solution

    vhat(t)=exp(tF) vhat0,       qhat(t)=L exp(tF) vhat0.     (8)

For |t|<=T and a'>0 with a'+KT<a, (6) implies that (8) and every fixed finite derivative lie in A_a'^s' for any finite s'. The spare exponential absorbs every polynomial weight. Fourier inversion defines a classical solution, analytic in the transverse coordinates and in time on smaller complex collars. Choose conjugate-symmetric Fourier data in a real basis of the imaginary sector to obtain native-real fields; the polynomial matrices have the required conjugation relation. This gives nonzero data (for example conjugate-symmetric compact Fourier data), without supplying a physical state.

Uniqueness holds within this Fourier class by the pointwise finite-dimensional ODE and the algebraic row. Hence, **inside the declared class**, the full value-trace graph for the chosen input class A_a^s is exactly

    { (q0,v0): v0 in A_a^s, qhat0=L vhat0 },                (9)

where q0 belongs at least to A_a^(s-1). This classifies the graph generated by the chosen inputs, not every analytic collar solution. If one insists that q0 and v0 have the identical fixed polynomial weight, additional regularity must be requested; (9) does not silently assert this. With any smaller exponential radius both fields have every finite polynomial weight.

Prescribed finite normal jets must satisfy

    partial_t^j vhat|0=F^j vhat0,
    partial_t^j qhat|0=L F^j vhat0.                        (10)

For analytic value data, these conditions are also sufficient for matching any given finite jets because (8) supplies the extension. Two solutions of the same frozen system with the same compatible full trace glue uniquely across t=0 after shrinking the collar. Crossing-face data must be traces of that same extension; matching at the corner alone is insufficient. Nothing here proves an arbitrary local analytic germ belongs to the global Fourier class(7), or prescribes a remote/exterior boundary value.

This class pays for exponential frequency growth by a decreasing analytic radius. It is **not** an evolution-invariant fixed positive state norm, an unrestricted Sobolev estimate, or an automatic admissibility rule. The earlier frozen growing-packet exclusion stands. Full primitive current transport from the previous run is compatible with reconstruction, but neither that identity nor(8) completes the actual metric/connection boundary problem.

## 6. Controls and next obligation

[Probe](../../tests/program-focus/d2_frozen_trace_probe.py), [certificate](../../lab/process/d2-frozen-trace-certificates.json), [review](../../lab/process/hostile-reviews/2026-12-19-d2-frozen-trace-review.md).

The small exact descriptor control is the already-owned calibration pattern

    [[a,-lambda,0],[lambda,b,-i k],[0,i sigma k,c]],
    a,b,c>0, sigma=+1 or -1.

It has determinant abc-a sigma k^2+c lambda^2, q=-(i sigma k/c)v2, and
`F=[[0,sigma k^2/c-b],[a,0]]`. We verify its full rows, determinant identity, arbitrary-lower-coefficient version, jets, both signs and nilpotent quadratic leading term. A separate matrix `[[0,k^2],[k,0]]` has square k^3 I despite a nilpotent leading quadratic term; it violates (4) and shows that nilpotence alone is insufficient. The scalar heat multiplier also lacks (4). These are controls, not substitute native lower matrices or new action candidates. Native applicability rests on the complete invariant proof and the cited rank/decoupling owners.

The next useful native step is a **variable-coefficient analytic estimate or formal-integrability/trace-extension theorem preserving the actual algebraic reconstruction on the same domain**. Freezing no longer needs another generic analytic-domain control. The real connection/metric block additionally requires its integrated metric constraints; the present invariant imaginary-sector result does not settle that block. Global exterior, positivity and all-clock admission remain UNDETERMINED. No cap is reopened.

The 31 exact controls pass generation and deterministic replay. The T2 specialist accepts the invariant proof and native scope; the review requested the explicit input-class qualification, Q definition and stationary-owner dependency pins, all incorporated. The arbitrary-rank bound and native applicability remain reviewed prose, not a full native matrix computation, Lean proof or external certification. Outcome ESTABLISHED; forecast Brier .105. Counter417→418; LB268→269; active bets unchanged. No scientific matrix-cell/intersection/shrinkage or priority change.

Plain English: compatible boundary data with sufficiently rapid Fourier decay really do extend for a short time in the frozen, metric-decoupled native sector, even though growing modes survive. The cost is decreasing analytic radius, not a positive conserved physical norm. The next step remains propagation with the actual varying coefficients and boundary geometry; this run does not supply that missing domain.
