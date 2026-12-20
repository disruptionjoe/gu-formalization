---
title: Actual clock lower terms expose mixing beyond the three-vector principal block
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: 59a1023f765e3ceb04441fb03001a45e87be3403
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Evaluate actual geometric and leading background lower terms needed to sharpen the clock frequency estimate.
actual_delta: ESTABLISHED geometric closure on the three clock fields, leading action-background mixing outside that span, and an improved O(h^4) remainder on the quadratic seed response. Complete frequency estimate UNDETERMINED.
class_covered: Actual homogeneous D2 small-h zero-matter branch, G0-invariant imaginary clock fields, rho=1 representative; exact geometric term and leading h V_T1 interaction, not full finite-h lower assembly.
premises:
- explorations/conditional-build/d2-clock-quadratic-2026-12-20.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Actual restricted linear lower coefficients; no physical state/domain, SOURCE or exterior bridge.
kill_condition: An exact native geometric/action transfer contradiction defeats this scoped computation; no bet-wide or physical kill.
---

# The first actual interaction leaves the small clock block

**ESTABLISHED:** the exact geometric derivative term maps the three clock fields back into their span, but the leading action-owned background interaction maps the Clifford-triple field outside it. The mixing survives for sufficiently small nonzero h. The three-dimensional principal block alone therefore does not supply the actual closed frequency system.

A separate cancellation improves the tested quadratic seed response from `-48h b0+O(h²)` to **`-48h b0+O(h^4)`**. Neither result determines the full finite-h spectrum or sharp frequency growth. Those, full L1/L2, physical admission and E1 remain **UNDETERMINED**. No atomic U01 obligation closes.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. K95 held; K77 unused control. No new action, state, norm, boundary realization, cap, priority, SOURCE/ledger/matrix verdict or physical choice.

program_target: LB-CLASS; tier: T2; expected_delta: actual lower-term/mixing discriminator; actual_delta: ESTABLISHED limited coefficients, complete estimate UNDETERMINED.

```gu-typed-objects
result: actual geometric lower action and first background mixing on native clock fields
carrier: G0-invariant imaginary primary-minus connection fields, three specified sections inside full invariant carrier LAYER=ambient CHIRALITY=N/A
pairing: inherited native Hodge/trace identification ON=connection_coefficients
real_structure: global i times real Clifford coefficients, not physical frequency reality
grading: Clifford grades and normal kernel/image, not gauge reduction
action_owner: repository-construction -- unchanged D2 own-wedge homogeneous small-h branch
target: actual fixed-metric linearized connection operator MAP-TYPE=restriction
```

## 1. Selection and criterion

B430/LB278 follows [B429](d2-clock-quadratic-2026-12-20.md); LC431 is next. No unfinished Tier1 was identified. Step5 LB-CLASS continues U01 L1 because the broader class-hosting alternatives still lack their owned bridge. This test supplies coefficients for a solution estimate, not a physical matrix-cell decision.

[Preregistration](../../lab/process/d2-clock-mixing-preregistration-2026-12-20.json), published at `df4cef7dc` before computation: E/R/U=.65/.05/.30, verification-informed; one representative and three fields, at most60 grouped controls. The owned metric, source T1 and lower-term formula are reused. New content is their evaluation on these actual fields, with derivatives of the fields retained. No generic matrix substitute is used for the native computation.

## 2. Geometry and fields fixed before evaluation

Use actual flat-base geometry

    G=y(dx,dx)+tr(y^-1 dy y^-1 dy)-(1/2)(tr(y^-1 dy))²,
    t=x0, rho=-y^-1(dt,dt)>0, n=sqrt(2) dlog rho.

The normal n is unit spacelike and closed throughout the clock locus. At rho=1 it equals dz for B429's z=sqrt(2)(rho-1). At y=eta=diag(-1,1,1,1), choose ambient base indices0,2,3,4 and vertical basis matrices

    U1=I4/sqrt2,
    U5=diag(0,1,-1,0)/sqrt2,
    U6=diag(0,1,1,-2)/sqrt6,
    U7,U8,U9=(E12+E21),(E13+E31),(E23+E32), each /sqrt2,
    U10=sqrt(2/3) diag(0,1,1,1),
    U11,U12,U13=(E01+E10),(E02+E20),(E03+E30), each /sqrt2.

