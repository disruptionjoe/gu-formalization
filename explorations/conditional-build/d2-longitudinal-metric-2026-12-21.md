---
title: The natural longitudinal connection response leaves a spatial metric residual
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 26e2504f69fee752cb773202f699b8490891e53e
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Evaluate the full leading-h original metric residual of the longitudinal connection lift.
actual_delta: ESTABLISHED full leading-h coefficient with three nonzero spatial residuals; actual coupled compensation remains UNDETERMINED.
class_covered: Native zero-matter D2 small-h germ, basic eta, original coordinate metric fibre, homogeneous temporal characters at the existing rational point.
premises:
- explorations/conditional-build/d2-longitudinal-lift-2026-12-21.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Reconstructed-action mixed metric coefficient, not SOURCE, physical gauge reduction or an adopted domain.
kill_condition: No global or physical-class exclusion; a leading coefficient does not classify the full coupled system.
---

# The connection lift still drives three spatial metric rows

**ESTABLISHED:** at the already-owned fibre point
`y*=diag(-1,4,9,16)`, the full leading-h metric response to the exact
longitudinal connection lift has three nonzero coefficients. All are in the
lapse-input column and diagonal spatial-test rows. This is not a frozen
principal-symbol test: the calculation includes all geometric mixed second
variations and retains fibre derivatives.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`;
[method](../../lab/methods/source-native-comparator-routing.md). K95 held, K77
control only. No SOURCE, grade, scientific matrix, ledger, cap, bet, priority
or physical-choice change.

```gu-typed-objects
result: full leading-h original metric residual of a native longitudinal connection response
carrier: ten basic metric tests and four longitudinal metric inputs LAYER=ambient CHIRALITY=N/A
pairing: original weak variational pairing, whole action normalized -ReTr/128 ON=coefficients-per-native-volume
real_structure: real native K95 geometry and own-wedge germ
grading: coupling order and basic temporal derivatives, not physical modes
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: metric residual along an actual connection response MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: full mixed coefficient;
actual_delta: ESTABLISHED full leading coefficient; coupled realization open.

## 1. Frozen test and normalization

[B473](d2-longitudinal-lift-2026-12-21.md) supplies the exact connection
response `w[p]=D_U Tstar`, `Lw+M[p]=0` for homogeneous longitudinal p. It
explicitly leaves the original metric row `A[p]+N[w[p]]` uncomputed.
[Preregistration](../../lab/process/d2-longitudinal-metric-preregistration-2026-12-21.json)
was published at `7d576274c` before calculation, E/R/U=.60/.01/.39.

Use symmetric coordinate tensors E_alpha, with off-diagonal entries both1,
in order `(00,01,02,03,11,12,13,22,23,33)`. The four input columns are
`(00,01,02,03)`. Extract the coefficient with `a=e^(-t)E_alpha` and
`p=e^t E_beta`. These characters are a way of evaluating the constant-base
weak differential coefficients after integration by parts in time. They are
not noncompact admitted test functions or a new boundary prescription.
The claim is at this fixed frequency and fibre point, not all frequencies.

Report the coefficient of h per native volume, with the **whole action**
normalized `-ReTr/128`, as in [own-wedge dynamics §3](wedge-shiab-dynamics-2026-11-27.md).
Multiplication by a common nonzero action normalization changes signs/scales,
not the cancellation question.

## 2. Why the full leading calculation reduces to curvature

The owned normalized action begins

    <T,T>/(2h)+<T,J>+(1/2)<T,PT>+cubic(T),  J=-Einstein_G.

At order h, the connection equation is algebraic: `T=h(-J)+O(h²)`.
The derivative term begins at h² and the cubic at h³. Eliminating only this
leading algebraic coefficient gives `-h<J,J>/2`. The owner's indefinite
trace pairing gives

    <J,J>=-[Ric_AB Ric^AB+(5/2)R²].

Thus the exact order-h density to differentiate is

    L1=(1/2)[tr((G^-1 Ric)^2)+(5/2)(tr(G^-1 Ric))²] dmu_G.       (1)

This is a coefficient identity, not a finite-h connection inverse. For the
mixed input used here, B473's naturality supplies
`w1[p]=delta_p(-J)`. The eliminated algebraic connection row is identically
zero at its solution, so differentiating its first metric variation gives
precisely the original order-h row tested against `(a,0)` along `(p,w)`.
No derivative of the solution map in the test a is needed to adopt a new
connection domain.

