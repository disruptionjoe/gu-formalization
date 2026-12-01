---
title: John packets admit a weighted first-interaction deformation through two genuinely forced resonances
status: exploration
doc_type: structural-result
created: '2026-11-30'
program_target: LB-CLASS
tier: T1
expected_delta: Extend the finite-mode native John correction to localized packet spaces, distinguishing actual forced resonances from full-symbol scalarizer zeros.
actual_delta: The polarized John force is exactly16Q times a fixed diagonal source. Its cyclic quintic has forced resonances Q3 and Qminus36 with nonzero projections. Transverse weighted packet charts admit a uniform first-quadratic correction through both, with unselected homogeneous shell data.
class_covered: Frozen selected complex K95 low-Phi printed equation at kappa12, fixed John seed, spectator momentum plus or minus6, compact source charts with nonzero active temporal frequency; first quadratic response only.
premises:
- explorations/conditional-build/structural-wave-2026-11-30.md
- explorations/conditional-build/observer-polarization-2026-11-29.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
source_bridge:
  status: conditional
  reason: SC-ACT-02 draft p45 eq9.8 supplies printed grammar, not this K95 member, source packet norm, transform readout or boundary prescription; source K77 remains unresolved.
kill_condition: Nonzero resonant projection excludes regular pointwise quadratic inversion; failure of the fixed-output chart or weighted estimate stops the corresponding packet extension.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Conditional-build evidence only; no scientific-cell, source, canon, ledger, pillar or choice-budget verdict change.
---

program_target: LB-CLASS
tier: T1
expected_delta: Controlled John packet response at first interaction order.
actual_delta: Weighted packet deformation survives two actual resonances; a regular pointwise kernel fails there.

# The tomographic family survives a first packet interaction

**ESTABLISHED, conditional GU*:** localized smooth John packets, including a pair of patches meeting either resonance below and their coefficient conjugates, have a uniformly time-bounded first quadratic correction in an active-coordinate norm. **RULED OUT:** a regular pointwise quadratic inverse at those forced resonances. **NOT MODELED / UNDETERMINED:** a convergent nonlinear transform, equality with CW admission, a physical observer readout/current, or a source-selected shell prescription. No source or pillar verdict changes.

