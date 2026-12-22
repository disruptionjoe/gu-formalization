---
title: Exact longitudinal metric response in the native connection kernel
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 5f48b40a92c2300442013a3106ef91c33caaf230
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Authenticate an arbitrary-time native response in the four remaining metric directions, beyond fixed-frequency rank.
actual_delta: ESTABLISHED exact flat-metric connection family, dt-legged linear response and reduced image forcing cancellation; original metric residual remains UNDETERMINED.
class_covered: Zero-matter small-h own-wedge branch, homogeneous flat lapse/shift base metrics, local natural spin transport, fixed original fibre regulator, tangent at eta.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md
- explorations/conditional-build/d2-temporal-response-2026-12-21.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
source_bridge:
  status: conditional
  reason: Exact reconstructed-action connection response and original weak residual; not physical gauge equivalence or a SOURCE result.
kill_condition: No metric-stationarity, coupled-domain or physical-class exclusion follows from the connection identity.
---

# Four metric directions have a local connection response without an evolution inverse

**ESTABLISHED:** arbitrary analytic homogeneous lapse/shift variations at eta have an exact native connection response

    w[p]=D_U Tstar,       L w[p]+M[p]=0,
    P_dt w[p]=0,         Mtilde[p]=0.                    (1)

The response lies entirely in the normal kernel; it is supplied by the exact algebraic kernel reconstruction. It depends on one time derivative of p, not a harmonic inverse or a formal normal expansion. The identity holds with the actual lower terms at each sufficiently small fixed nonzero h.

A finite nonlinear flat-metric family behind (1) solves the full **connection** equation. **UNDETERMINED:** its original fibre-integrated metric equation. That remaining equation is retained below, together with an exact mixed boundary identity. Connection covariance does not establish all-ten-row stationarity, physical gauge freedom or full L1/L2.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 control only. No scientific matrix, ledger verdict, SOURCE, grade, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: exact longitudinal metric-to-connection response and retained metric boundary functional
carrier: basic homogeneous metric variations and native real connection one-forms LAYER=ambient CHIRALITY=N/A
pairing: original real trace/top-form variational dual ON=local-fields-and-fixed-fibre-regulator
real_structure: native primary-minus coefficient class under the continuous local spin lift
grading: normal kernel/image and primitive derivative order, not physical gauge reduction
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: actual local connection response MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: arbitrary-time response; actual_delta: ESTABLISHED connection identity, metric closure open.

## 1. Why this is the next test

B473 follows [B472](d2-shrinking-normal-2026-12-21.md), which put the six-spatial formal coefficient on the actual connection domain. [B454](d2-temporal-response-2026-12-21.md) already owns rank ten at selected frequencies, including four longitudinal rows. [B458](d2-quantitative-harmonics-2026-12-21.md) already owns stationary exact coupled families. Neither is repeated as new science.

The new question is whether longitudinal metric forcing needs a connection evolution inverse at all. The full lower Schur matrix is not exported by the existing probes. Instead, B454's pointwise shear and the owned full affine invariance suggest an exact all-time response. [Preregistration](../../lab/process/d2-longitudinal-lift-preregistration-2026-12-21.json), published at `c002f2e99`, fixes this test before computation: E/R/U=.70/.01/.29, readiness-informed, one attempt, at most60 exact controls. No global Ward/Legendre, generator or capped exterior calculation is performed.

## 2. A finite flat family and its natural lift

Write

    g=-N(t)^2 dt²+sum_i(dx^i+b_i(t)dt)²,    N(t)>0.

Thus gij=deltaij, g0i=bi and g00=|b|²-N². Define locally

    phi(t,x)=(tau(t),x+f(t)),   tau'=N,   f'=b,
    J=d phi=[[N,0],[b,I3]].

Then g=phi*eta, det g=-N², and the only nonzero base connection matrix is

    Gamma0=J^-1 J',
    (Gamma0)^0_0=N'/N,
    (Gamma0)^i_0=b_i'-b_i N'/N.                         (2)

Every other column and every Gamma_i for i=1,2,3 vanishes. The curvature is zero, even when N and b vary. This family supplies all homogeneous longitudinal tangent components p00,p0i at eta while holding pij=0.

The metric-bundle lift is Phi(x,y)=(phi(x),J^-T y J^-1). Set

    C0=Gamma0^t y+y Gamma0,
    Q_Gamma=[[I4,0],[-C,I10]],    C has only column0=C0.

