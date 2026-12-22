---
title: A uniform formal metric coefficient on the native shrinking connection domain
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 8c4871f1df401e4f09d9a1d77536672c64b7325c
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Bridge fixed-regulator formal metric coefficients to the existing common harmonic solution domain.
actual_delta: ESTABLISHED uniform shrinking-ball formal coefficient with nonsingular spatial-six block; actual coupled inverse and L1/L2 UNDETERMINED.
class_covered: Zero-matter native D2 small-h stationary background, basic eta, homogeneous metric perturbations p(t), dt normal, ordinary balls about diag(-1,4,9,16), original density and retained face terms.
premises:
- explorations/conditional-build/d2-fourth-normal-2026-12-16.md
- explorations/conditional-build/d2-normal-transfer-2026-12-17.md
- explorations/conditional-build/d2-common-harmonics-2026-12-21.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
source_bridge:
  status: conditional
  reason: Formal coefficient of the reconstructed action on a domain of actual connection solutions, not an actual eliminated coupled operator.
kill_condition: No native existence, physical state or evolution route excluded.
---

# The coefficient and the actual connection solutions can use the same region

**ESTABLISHED:** on the existing off-section ordinary-ball family, the six-spatial-metric block of the full formal fourth-normal coefficient is nonsingular uniformly for sufficiently small positive h and sufficiently small radius R. All native fibre-face contributions are retained. This remains true when R must fit the shrinking analytic connection domain R<rho(h).

