---
title: Complete two-term mean residual excites a faster growing branch
status: exploration
doc_type: structural-result
created: '2026-12-09'
program_target: LB-CLASS residual-to-state requirements
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Derive the growing residual-moment criterion and test cancellation after retaining all owned two-term mean residual contributions.
actual_delta: ESTABLISHED complete retained mean residual has nonzero weighted moments at rates6 and sqrt3. Full nonlinear error feedback remains UNDETERMINED.
class_covered: Constant growing descriptor blocks with slowly varying cubic/quartic residual; frozen K95 kappa12 printed specialization at original p/m resonant data, complete owned epsilonU+epsilon2V approximation and zero initial frozen correction. No full nonlinear error estimate or physical state selected.
premises:
- lab/process/mean-residual-preregistration.json
- explorations/conditional-build/mean-preparation-2026-12-09.md
- explorations/conditional-build/bet-mass-gap-resonant-complement-2026-12-04.md
- explorations/conditional-build/mean-source-2026-12-08.md
source_bridge:
  status: conditional
  reason: The frozen printed K95, resonant approximation and auxiliary norm are not a common SOURCE-selected physical realization. The structural residual lemma does not supply the missing nonlinear error estimate.
kill_condition: Only the stated residual coefficient and transfer criterion; no SOURCE, action-class, bet or nonlinear stability kill.
---

# The complete retained residual changes the dominant mean branch

program_target: LB-CLASS
tier: T2
expected_delta: Replace the isolated mean source by the complete residual already supplied by the two-term approximation.
actual_delta: Nonzero rate6 and rate-sqrt3 weighted moments; full error dynamics still UNDETERMINED.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). No physical energy, detector, preparation law or quantum mass-gap claim. The elementary residual-moment theorem is derived here for the stated class; no LC result is promoted to a scientific matrix or ledger row.

```gu-typed-objects
result: complete two-term mean residual and growing-mode weighted moment
carrier: general finite growing temporal blocks; native E229376 zero spatial output with finite required jets of the full leading resonant flow LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: auxiliary coefficient l1 and inherited weighted amplitude topology, not physical energy ON=residual_coefficients
real_structure: opposite Fourier labels paired by coefficient conjugation; no physical star selected
grading: epsilon order, slow-time derivative order and temporal branch; no particle grading
action_owner: source-print -- frozen low-Phi endpoint, not own-wedge or completed fermion action
target: residual projected to growing temporal block and frozen linear response MAP-TYPE=homomorphism
```

## 1. Fixed question and ownership

[Preregistration](../../lab/process/mean-residual-preregistration.json) at `151bab62e` fixes the existing p/m data, the full complementary V and all growing projections. E/R/U=.55/.25/.20 asks whether a growing coefficient survives all **owned two-term residual** contributions at this jet order. It does not forecast full nonlinear growth. Counter316 is regular LB-CLASS; no LC or D/E wave is used. The common physical state/boundary realization remains gated.

The [previous mean preparation](mean-preparation-2026-12-09.md) treated the source from U alone and explicitly left same-order terms open. The [complement owner](bet-mass-gap-resonant-complement-2026-12-04.md) supplies them already. We reuse its exact two-term approximation, not a new action, norm, polarization or guessed cancellation. No novelty is claimed for variation of constants, reduced inverses or Taylor remainder estimates.

## 2. Structural residual-moment criterion

Consider any fixed growing block with lambda>0 and zero initial correction,

    e'=lambda e+lambda r_epsilon(t)/12,
    r_epsilon(t)=epsilon^3 r3(epsilon t)+epsilon^4 r4(epsilon t).

The factor12 is a normalization; the same argument applies with any fixed nonzero mass coefficient. Let A=r3(0), B=r3'(0), C=r4(0). Variation of constants gives exactly

    e(t)=lambda/12 exp(lambda t) integral_0^t exp(-lambda s)r_epsilon(s)ds. (1)

For C2 r3 and C1 r4 on a fixed slow interval [0,tau*],

    e(t)=epsilon^3 A/12 [exp(lambda t)-1]
       +epsilon^4 B/(12lambda)[exp(lambda t)-1-lambda t]
       +epsilon^4 C/12 [exp(lambda t)-1]+R(t),                     (2)