Their ambient metric is exactly diag(-1,+1,...,+1,-1,-1,-1,-1). These constant coordinate tangent vectors are orthonormal **at the representative**; they are not falsely treated as a parallel orthonormal frame nearby.

The invariant sections, including global scalar i, are

    b0=dt I,       b2=n I,
    b1(X)=-c(dt-sharp wedge n-sharp wedge X).

The last wedge is antisymmetrized Clifford multiplication of vectors. At the representative it is exactly B429's sum_(a=2)^13 e^a Gamma_(0,1,a). These sections are naturally defined from the clock, normal and Clifford tensor; their derivatives are not those of constant coefficient arrays.

## 3. Exact Levi-Civita lower action

Set L_geo=sum_a P_(e^a) nabla_a. In the constant coordinate tangent basis, differentiate the displayed native metric and use Koszul:

    Gamma^c_ab=(eta_c/2)(partial_a G_bc+partial_b G_ac-partial_c G_ab).

For vertical U,V,W, the metric derivative used is

    d_U G(V,W)=-tr(y^-1 U y^-1 V y^-1 W+y^-1 V y^-1 U y^-1 W)
      +(1/2)[tr(y^-1 U y^-1 V)tr(y^-1 W)
             +tr(y^-1 V)tr(y^-1 U y^-1 W)].

Horizontal metric derivative is simply U_ij; mixed entries vanish. The exact clock Hessian is Ht_ab=-Gamma^0_ab. For the normal Hessian use

    Hn_ab=sqrt2[d²rho_ab-(d rho)_a(d rho)_b]-Gamma^1_ab

at rho=1, with vertical d rho(U)=U00 and
`d²rho(U,V)=-(eta U eta V eta+eta V eta U eta)00`.
The code checks metric compatibility, symmetric Hessians and Hn(_,n)=0.

Clifford compatibility gives, at this representative,

    (nabla_a b1)_b
       =-sum_j eta_j Ht_aj Gamma_(j,1,b)
         +sum_j eta_j Hn_aj Gamma_(0,j,b),                (1)

where repeated indices in the antisymmetrized blade give zero. The signs include dt-sharp=-e0. Applying the authenticated sparse native P symbols to(1) yields

    L_geo b0=0,       L_geo b2=0,
    L_geo b1=-60 sqrt2 b0.                              (2)

The first two also follow independently from d(dt)=dn=0 and scalar identity multiplication. Equation(2) is actual variable-geometry differentiation at the representative, not a frozen principal action. Full Hessians and responses are in the certificate.

## 4. The leading actual background interaction

The same-owner branch has Tstar(h)=h T1+O(h²), where T1 is Clifford-valued Einstein with eigenvalues21/4 on horizontal+trace and15/4 on vertical traceless directions. This is owned by the own-wedge and wave2-normalization sources; only this shared geometric leading coefficient is reused, not the W2 branch.

In the adapted frame above the unit negative trace vector is

    u=-(1/sqrt2)e1+sqrt(3/2)e10,
    T1=c composed with [15/4 Id+3/2(Phorizontal+Ptrace)],
    Ptrace=-u tensor u-flat.

The nonzero off-diagonal coefficients are T1_(1,10)=3sqrt3/4 and T1_(10,1)=-3sqrt3/4, where the first index is the one-form slot and the second the Clifford vector index. Keeping them is essential. The exact control recovers the owned norm -tr(T1²)=-2115/8 in the corresponding endomorphism normalization.

Use the complete action-owned derivative

    V_T(t)=-(2/3) W^-1[Theta(Tt+tT)+(Tt+tT)Theta
                                  -t Theta T-T Theta t].             (3)

Ordered exterior/Clifford multiplication and native Hodge inverse are retained. Exact quadratic polarization of the original N independently checks(3). The common imaginary phase of b_j factors out by real linearity.

The result is

    V_T1(b0)=V_T1(b2)=0,
    V_T1(b1) has24 nonzero native components.                         (4)

An explicit component outside span{b0,b1,b2} is

    [V_T1(b1)]_(one-form1, Clifford blade(0,1,10))=-11sqrt3.            (5)

