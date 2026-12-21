---
title: Native two-clock tangential terms are nonzero and fail the shared-flag test
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 8769a8ccd2cdef47864333e0faddf6df131f32d8
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide native quadratic nonvanishing and the proposed mixed principal flag criterion.
actual_delta: ESTABLISHED native actual small-h quadratic tangential nonvanishing and exact mixed flag diagnostic; full L1/L2 UNDETERMINED.
class_covered: Same D2 real zero-matter small-h branch and local two-clock SO2 receiver; native principal seed modules, full receiver inverse used only through its proved small-h limit.
premises:
- explorations/conditional-build/d2-two-clock-2026-12-21.md
- explorations/conditional-build/d2-clock-compatibility-2026-12-21.md
- explorations/conditional-build/d2-clock-analytic-2026-12-20.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
source_bridge:
  status: conditional
  reason: Native D2 local principal and actual small-h coefficient test, not a physical domain, nonlinear solution or SOURCE result.
kill_condition: No full L1/L2 or solution-domain kill; failed shared-flag criterion concerns only the proposed extension of the one-clock estimate.
---

# The nonlinear correction really has mixed tangential structure

**ESTABLISHED:** B444's native quadratic tangential coefficient is nonzero for sufficiently small nonzero h. On an exact real SO2-fixed seed module, its leading coefficient has rank4 and sends a declared image input to -44 e6 gamma6. A second exact calculation gives a nonzero mixed kernel map, so the particular shared principal flag proposed to reuse the one-clock estimate fails its necessary condition.

**UNDETERMINED:** an alternative mixed-direction estimate, the actual forced PDE solution, integrated second-order metric compatibility and full L1/L2. Nonzero nilpotent coefficients do not establish ill-posedness or growth. The constant-rank identity and directional square-zero symbols remain valid. Eight U01 obligations stay open; U03 deferred and E1 unspent.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. These are native D2 coefficients. A small inverse matrix used as a control is not substituted for the actual operator. K95 held; K77 unused control. No SOURCE, grade, scientific matrix-cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: native real two-clock principal witnesses and small-h coefficient persistence
carrier: SO2-fixed primary-minus connection one-forms, finite principal seed modules inside the full receiver LAYER=ambient CHIRALITY=N/A
pairing: native Hodge identification, inverse DeWitt conormal pairing ON=connection-fields-and-fibre-covectors
real_structure: real Clifford grades1/2 modulo4
grading: normal kernel/image; no physical gauge or particle grading
action_owner: repository-construction -- unchanged D2 zero-matter own-wedge germ
target: quadratic tangential coefficient and proposed common principal flag MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: actual native second tangential term and mixed flag diagnostic; actual_delta: ESTABLISHED native nonvanishing and mixed criterion failure.

## 1. Selection and declared test

B445/LB290 follows [B444](d2-two-clock-2026-12-21.md), which deliberately left native nonvanishing unproved. [B433](d2-clock-analytic-2026-12-20.md) supplied a one-clock flag and actual analytic estimate; [B429](d2-clock-quadratic-2026-12-20.md) supplied an imaginary one-clock principal seed witness. Neither answers this real, two-fibre-direction test. B437's real adapted frame and B444's source receiver make it ready. Existing source owners were checked; no new idea-capture work replaces the native continuation.

[Preregistration](../../lab/process/d2-two-clock-symbol-preregistration-2026-12-21.json) published at `bdc31db70` before new computation: E/R/U=.55/0/.45. The registered criterion resolves the coefficient and flag test; either flag outcome is informative. Deterministic seed e0 gamma0; first close P1,P6, then P1,P6,P2+P9. Maximum128 basis vectors and1200 symbol applications. No alternative seeds or action tuning. Actual usage204 applications, below both caps. Observer/readout premise: auxiliary same-action orbit coordinates, no adopted physical observer or readout.

## 2. Authenticate the two tangents in the native frame

At y0=eta use base coordinates0,1,2,3 with signature(-,+,+,+); the residual SO2 rotates2,3. Write d_aa for the metric-component covector dh_aa and d_01=dh_01. A convenient fibre coframe includes

    n1=sqrt2 d_00,
    n2=(d_11+d_22+d_33-3d_00)/sqrt6,
    n6=sqrt2 d_01,
    n9=(2d_11-d_22-d_33)/sqrt6.                         (1)

Their inverse-DeWitt pairing is diag(+1,-1,-1,+1). All are SO2-fixed. The remaining adapted directions complete the B437 signature

    (-,+,-,+,+,+,-,-,-,+,+,+,+,+).

Index0 is the base clock,1 the positive fibre normal,2 the scalar,3–5 the spatial base vector,6–8 tilts,9–13 the spatial spin2 block. Choose its axial diagonal direction as9. This is a declared orthonormal basis within that block, not a different construction.

To see the two-clock origin, use ell1=dt and ell2=dt+beta dx1, beta nonzero and small. At eta,

    dQ11=-d_00,
    d(Q12-Q11)=beta d_01,
    d log(-det Q)=d_00-d_11=-sqrt(2/3)(n2+n9).          (2)

Thus P6 is a nonzero normalization of a genuine tangential conormal, and P2+P9 is a nonzero normalization of the null determinant differential. Both are orthogonal to the positive normal n1. Unlike choosing a diagonal Gram pair as the incoming coordinates, this uses two individually timelike clocks. The seed e0 gamma0 is fixed by SO2 and has real allowed grade1.

## 3. Exact real principal modules and actual nonvanishing

Use the inherited native symbol, with eta_j the adapted signs,

    (P_j t)_a = -sum_(b != a,j) eta_j eta_b
                       {gamma_a gamma_j gamma_b,t_b},
    (P_j t)_j=0.                                      (3)