where, for epsilon t<=tau*,

    ||R(t)|| <= epsilon^5 exp(lambda t)
           [sup||r3''||/(12lambda^2)+sup||r4'||/(12lambda)].       (3)

This follows from the first two exponential moments, not eigenvalues alone. In particular, when A=0 the leading exponential coefficient is

    S=B+lambda C,                                                (4)

not B alone. At t=(c/lambda)log(1/epsilon), c>0 fixed,

    e(t)/epsilon^(4-c) -> S/(12lambda).

A nonzero S proves this frozen response has a growing contribution. S=0 cancels that coefficient only; the remaining polynomial term and higher jets need separate analysis. The exact scalar control C=-B/lambda gives e=-epsilon^4 B t/12 when A=0, demonstrating why term-by-term signs are insufficient. This is not a full nonlinear solution-error theorem.

## 3. Retain the complete native two-term residual

Write the frozen printed equation as

    (12+P(d))A+H(A,A)=0, H(X,Y)=Phi(X wedge Y),
    A_app=epsilon U(tau)+epsilon^2 V(tau), tau=epsilon t.

Fast Fourier labels are z=(n,l) with k=np+lm, p=(27/2,21/2,6), m=(-9,-3,-6) on legs0,4,5. The complete leading amplitude flow U is the owned one. Its complementary/off-shell V is fixed by

    L_k V_k=-T U'_k-H(U,U)_k,  T=P(dt), L_k=12+P(ik),
    Pi_k V_k=0 on resonant labels; full inverse off resonance.

The native residual is exactly

    Res(A_app)=epsilon^3 R3+epsilon^4 R4,
    R3=T V'+B(U,V), R4=H(V,V), B(U,V)=H(U,V)+H(V,U).             (5)

Every spatial convolution is retained before taking its zero output. The slow derivative in V is essential; replacing V by a purely algebraic inverse of H(U,U) is not the owned approximation.

At tau0 the exact nonzero support of V is

    0, +(p+m), -(p+m), +(p-m), -(p-m).

All other quadratic input sums, including the two self-pairs, are included in the calculation and give zero. This is a finite initial-jet fact, **not** an invariant five-mode truncation. U' initially occupies only ±(p+m). To compute the mean R3'(0), only V' at ±p and ±m is additionally needed. Their sources use the full native U'' there, including the nonparallel return polarization. Newly generated modes with zero initial coefficient cannot contribute to these particular contractions. The independent Q'' control agrees with the complete mean-source owner.

The probe verifies every solved native row, resonant source solvability and zero complementary projection, coefficient conjugation, and the previously owned forward V coefficient. The zero-frequency inverse remains I/12; no nilpotent or lower term is discarded. Thus

    R3_0(0)=0,
    R3_0'(0)=-T Q''(0)/12+B(U',V)_0+B(U,V')_0,
    R4_0(0)=H(V,V)_0.                                          (6)

Subscript0 denotes zero spatial output, not the generalized-zero temporal projector.

## 4. Exact projections: a previously silent faster branch

Use the same all19 squared projectors and all12 growing projectors G_a as in the prior note, with lambda_a=6/sqrt(-a), a=-1,...,-12. Set

    A_a=G_a R3_0(0), B_a=G_a R3_0'(0), C_a=G_a R4_0(0),
    S_a=B_a+lambda_a C_a.

Every A_a is zero. Exactly two S_a are nonzero: a=-1 and a=-12. The full sparse vectors are in the certificate; the following components fix nonzero witnesses and normalization.

| Branch | Rate | Component | B_a | C_a | S_a |
|---|---|---|---|---|---|
| a=-1 | 6 | theta4 gamma5 | -1306368/31 | 157452960/4619 | 750068928/4619 |
| a=-12 | sqrt3 | theta1 gamma1 | -3610240 sqrt3/403 | 10570265982426662/277357093 | 10567781303341222 sqrt3/277357093 |

For the fast branch the entire vector is a scalar times

    E=theta4(gamma5+gamma05)-theta5(gamma4+gamma04), T E=-2E.

The isolated slow-source term -TQ''/12 has no a=-1 component. Its new cubic-jet contributions are

    [G_-1 B(U',V)_0]_(theta4 gamma5)=-918000/31,
    [G_-1 B(U,V')_0]_(theta4 gamma5)=-12528.

The correction self-coupling supplies C_-1. Their weighted sum does **not** cancel. The exact fastest-branch leading frozen-response coefficient on this component is

    S_-1/(12lambda_-1)=10417624/4619.

Thus at t=(c/6)log(1/epsilon), its response divided by epsilon^(4-c) tends to this nonzero coefficient. The earlier sqrt3 response was not the fastest growing projection once the complete two-term residual was included. These are auxiliary coefficient statements; no physical timescale calibration or literal detector is claimed.

The native regularity condition for(3) is inherited from the complement owner: take its smooth local leading flow with the declared weight sufficient for the finite39-weight inverse loss, rho>=(s+39)log(phi)+(1/2)log(R0), s>=0. Finite-support initial data belong to every such fixed space. The bounded quadratic flow is smooth there; the fixed linear inverse maps and bilinear products supply the required finite derivatives of the mean residual. The interval and constants depend on this weight. No uniform physical lifespan, convergence of an all-orders expansion or fitted norm is inferred. The proof uses a compact subinterval of that local interval.

## 5. The actual error equation still matters

If an exact solution A=A_app+e exists on a common domain, subtraction gives

    (12+P(d))e=-Res(A_app)-B(A_app,e)-H(e,e).                  (7)

Equation(1) applied to Res alone freezes the last two terms. Even if e starts at zero, other residual components can first produce an order-epsilon^3 correction. Its coupling with epsilon U then contributes at order-epsilon^4 to the mean, **the same order tested here**. A third-order correction or a supplied nonlinear error theorem is therefore not optional for a full stability verdict. It may change or cancel S_a. Nothing in this note proves that it does or does not.

This makes the next missing computation precise: solve the order-epsilon^3 all-row error/third-order correction with a declared compatible trace, then include its mean return B(U,e3) at order epsilon4. If such a trace cannot be supplied from the owned realization, record that exact preparation/domain input once. Do not replace it with another root scan, isolated source or residual-size estimate. A source-selected boundary/current and physical state remain separate requirements.

## 6. Outcomes

| Question | Three-state outcome |
|---|---|
| General growing residual-moment criterion with conditional smooth-source bound | ESTABLISHED |
| Complete native two-term mean residual jet and all-row correction identities | ESTABLISHED |
| Cancellation of all growing coefficients at this order | RULED OUT for the retained residual; rate6 and sqrt3 coefficients survive |
| Frozen linear response on the inherited sufficiently regular local source class | ESTABLISHED with remainder(3) |
| Full nonlinear error, saturation, stable background or quantum mass gap | UNDETERMINED; mean return from the error is not yet computed |

This is a regular structural run, not a MASS-GAP budget extension or LC promotion. No scientific matrix-cell, SOURCE verdict, ledger grade, pillar, choice, packet cap or priority changes. The empty-cancellation case was allowed in advance; no input pair, inverse, subspace or norm was adjusted after the coefficients were observed.

Plain English: keeping the terms omitted by the isolated-source test changes the answer materially. They do not cancel growth; they also reach the fastest homogeneous branch in the owned linear operator. But this is still the residual driving a frozen correction, not the complete nonlinear error. The next question is sharply located in one return term: does the correction generated elsewhere feed back to cancel this mean coefficient? That is the useful test before drawing a stability conclusion.

## Verification and accounting

[Probe](../../tests/program-focus/mean_residual_probe.py), [certificate](../../lab/process/mean-residual-certificates.json), [limited Lean](../../Lean/GUFormalization/MeanResidual.lean), [internal T2 review](../../lab/process/hostile-reviews/mean-residual-2026-12-09.md). Native generation and fresh replay pass112 assertions, including all solved rows, complementary conditions, coefficient conjugation, prior independent jet/control values, all growing projections and scalar variation of constants. Four Lean cores check rational coefficient identities and elementary cancellation implications; the full native operator and analytic remainder proof are not Lean-certified.

Forecast ESTABLISHED has multiclass Brier .305, attempt1 for this complete residual question; no historical attempt count imputed. Counter316→317 and LB192→193. All bets, D/E packet caps, scientific matrix cells, SOURCE, grades, priorities and physical choices unchanged. Next regular dispatch follows existing selection; LC remains due319.