> **GU-COMPARATOR-ROUTING — scope before inference.** `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). John source norms and coefficient conjugation are not physical Hilbert norms or the source real structure. No K77 transfer.

```gu-typed-objects
result: first interacting John packet deformation
carrier: selected complex K95 connection displacement LAYER=ambient BRIDGE=selected-low-Phi-printing CHIRALITY=S-FULL-DIRAC
pairing: auxiliary weighted source and active-coordinate norms ON=transform-packets
real_structure: K95 complex Fourier carrier; coefficient-conjugate closure only
grading: Clifford grades and algebraic symbol blocks, not physical particles
action_owner: repository-construction -- held printed equation
target: first quadratic transform deformation MAP-TYPE=intertwiner
```

## Preflight and reuse

Basis89e6f4087, after due LC counter192. Joe authorized the next packet test following the ordered structural wave. Reuse the exact John lift, finite-mode correction and complete native nonnull symbol. Do not repeat the old global-L2 exclusion or identify a scalarizer root with an actual pole. `observer_readout_premise`: global indefinite state with possible partial/moving views; no single positive view, autonomous observer or unchanged physical current is required. `property_layer`: ambient coefficient solutions and auxiliary transform norms. Expected cost: sparse symbolic forcing and a small cyclic block. Competing next test is a joint physical state/readout bridge; no such concrete tuple is supplied yet. Kill/survive outcomes are declared above. No new stationary seed, action, reference or physical rule is introduced.

Load-bearing native inputs are OWNED. The packet and covariance arguments below are derivations, with standard Fourier analysis as LITERATURE. Any view/record interpretation remains SPECULATION. The LC estimate is not imported as a scientific-cell result: the John chart, force, residues and estimate are established independently here.

## 1. Exact native force for the entire local source family

In orthonormal K95 coordinates D=(-1,1,1,1,1,1,1,1,1,1,-1,-1,-1,-1), keep

    b0 = theta6 gamma7 - theta7 gamma6,
    Pi = sum_(j != 6,7) theta_j gamma_j,
    xi(a,b,r;h) = (xi0,xi1,xi2,xi10,xi4)
                = (a-br, a+br, b-ar, b+ar, h),  h=+/-6,
    T(xi) = (12-P(i xi)) b0.                                  (1)

The active(2,2) covector is null and xi²=36. Direct native algebra gives (12+P(i xi))T=0. For two arbitrary parameter triples and either spectator sign, put v=xi+eta, Q=v². The **polarized cross force** is

    N = Phi(T(xi) wedge T(eta) + T(eta) wedge T(xi))
      = 16 Q Pi.                                             (2)

The unpolarized quadratic kernel is half(2). For equal positive spectator signs,

    Q = 144 + 4(ad-bc)(z-r),                                 (3)

where eta=xi(c,d,z;6); opposite signs replace144 by0. The certificate verifies(2) symbolically for all four sign pairs, not by random sampling. This force is a very special diagonal source; a quintic identity below **fails** for arbitrary grade-one sources, and the probe includes that negative control.

## 2. A small exact forced block

For v orthogonal to legs6,7,

    m_Q(P(i v)) Pi=0,   m_Q(x)=x(x²-48Q)(x²+4Q).             (4)

Proof: the declared frozen native Phi uses metric/Clifford contraction and paired Hodge stars, hence is orthogonally equivariant. Pi is the identity tensor on W=span(e6,e7)^perp and is invariant under its orthogonal group. The exact probe checks(4) at the unit positive covector e1. Complex orthogonal transitivity sends every nonnull v in W to sqrt(Q)e1; homogeneity of total degree5 gives(4). Polynomial continuation covers Q=0. This uses the complexified algebra already declared, not a physical complexification repair. It does not assert covariance of a chosen observer norm.

Let h_Q(x)=(m_Q(x)-m_Q(-12))/(x+12). Since

    m_Q(-12)=2304(Q-3)(Q+36),
    (x+12)h_Q(x)=m_Q(x)-m_Q(-12),                            (5)

the cross correction

    U1 = h_Q(P) N / m_Q(-12)                                (6)

satisfies (12+P)U1=-N whenever Q differs from3,-36. This is an inverse on the force-generated block, not the full ambient inverse. It automatically bypasses irrelevant zeros of a full-symbol scalarizer.

Both remaining poles are genuinely excited. Choose xi=xi(1,0,0;6) and eta=xi(0,1,z;6):

| Q | z | output time v0 | N(theta0 gamma0) | nonzero row of resonant projection |
|---|---|---|---|---|
|3| -141/4 |145/4|48| theta1 gamma0gamma1: -1595 i/13 |
|-36| -45 |46|-576| theta1 gamma0gamma1: 4416 i/13 |

At either point the cyclic minimal polynomial really has degree5 and a simple x=-12 root. Its projection is

    R = [m_Q(x)/(x+12)]_(x=P) N / [m_Q(x)/(x+12)]_(x=-12).

The probe checks R nonzero and (12+P)R=0. The owned complete nonnull-symbol decomposition has only size-one Jordan blocks at nonzero eigenvalues (zero can have size2). Consequently the full spectral projection onto -12 annihilates image(12+P); its restriction to this cyclic block is R. Thus no full-carrier regular solution exists at the exact forced point. This uses the owned semisimplicity premise, not merely the displayed cyclic rank or scalarizer zero.

## 3. Natural packet coordinates and actual resonance transversality

The owned John integral has source partial Fourier amplitude ftilde(a,b,r), where r is the source line coordinate. Its phase is exactly(1). The map to active spatial momentum p=(xi1,xi2,xi10) has

    det partial(p)/partial(a,b,r)=2(a-br)=2 xi0.              (7)

On the chosen compact patches xi0 is nonzero; the map is a diffeomorphism after shrinking. The source norm used here is H^3 in(a,b,r) with fixed compact support. It controls C^1; it costs source regularity/moments beyond the old transported L2 norm. Compact smooth amplitudes in these charts give a nonempty class of Schwartz John sources. The estimate extends by density to the stated compact-support H^3 completion; not every member of that completion is Schwartz.

For a pair of source triples, use output spatial p=(v1,v2,v10). Near the respective resonance set

    omega_*(p)=sqrt(p1²+p2²-p10²+144-Q_*),
    Delta = xi0+eta0-omega_*(p),
    Q-Q_* = -Delta (xi0+eta0+omega_*(p)).                    (8)

The final factor is nonzero at both examples. The Jacobian of (p1,p2,p10,Q) with respect to(a,b,r,d), holding(c,z) fixed, has determinant -20445/2 at Q*=3 and -16560 at Q*=-36. Hence (p,Delta,c,z) is a valid chart. In particular this is transversality **at fixed output spatial momentum**, which is what the packet estimate requires. Merely differentiating Q in an arbitrary input direction would not suffice.

## 4. Uniform weighted packet correction through the poles

Multiply each pair kernel by a smooth compact partition of unity. On regular patches(6) is smooth and its integral is bounded. On either resonant patch(6) is F/Delta, with F smooth and LF=-Delta N; L=12+P. The distributional correction is F pv(1/Delta)+V delta(Delta), with V smooth in ker L on the shell. No specific V is adopted.

Changing variables by(8) and integrating the two residual input coordinates gives an active spatial Fourier coefficient

    U1hat(t,p)=exp(i omega_*(p)t)
       [pv int_-a^a exp(it d) A(p,d)/d dd + C(p)].            (9)

For fixed chart and smooth V, A, partial_d A and C are bounded by the product of the two source H^3 norms. Subtract A(p,0): the constant integral is2i A(p,0) Si(at), with |Si|<=3; the remainder is bounded by2a sup|partial_d A|. Compact output p and Plancherel therefore prove

    sup_t ||U1(t)||H^s_(x1,x2,x10)
      <= C_(s,chart,V) ||ftilde||H3 ||gtilde||H3,            (10)

for each fixed real s. This independently proves the John packet estimate. The spectator harmonics are finitely many (0,+/-12), so their phases do not change the bound; the coefficient is uniform in the spectator coordinate. It is **not global spatial L2 on all13 coordinates**, and x10 is a negative normal coordinate, not ordinary observed space. The old global-L2 John exclusion remains intact.

For two sufficiently small input patches around either exhibited pair plus their coefficient conjugates, all quadratic products are covered: self-sums stay near Q144, self-differences near0, the other cross-differences near141 or180, and the selected cross-sums and conjugates meet the transverse forced shell. Thus a finite partition covers the **whole** quadratic forcing of these packet families. This is more than a cutoff applied to one favorable interaction. Negative-frequency charts follow by coefficient conjugation and reversed time. The doubled-packet correction has the same coefficient reality; this is not source physical reality.

The demodulated limits in(9) are C(p)+/-i pi A(p,0). Future/past cancellation is realized by V=∓i pi F|shell. Both signs and all fixed smooth admissible V give bounded corrections. Generic residue is nonzero by §2 and localization. No boundedness criterion selects an arrow or gluing rule. The exact resonant plane-wave limit is outside this fixed weighted packet bound; its required secular response is not contradicted.

## Postflight and linkage

The finite-harmonic result is extended to nontrivial smooth packet neighborhoods through actual resonances at first interaction order. Regular kernels fail there; singular kernels with weighted source control survive. Convergence beyond quadratic order and an unchanged exact John range are not claimed. The first correction generally leaves the original linear John range, so this is a nonlinear deformation jet, not proof that CW equals the transform range.

`linkage`: same b0, native P/Phi and John source data give the linear lift, exact quadratic force and weighted correction. They move the K2 mathematical extension question only. They do not supply K1 records, K3 Einstein scale or K4 physical inner product; no shared physical object closes those slots. `close_match`: deformed transform ranges and transverse time-resonance cancellation agree as mathematical comparators; physical interpretation untested. No new physical choice or prediction; historical10/4/net6/0 budget unchanged.

Counter192->193, LB-CLASS102->103. Next decisive structural test: specify the kernel/readout of an actual joint view cover and test whether this quadratic correction respects its equivalence classes (does the same joint summary determine the corrected interaction?). Without that typed map, more transform algebra will not establish observer gluing. Full nonlinear packet closure remains a separate analytic burden. Ordinary selection/cadence resumes. No observer activation claim, continuum irreversibility result or source verdict is made.