The connection variation's boundary potential is quadratic in T and deltaT,
hence O(h²) for this substitution. This does **not** discard the metric/reference
boundary potential, which can start at h. Instead we differentiate (1) in
its original coordinate form and perform **no fibre integration by parts**.
The `b_ap`, `Theta_ap`, `S_ap` content of the primitive weak Hessian is thereby
retained through the full metric/curvature second derivative.

## 3. Exact coordinate assembly and result

Construct the original metric

    G=Q^T diag(y,K_y) Q,
    Q=[[I,0],[-C,I]], C_mu=Gamma_mu^T y+y Gamma_mu,
    K_y(v,z)=tr(y^-1 v y^-1 z)-(1/2)tr(y^-1 v)tr(y^-1 z).

Use `g=eta+epsilon a+delta p`, with epsilon²=delta²=0, retaining their mixed
coefficient. Compute all first and second ambient coordinate derivatives
of G. This includes basic metric time derivatives through order3, both
fibre derivatives of K, mixed time/fibre derivatives, and the nonlinear
inverse/connection terms. `det Q=1` proves the volume has no basic-metric
variation at fixed y; its omission from the mixed derivative is exact.

The probe constructs Christoffel coefficients and their derivatives, then
contracts the full Ricci tensor. It does not identify G with g, replace y
by the section, freeze the geometric second chain or use a positive norm.

The 10-by-4 matrix has only these nonzero entries:

| Metric test row | Input column | Coefficient of h per native volume |
|---|---|---:|
|11|00|297/64|
|22|00|11/2|
|33|00|1485/256|

All other37 entries vanish in this declared test. In particular, all four
longitudinal test rows vanish at this order, but this does not imply the
spatial rows vanish. Nor do the zero shift columns establish exact shift
solutions at finite coupling.

This explains why solving the connection response is insufficient: the lapse
input still drives spatial metric equations. Treating the flat natural family
as a full regulated gauge family would miss this response.

## 4. Integration and continuation ceiling

The reported point is the already-owned center of ordinary shrinking fibre
regulators. The 11/00 coefficient is smooth and positive at the center, so
its integral with the original positive volume density is nonzero on every
sufficiently small ordinary neighborhood there. This is a continuity
consequence, not an evaluated integral for an arbitrary fixed large region.

For each such fixed compact regulator, analytic dependence of the owned
branch and its natural response gives the original integrated coefficient
`h c_V+O(h²)`, with `c_V!=0`; hence it remains nonzero for sufficiently small
nonzero h. No numerical h/R threshold or claim at h=1/12 is supplied.
This statement concerns this response coefficient only. It does not exclude
a compensating spatial metric response or a different homogeneous connection
correction, both of which remain available in the coupled problem.

The native next step is to solve for that compensation with the original
lower terms and domain, using the existing six-spatial coefficient only
within its established scope. An invertible formal fourth-order coefficient
is not yet an actual coupled inverse. Full L1/L2 remains UNDETERMINED.

## 5. Verification and bookkeeping

[Probe](../../tests/program-focus/d2_longitudinal_metric_probe.py),
[certificate](../../lab/process/d2-longitudinal-metric-certificates.json),
[review](../../lab/process/hostile-reviews/2026-12-21-d2-longitudinal-metric-review.md).
Nine grouped exact controls cover all40 background curvature identities, inverse and connection traces, independently reversed Ricci entries and raised-index contraction; separate symbolic fibre and Christoffel derivatives test the jet assembly. Omitting mixed geometry changes the nonzero coefficient, detecting a missing second chain. An indentation error during helper extraction and an initially wrong control expectation for a mixed Christoffel entry were corrected before certification; neither changed the scientific matrix. T2 read-only review accepted the leading elimination, boundary scope and continuity argument, conditional on the successful enhanced replay. No Lean or
external certification is claimed.

Eight full U01 obligations remain. U03 follow-ups deferred; E1 unspent/not
ready. No scientific matrix/ledger movement. Counter474->475, LB311->312, both bets15/24 unchanged. Forecast outcome ESTABLISHED, Brier .3122. LC475 retains precedence.