The sparse Clifford producer and normal Hodge convention are those of the [real clock owner](d2-clock-compatibility-2026-12-21.md). Every declared generator is SO2-invariant, so repeated principal applications to the seed stay in the full real SO2 receiver. Exact row reduction closes the P1,P6 seed module at dimension12. Put A=P1, B=P6; zero of A is semisimple on this module. Let Pi be its kernel projector along its image, Q=I-Pi and G the group inverse of A. Then

    AG=GA=Q,   G Pi=Pi G=0.

These are restrictions of the full native operators: the finite module is A-invariant, and its projector/group inverse are polynomials in A on the finite ambient spectrum. No lower-term closure is asserted.

The exact composite

    S=G B Pi B Q

has rank4 on this12-dimensional module and S²=0. With v=e0 gamma0 and w=A v,

    S w = -44 e6 gamma6.                              (4)

The certificate stores w and all sparse basis values. Its normalization is exactly(3), not a fitted scalar. This is a native nonzero witness, not the auxiliary cross-product control of B444.

On the full actual receiver, using the declared unit normal n1 and unit tilt n6, the eliminated normal generator has quadratic tangential coefficient

    F2(h)=G B C_h^-1 Pi B Q,
    C_h=h^-1 I+G_actual+O(h),

where C_h^-1 acts on the full kernel. B444's literal coordinate s=-Q11 has ds=n1/sqrt2 at y0, so its coordinate generator has the corresponding nonzero normal scaling; the nonvanishing and flag conclusions are unchanged. The kernel-lower owner proves C_h^-1/h -> I locally; hence F2(h)w/h -> S w. By(4), F2(h) is nonzero at y0 for sufficiently small nonzero h, and locally nearby by continuity. The sign is for the solved normal generator; on the left-hand Schur PDE the coefficient has the opposite sign.

We have **not** replaced C_h^-1 by its restriction to this principal module, nor computed all its entries. Finite-dimensional principal closure alone does not allow that. This limit argument proves actual nonvanishing, but supplies no numerical small-h threshold at h=1/12. It establishes that the tangential order2 possibility left open in B444 really occurs in this local small-h class.

## 4. Mixed directions fail the proposed shared-flag criterion

Closing P1,P6,P2+P9 on the same seed gives a26-dimensional principal module, with normal kernel dimension10 and image dimension16. Write B1=P6 and B2=P2+P9 in that kernel/image splitting and define

    D_j=(B_j)_KR,
    U_j=A_R^-1(B_j)_RK,
    T_j=A_R^-1(B_j)_RR.

The pointwise constant-rank identities hold exactly:

    D1 U1=0, D2 U2=0, D1 U2+D2 U1=0.                  (5)

But D1 U2 is nonzero and has rank4 on this module. A compact native witness is k=e1 gamma6, a kernel vector. The certificate gives the full output of

    Pi P6 G(P2+P9) k;

its e1 gamma1 gamma2 coefficient is2, so it is nonzero. The kernel input and output belong to the full native SO2 receiver, independently of the chosen finite module basis.

The contemplated single shared flag V would have to contain im U1 and im U2, be preserved by T1,T2, and lie in ker D1 intersect ker D2. Equation(5) does not imply the last condition. The explicit mixed witness violates it already on im U2. The minimal joint Krylov span in this module has dimension12 and fails the D-annihilation check, consistently with that direct witness.

This diagnostic is stronger than checking one directional polynomial: for every scalar pair(xi,nu),

    N(xi,nu)=(xi U1+nu U2)(xi D1+nu D2)

still squares to zero. Mixed cancellation in(5) explains why. It does not make the two directional maps independently vanish. B433's one-clock flag cannot simply be used as one shared subspace for both native tangents. A direction-dependent flag, a larger system, an anisotropic estimate or another existence method remains possible; no class of physical domains or nonlinear solutions is excluded here.

## 5. Consequence for the actual correction problem

B444 has now acquired a genuinely nonzero native second-order tangential term and an exact warning against a common-flag shortcut. The next test must confront these together. The principal module is only a witness space, not an admitted truncation of the actual PDE: actual frame derivatives, background interactions and the full kernel inverse can leave it.

The next native step is a mixed-direction estimate or prolongation for the **full actual receiver**, retaining the determinant direction and lower mixing. It must supply actual response to the B442 quadratic source, then satisfy the original integrated quadratic metric row. Direction-dependent constructions must control their ranks and bounds near the null determinant direction; a one-frequency frozen propagator is insufficient. Prescribed normal data and existence of some forced response remain different claims.

U01 L1/L2 remain UNDETERMINED at full scope, count8 unchanged. U03 is deferred under the checkpoint emphasis; E1 is unspent and not justified by this principal result. No cell/intersection changes or new atomic obligations; this resolves two questions inside the existing nonlinear correction obligation.

## 6. Verification

[Probe](../../tests/program-focus/d2_two_clock_symbol_probe.py) and [certificate](../../lab/process/d2-two-clock-symbol-certificates.json) record25 exact controls, both sparse closed modules and all matrices/projectors/composites, the mixed witness, coframe normalization, SO2 covariance and small-h inverse controls. Preregistration preceded204 symbol applications. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-two-clock-symbol-review.md) independently replays all25 controls and accepts the small-h transfer, mixed witness and scoped diagnostic. The unit-normal versus coordinate-normal normalization is stated explicitly following review. No full native matrix census, numerical spectrum, actual lower-term truncation or PDE proof is claimed.

Forecast outcome ESTABLISHED, Brier .405, one attempt. Counter445→446, LB289→290; bets unchanged. B446 next, LC447 retains precedence. Full U01/U03 goal remains active.