It removes a domain-compatibility gap in B469. **UNDETERMINED:** an actual Schur inverse, coupled Cauchy problem, all-ten-row nonlinear solution, and full constraint preservation. A formal coefficient on an actual connection domain is not an actual coupled evolution operator.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 control only. No scientific matrix, ledger verdict, SOURCE, grade, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: uniform integrated formal normal coefficient on shrinking fibre balls
carrier: ten basic homogeneous metric amplitudes and native real connection coefficients LAYER=ambient CHIRALITY=N/A
pairing: original real trace/top-form variation ON=basic-metric-variations
real_structure: native real K95 geometry and primary-minus connection carrier
grading: formal normal derivative order, not a canonical constraint count
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: integrated formal coefficient MAP-TYPE=integration
```

program_target: LB-CLASS; tier: T2; expected_delta: same-domain formal coefficient; actual_delta: ESTABLISHED within the stated scope.

## 1. Selection and fixed inputs

B472 follows LC471. [B469](d2-integrated-normal-2026-12-21.md) first fixed a ball centered at eta and then took small h; it explicitly did not fit that ball inside the nonlinear analytic domain. [B456](d2-common-harmonics-2026-12-21.md) uses y0=diag(-1,4,9,16) and R<rho(h), where rho may shrink to zero. These are different centers and quantifiers. The present test bridges them by using B456's center from the start, not by transporting B469's numerical matrix.

[Preregistration](../../lab/process/d2-shrinking-normal-preregistration-2026-12-21.json) was published at `984b3682e` before computation. Forecast E/R/U=.65/.01/.34 is readiness-informed; one attempt, maximum40 grouped exact controls. Targeted reuse found the pointwise transfer and fixed-radius result, but no uniform shrinking-ball transfer in these owners. No corpus-wide novelty claim.

Fix constant basic eta, base normal dt, and **spatially homogeneous basic metric perturbations p(t)**. In unscaled independent symmetric fibre entries use order (00,01,02,03,11,12,13,22,23,33). Let V_R=y0+R B for the existing ordinary coordinate unit ball B. Choose a fixed compact chart K around y0 with timelike dt and smooth normal image/kernel frames. No physical regulator, boundary law or preferred frame is adopted.

## 2. Uniform finite-jet control before shrinking the ball

The [own-wedge branch, §2](wedge-shiab-dynamics-2026-11-27.md#2-actual-native-stationary-branch) is finite-dimensional analytic in h. Its homogeneous transport is continuous into every compact C^m seminorm. Hence on K, Tstar(h)=O(h) together with every fixed finite collection of derivatives needed below. This is stronger than pointwise smallness.

The [kernel inverse](d2-kernel-lower-2026-12-16.md#5-local-inversion-and-what-it-costs) is

    C_h^-1=h[I+h G_n+h V00(h)]^-1.

The geometry and normal are fixed, smooth and nonnull on K. A common small h interval bounds the inverse bracket. Repeated differentiation of a finite matrix inverse gives the same O(h) bound for each required finite derivative. The image inverse of P_n is smooth on K independently of h. All formal coefficient operations through normal degree four are finite sums, products, derivatives and these inverses; they introduce no dependence on R.

Use the full [B393 expression](d2-fourth-normal-2026-12-16.md#2-full-fourth-normal-formula), including tangential derivatives before specialization. For p(t), base-spatial derivatives of the input vanish; fibre derivatives act on the geometric/substitution coefficients and are retained. Thus the coefficient is a finite ten-by-ten matrix density, rather than an unevaluated tangential differential operator. The inherited mass/order argument yields for the interior coefficient

    S4_bulk(h,y)=h^-1 H(y)+E_h(y),
    H(y)=-(1/8) B_(y,dt),

with E_h bounded in the finitely many chart derivatives required here, uniformly for small h. This is normal-frequency-first formal calculus. No inverse on a function space is asserted, and h is not interchanged with unbounded tangential frequencies.

## 3. Why the face contribution stays bounded after volume normalization

The native identity in [principal order §2](d2-principal-order-2026-12-13.md#2-exact-ibp-identity-and-order-ceilings) is

    Lc=Lred,c+d C13,      C13=tr Theta(TB-BT).

It explicitly permits base-only integration by parts while retaining d_y C13 in the density. Its metric Hessian and mixed terms therefore extend as ambient smooth forms on K. Taking their finite variations and local kernel/formal-image substitutions preserves that extension. For homogeneous p(t), the coefficient of its fourth time derivative in the face row is a matrix-valued ambient nine-form beta_h restricted to the boundary of V_R.

The primitive metric-metric face term has base degree at most3 and mixed face term at most2. The formal connection substitution begins T2 D_t²+T1 D_t+lower. The degree4 face term therefore uses bounded T2 and its local kernel reconstruction. The kappa-bearing T1 cannot enter degree4 through a face term of degree at most2. This is the B393 no-leading-1/h face result with its finite-jet uniformity made explicit. Both beta_h and d_y beta_h are bounded uniformly on K; no moving-boundary variation or radius-dependent coefficient is introduced.

Stokes now gives, entry by entry,

    integral_(boundary V_R) beta_h = integral_(V_R) d_y beta_h.

After division by coordinate volume this is uniformly O(1), independent of R. This does **not** set the face contribution to zero. For example the flux of the ambient vector field z in dimension10 divided by ball volume is10 for every R. An arbitrary bounded surface density would have surface/volume ratio10/R and would not justify this argument. The ambient primitive, rather than a surface-area estimate, is essential.

## 4. The exact center matrix and the joint estimate

Let nu(y) be the original oriented density divided out in H, and nu0=nu(y0). Its magnitude is 8 abs(det y)^(-2), from [fibre moment §2](d2-fibre-moment-2026-12-13.md#2-native-determinant-and-the-ray-formula--established). Normalize only for reporting by nu0 Vol_coord(V_R). All density and face terms remain in the original action.

The complete center matrix is

    H(y0)=diag(0,0,0,0,
      -9/256, -73/576, -117/512, -4/81, -289/2304, -225/4096).

The spatial-six determinant is 6856525/19791209299968. Its smallest singular value in these fixed coordinates is delta=9/256. These are coefficient facts, not energy signs. The four leading zero columns follow from zero curvature for p_0mu; no full finite-h kernel or canonical gauge classification follows.

The exact probe compares all100 entries from the inherited curvature implementation against an independent explicit R_0j construction. For the latter R_0j has entries (0,k)=(k,0)=p_jk/2, and the fibre displacement is R_0j^t y+y R_0j. All its y-traces vanish. The universal H=-B/8 identity is reused, not reproved by sampling.

Combining §§2–3 gives constants C1,C2 and h0,R0>0 such that

    ||h S4bar(h,R)-H(y0)|| <= C1 R+C2 h,
    0<h<h0, 0<R<R0.                                    (1)

Indeed the normalized leading volume integral differs from its center value by O(R), since nu H is C1 on fixed K; the normalized bulk remainder and ambient face derivative are uniformly O(1). Central symmetry permits a stronger radius estimate, but (1) is sufficient. No numerical constants h0,R0 are claimed.

Shrink h0,R0 until C1 R0+C2 h0<delta/2. The spatial-six block is invertible throughout this rectangle by the finite-matrix Neumann estimate. In the reporting norm, ||(h S4bar_SS)^-1|| <= 2/delta = 512/9. This bound concerns the **six-by-six coefficient matrix only**, not an inverse differential operator.

## 5. Intersection with the actual connection domain

B456's open parameter region is

    U={(h,omega,R):0<h<h_branch, omega>0, 0<R<rho(h)}.

Its subset additionally satisfying h<h0 and R<R0 is nonempty and open: rho(h)>0 for every allowed h. The dense good set of B456 intersects this subset. Thus a single parameter triple supports both the actual common harmonic connection solutions and the nonsingular full formal metric coefficient. The proof does not require a positive lower bound on rho as h tends to zero, or an explicit numerical good triple.

[B457](d2-nonlinear-domain-2026-12-21.md) allows further shrinking to a nonlinear connection domain. Such a positive continuous radius minorant likewise leaves a nonempty open subset; the same argument applies where that owner supplies its locally uniform domain. This is compatibility of domains, not convergence of the all-ten-row metric correction.

[B470](d2-partial-propagation-2026-12-21.md) uses B456's finite Fourier right inverse. Its linear counterexamples can therefore be placed on a domain also satisfying (1): six spatial metric rows vanish for all local times while the other four have arbitrarily many initially vanishing jets and later fail. This is reuse of that scoped result, not a new nonlinear propagation exclusion. It explains why coefficient invertibility alone cannot finish L2.

## 6. Verification and continuation

[Probe](../../tests/program-focus/d2_shrinking_normal_probe.py), [certificate](../../lab/process/d2-shrinking-normal-certificates.json), [T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-shrinking-normal-review.md). The39 exact controls verify the complete rational matrix, independent curvature implementation, normalization/factor controls and nonzero smooth-face example. Compact estimates, Stokes and the Baire intersection are the written proof, not computational certificates. No Lean or external certification claimed.

Outcome ESTABLISHED; Brier .2382. Counter472->473 and LB309->310; both bets remain15/24; LC475 next. Eight full U01 obligations remain, zero additions/closures. U03 follow-ups deferred, E1 unspent/not ready. No scientific matrix or ledger movement.

The remaining decisive step is an **actual coupled solution/domain construction**, with all ten metric rows controlled. This result removes the mismatch between coefficient and connection domains; it does not promote formal elimination to such a construction. Repeating local ranks or further ball shapes is not the next step.