This slot/blade occurs in none of the three fields. For additional reproducibility, the blade(0,1,a) coefficients are1981 for a=2,3,4;2041 for a=5,...,9,11,12,13; and1951 for a=10. The certificate supplies all components, including the remaining off-diagonal trace-induced ones. These numbers are in the fixed inherited normalization, not observable couplings.

Since the geometric and mass terms have no component(5), the **actual** linearized L_Tstar b1 has that component

    -11sqrt3 h+O(h²),                                                (6)

nonzero on a sufficiently small punctured h interval. No numerical h threshold is claimed. This is positive evidence of actual mixing, not a bet-wide, physical or source no-go. It gives no finite closed replacement module.

The isotropic-background omission control replaces T1 by15/4 Id and loses the outside response. That substitution is not the owned geometry; it illustrates why dropping the trace/horizontal distinction could falsely suggest closure. Freezing the geometric derivatives also incorrectly erases(2).

## 5. A cancellation that refines, but does not finish, the estimate

The closed normal scalar field b2 belongs to the normal kernel throughout the collar. From(2) and(4), its actual kernel row at the tested representative satisfies

    C_h b2=h^-1 b2+O(h²),
    C_h^-1 b2=h b2+O(h^4).                              (7)

For the second identity, subtract h b2, apply C_h^-1=O(h), and retain the extra h multiplying the residual: `C_h^-1 b2-hb2=-h C_h^-1(C_h b2-h^-1 b2)`. This argument uses the full invariant kernel; it does not assume lower-term invariance of the three-field span.

B429's w=P1 b0=-2b1 has Pi P0 w=48b2, hence the same actual Schur formula now gives

    F2(h) w=-48h b0+O(h^4).                              (8)

The coefficient through h³ on this one vector is controlled. This does not establish F2²=0 at finite h: the other image/kernel directions and higher Tstar coefficients can participate. Nor does(8) give a sharp propagator bound. A uniform frequency estimate must account for the mixing in(6), the remaining invariant coefficients and their normal dependence. The sufficient Gaussian class remains the owned existence result.

## 6. Verification and remaining work

[Probe](../../tests/program-focus/d2_clock_mixing_probe.py) and [certificate](../../lab/process/d2-clock-mixing-certificates.json):22 grouped exact controls. These compute the actual14D metric derivatives/Hessians and sparse native lower actions; they are not an auxiliary descriptor. Ordered-wedge principal normalization is compared to the established sparse P producer, the source norm to its owner, and(3) to exact quadratic polarization. No numerical finite difference is used.

[Independent T2 review](../../lab/process/hostile-reviews/2026-12-20-d2-clock-mixing-review.md), deterministic replay and native gates precede acceptance. No full finite-h invariant matrix, full coefficient closure, numerical coupling radius, Lean proof or external-expert certification is claimed.

**Next native step:** include the newly exhibited components in an authenticated actual invariant lower system, or prove an estimate on the full invariant carrier without a small-module closure. Do not use the three-dimensional principal propagator as the actual operator. Higher Tstar coefficients and normal dependence remain missing for a sharp finite-h estimate. This is the precise remaining L1 calculation, not an added U01 deliverable.

Counter430->431, LB278->279; bets unchanged. LC431 is due next under most-remaining-time-box selection. Eight U01 obligations remain (zero added, zero closed); E1 unspent; full real-metric L2 and exterior remain UNDETERMINED. No scientific matrix-cell/intersection/shrinkage, SOURCE, ledger verdict, cap or priority change.

### B432 correction — exact finite-h square-zero identity

The earlier statement leaving finite-h F2² open is superseded by [full-kernel extraction](d2-clock-nilpotent-2026-12-20.md). The inherited identity Pi Pxi G Pxi Pi=0 gives D1 A^-1 B1=0 and hence F2²=0 for the actual kernel inverse, irrespective of its mixing. No small-module closure is required. The original seed calculation and actual lower-term mixing remain valid. A variable-coefficient lifting argument improves the sufficient Fourier exponent from2 to3/2; optimal regularity, general L1/L2 and exterior control remain UNDETERMINED.