At a fixed point, let F_J be the derivative of the affine bundle map with this same J and translation chosen to agree with phi at that point. Direct differentiation gives the full tangent-map identity

    d Phi=F_J Q_Gamma.                                  (3)

In particular partial_t(J^-T y J^-1)=-J^-T C0 J^-1. The minus sign is essential. Formula(3) includes the vertical derivative of the Jacobian; replacing d Phi by its frozen affine part would lose precisely the response being tested.

## 3. Cancel the affine part, including its spin adapter

The [homogeneous owner §§A1–A3](source-action-homogeneous-analytic-vacuum-2026-11-25.md) and [own-wedge owner §2](wedge-shiab-dynamics-2026-11-27.md#2-actual-native-stationary-branch) establish that Tstar(h) is invariant under the connected affine action on the constant-reference geometry. This is invariance of the transported section, not merely covariance of a family or invariance under translations alone. The geometry depends on the flat base connection; g0 itself need not be fixed by every affine Jacobian.

Let e0(y) be the owned local block-adapted coframe for the constant-reference ambient metric. For the frozen affine map there is an orthogonal adapter R_J satisfying

    e0(y') F_J=R_J e0(y).

Together with(3), this gives

    e0(y') d Phi=R_J e0(y) Q_Gamma=R_J e_Gamma(y).

Use its continuous local spin lift. The R_J action, the evaluation at y', and the Clifford-index action cancel by the **full affine invariance** of Tstar. Consequently the pulled field T_g=Phi* Tstar has the same matrix-valued adapted coefficients as Tstar:

    Tstar=sum_A tau_A(y,h) e0^A(y),
    T_g=sum_A tau_A(y,h) e_Gamma^A(y),
    e_Gamma=e0 Q_Gamma.                                 (4)

This proves the cancellation beyond the normalized-point J=I calculation. It does not identify spin frames by fiat.

The native connection equation is natural under this lift: Hodge, Clifford insertion, spin-LC connection, exterior derivative and ordered products all transport together. Hence

    E_T(g,T_g)=0                                         (5)

exactly. This is an actual nonlinear connection family, local in the same analytic category as Tstar. Zero matter and bars remain zero. Restrict to a common compact chart and sufficiently small perturbations when fixed-domain estimates are wanted. No integration or harmonic summation is used in(4)–(5).

The fixed fibre regulator is **not** carried into itself by a general time-dependent J. Equation(5) is pointwise and unaffected by that fact; stationarity of the regulated metric functional cannot be inferred from it.

## 4. Exact linear response and kernel reduction

Linearize(2) at N=1,b=0 with longitudinal metric perturbation p(t). Then

    delta Gamma0=v_Gamma tensor dt,
    v_Gamma=(-p00'/2,p01',p02',p03'),
    U=e0(delta Q)e0^-1,
    w[p]=sum_A tau_A delta e^A = D_U Tstar.              (6)

There is no extra zeroth-order p term: it has already cancelled in the affine step. The resulting identities are identities of finite-order differential coefficients. Since analytic polynomials realize arbitrary finite jets at a point, these identities also hold for smooth p. The compactly supported tests in §5 use this smooth extension; no nonzero compactly supported analytic function is assumed. The response has only a dt **form leg**, though its Clifford coefficients need not be scalar. The native symbol is P_dt w=-W^-1{Theta,dt wedge w}; therefore P_dt w=0 without a spectral argument.

Differentiating(5) supplies Lw+M[p]=0 with all frame, Hodge, reference and background terms retained. Since w is a fixed smooth fibre coefficient times p'(t), P_dt annihilates its p'' term. For homogeneous inputs all base-spatial derivatives vanish. Thus the actual longitudinal connection source M[p] is of time order at most1. Any apparent higher time derivatives in the separate primitive formulas cancel in this class.

Let Pi project onto the normal kernel and Q=I-Pi. The [exact kernel owner](d2-kernel-lower-2026-12-16.md) gives an invertible algebraic C_h for the fixed small-h chart. With r=Qw=0 its equation is C_h q+Pi M[p]=0. The particular solution(6) therefore obeys

    q=-C_h^-1 Pi M[p]=w[p],
    Mtilde[p]=Q(M[p]+Lw[p])=0.                          (7)

This is an exact reduction identity, not only cancellation of the leading symbol. No choice of homogeneous connection solution has been silently set by a physical boundary law: (6) is one specific local particular response. All other responses differ from it by a homogeneous connection solution.

On a fixed compact chart, ||w[p]||_(C^m)<=C_(m,h)||p||_(C^{m+1}). For a single temporal character the coefficient grows at most linearly in its frequency. This is a bound for these four forcing directions only; it does not improve the ten-row metric correction inverse of B458.

## 5. The original metric residual and its boundary identity

Write A[p] for the original metric-metric linearization and N[v] for its mixed connection response, with the fixed fibre integration and all face contributions retained. The remaining ten-component equation for(6) is

    R_g[p]=A[p]+N[w[p]].                                (8)

Equation(8) has not been evaluated as zero. Its exact weak definition is the [primitive Hessian, equation11](d2-primitive-blocks-2026-12-12.md#3-bosonic-weak-blocks): for any basic compact test a, evaluate H_B((a,0),(p,w[p])). This retains b_ap, Theta_ap and S_ap as well as mixed terms. Neither the connection equation nor the affine cancellation removes these second metric variations. The finite nonlinear family similarly still requires E_g(g,T_g)=0 in the original test class.

There is an exact useful check on boundary accounting. Use the connection boundary potential from [own-wedge variation §2](wedge-shiab-action-recheck-2026-11-27.md):

    theta_T(v)=(1/2) tr[v(Theta T-T Theta)],

with the same common real trace normalization and induced orientation as the action. All variations below hold the displayed tangent arguments fixed in the primitive trivialization. At the background, differentiating the first variation in g and then in T gives

    integral_X p N[v] = <v,M[p]> + integral_(X times boundary V) delta_p theta_T(v). (9)

The pairing <v,z> includes the native Hodge/top-form identification W. For (9)–(11), take v,p,w spatially homogeneous and p compactly supported in time. Evaluate per unit base-spatial volume on a rectangular box: opposite spatial-face terms cancel by spatial constancy, while the time-face terms vanish. This is a local identity, not a physical periodic boundary condition. The original metric row itself retains its definition on arbitrary compact base tests. Equality of the two connection Hessian variations gives

    <v,Lw>-<w,Lv>
      =integral_boundary [delta_v theta_T(w)-delta_w theta_T(v)].       (10)

For an actual spatially homogeneous connection tangent satisfying Lv=0, insert M[p]=-Lw into(9):

    integral_X p N[v]
      =integral_boundary [delta_p theta_T(v)
                           +delta_w theta_T(v)-delta_v theta_T(w)].   (11)

The three explicit variations are respectively

    (1/2)tr[v(Theta_p T-T Theta_p)],
    (1/2)tr[v(Theta w-w Theta)],
    (1/2)tr[w(Theta v-v Theta)].

This is a local mixed-variation Green identity, not a new conserved charge, global Ward classification or boundary law. It explains why the zero reduced-image source in(7) does not force B454's four nonzero metric-response rows to disappear: the original pairing retains the boundary term in(11).

An exact scalar control uses I=(1/2)integral(T_y+g_t)^2 on y in[0,1], v=ty, w=-y p_t and p=t²(1-t)². Both v and w solve the homogeneous connection equation. The two sides of(11) equal -1/30. Dropping the face or reversing its sign fails. This checks the boundary algebra; it is not a native D2 coefficient certificate.

## 6. Verification and remaining work

[Probe](../../tests/program-focus/d2_longitudinal_lift_probe.py), [certificate](../../lab/process/d2-longitudinal-lift-certificates.json), [T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-longitudinal-lift-review.md). Twenty-four exact controls check the nonlinear flat geometry, full tangent factorization, four shears and boundary signs. A scalar-versus-zero-matrix coding mismatch in the curvature control was corrected before certificate generation; no scientific criterion changed. Affine/spin naturality and equation(7) are the written proof, not a numerical PDE solve. No Lean or external certification claimed.

Outcome ESTABLISHED for the exact response and retained residual; Brier .1742. Counter473->474, LB310->311; both bets15/24 unchanged, LC475 next. Eight full U01 obligations remain, zero additions/closures; U03 follow-ups deferred; E1 unspent/not ready. No scientific matrix or ledger movement.

The next native discriminator is the **actual residual(8), including its coupling to the six spatial metric directions and the original faces**, or a full all-ten-row coupled construction using this exact response. Merely recomputing its kernel rank or treating it as a gauge quotient would not advance L1/L2.
