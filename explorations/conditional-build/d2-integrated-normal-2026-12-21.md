---
title: The ordinary small coordinate ball retains a six-dimensional integrated fourth-normal coefficient
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 204a575789faa2f0977e3c744bc9ed4d7e4bc2cc
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Determine whether the leading formal fourth-normal metric coefficient survives the existing ordinary coordinate-ball integration.
actual_delta: ESTABLISHED nonsingular six-spatial-metric integrated leading block and fixed-radius small-h persistence; Frobenius-ball leading cancellation; actual coupled evolution UNDETERMINED.
class_covered: Native D2 small-h stationary branch at constant basic eta, base conormal dt, fixed small ball in unscaled ten symmetric fibre coordinates, original density and formal normal Schur convention.
premises:
- explorations/conditional-build/d2-fourth-normal-2026-12-16.md
- explorations/conditional-build/d2-normal-transfer-2026-12-17.md
- explorations/conditional-build/d2-fibre-moment-2026-12-13.md
- explorations/conditional-build/d2-common-harmonics-2026-12-21.md
source_bridge:
  status: conditional
  reason: Original reconstructed-action coefficient on a declared ordinary regulator class, not an actual same-domain Schur inverse or physical regulator.
kill_condition: No coupled existence, characteristic or positivity exclusion; a zero leading Frobenius moment is not all-order cancellation.
---

# A metric evolution prerequisite survives integration, with explicit shape dependence

**ESTABLISHED:** for every sufficiently small ordinary coordinate ball centered at the section, the fibre-integrated leading formal fourth-normal metric coefficient has a nonsingular six-by-six spatial-metric block. At each such **fixed radius**, that block of the full formal fourth-normal coefficient remains nonsingular for sufficiently small positive h.

This resolves an integration question that local rank alone could not answer. **UNDETERMINED:** an actual coupled inverse, a solved metric Cauchy problem, propagation of the remaining four equations, full L1/L2 and physical positivity.

The shape distinction is real: a ball for the positive Frobenius norm of symmetric matrices cancels the entire quadratic leading moment at the section. No regulator-independent conclusion or preferred physical shape follows.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 control only. No scientific matrix cell, ledger, SOURCE, grade, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: integrated leading formal normal metric coefficient on a fixed regulator class
carrier: ten basic metric amplitudes, full native real connection coefficients LAYER=ambient CHIRALITY=N/A
pairing: original trace/top-form density; finite coordinate matrix only ON=basic-metric-variations
action_owner: repository-construction -- unchanged zero-matter D2 Sw
real_structure: real Lorentzian fibre near eta and real metric amplitudes
grading: formal normal derivative order, not particle or Hamiltonian constraint count
target: integrated formal coefficient MAP-TYPE=integration
```

program_target: LB-CLASS; tier: T2; expected_delta: integrated fourth-normal block; actual_delta: ESTABLISHED with regulator/limit scope.

## 1. Selection and fixed regulator convention

B469 returns to coupled realization after the fixed null-bank shortcut closed. The harmonic construction still lacks convergence. The evolving-metric alternative needs an integrated leading coefficient before any actual noncharacteristic/domain argument. The [fourth-normal owner](d2-fourth-normal-2026-12-16.md) left this explicit integration seam open; [normal transfer](d2-normal-transfer-2026-12-17.md) supplies the general identity needed to compute it. Earlier generic nonzero moments and independent-profile mixed saddles do not calculate this ordinary-ball six-by-six block.

[Preregistration](../../lab/process/d2-integrated-normal-preregistration-2026-12-21.json), published at `009e44458`, fixes both the coordinate-ball convention and the Frobenius control before calculation. E/R/U=.65/.05/.30, one attempt, at most60 grouped controls. No weight or radius was optimized for a desired sign. The Radius R is a proof parameter inside the existing ordinary local regulator class, not an adopted physical cutoff.

Set eta=diag(-1,1,1,1), xi=dt. Write y=eta+u, where u_ij=u_ji, and use the ten **unscaled independent entries** in the order

    (00,01,02,03,11,12,13,22,23,33).

The ordinary ball V_R is sum_(i<=j)u_ij²<R². It is the ordinary-coordinate realization of the ball class used by B456; that owner's arbitrary-coordinate formulation does not assert all charts give the same physical regulator. For small R the closure is contained in the Lorentzian chart, xi stays timelike for y, and the native normal kernel/image construction is defined. Hold the ball fixed while varying h. No boundary condition is supplied here.

## 2. Reuse the correct formal coefficient

The two inherited statements are

    H_y,xi(p,q)=-(1/8) B_y,xi(p,q),
    S4_y,h = h^-1 H_y,xi+O(1).                          (1)

S4 is the **formal normal Schur coefficient**, with all geometric, frame, kernel and subleading compositions retained before its small-h expansion. It is not the primitive fixed-T gg block and not an actual eliminated operator on a chosen domain. The earlier fifth-order cancellation is reused.

For fixed compact V_R and fixed tangential jets, the regular remainders in(1) are bounded as h tends to zero. The leading 1/h term is multiplication by H. The inherited fibre-face contributions can enter order4 after formal substitution but have no leading 1/h coefficient; they remain in the O_R(1) remainder. This uses the fourth-normal owner's mass and derivative-order calculation, not a claim that boundary terms vanish.

Let nu(y) be the original nonzero oriented native density factor which was divided out when reporting H, and nu0=nu(eta). The [fibre-moment owner, section2](d2-fibre-moment-2026-12-13.md#2-native-determinant-and-the-ray-formula--established) gives its magnitude in these coordinates as 8 abs(det y)^(-2), with nu0 of magnitude8; retain the fixed native orientation. Normalize the integrated leading matrix only for reporting:

    Hbar_R = [nu0 Vol_coord(V_R)]^-1 integral_(V_R) nu(y) H_y,dt dy.

The common spin-trace normalization is the same as in the owner. No action measure is replaced by this reporting normalization. Since nu/nu0 is smooth analytic and equals1 at eta, the leading small-ball term below is unaffected by its derivatives. A raw coefficient's sign additionally carries the original orientation/normalization; none is an energy sign.

## 3. Complete quadratic fibre expansion

For a basic amplitude p, let R_mn(p,dt) be the original linearized curvature endomorphism, with all conventions from the principal-order owner. It is eta-skew. Hence

    Omega_mn(y)=R_mn^T y+y R_mn
              =R_mn^T u+u R_mn,
    Omega_mn(eta)=0.                                    (2)

Thus B has no constant or linear term in u. Its quadratic term uses only eta contractions:

    B2_u(p,q)=sum_(m<n) eta_mm eta_nn
       tr[eta Omega_mn(u;p) eta Omega_mn(u;q)].          (3)

The trace-reversal correction vanishes at this order because tr(eta Omega_mn)=0; this is checked for every basis direction, not dropped by analogy. Inverse-metric and density corrections first multiply quadratic or higher terms. Cubic terms average to zero on either centrally symmetric ball.

Let U_alpha be the ten unscaled symmetric coordinate matrices. The exact complete ten-by-ten matrix is

    sum_alpha B2_(U_alpha)
      =diag(0,0,0,0,-1,-2,-2,-1,-2,-1).                 (4)

The probe authenticates every curvature endomorphism and the full polarized Taylor matrix for each U_alpha against the inherited rational series implementation. All off-diagonal metric-amplitude terms are included.

For a uniform ten-dimensional ball, the normalized coordinate moments are

    average u_alpha u_beta = (R²/12) delta_alpha,beta.

Using(1), (3), (4), and the analytic density gives

    Hbar_R=(R²/96) diag(0,0,0,0,1,2,2,1,2,1)+O(R^4).    (5)

The O(R^4) is a matrix bound in any fixed finite norm. Taylor remainders are controlled on a common small chart; all odd monomials have zero integral. Dividing by coordinate volume, rather than weighted volume, is the declared normalization; either would give the same leading coefficient but they are not interchanged in the proof.

For the six spatial amplitudes (11,12,13,22,23,33), the coefficient of R² has determinant

    8/96^6 > 0,

and its smallest Euclidean matrix eigenvalue is1/96. Consequently Hbar_R on this block is positive definite, and hence invertible, for every sufficiently small R>0. The four p_0mu directions lie in the **leading H** kernel identically for every y because their curvature symbol is zero. Thus Hbar_R itself has rank exactly6 for sufficiently small R. This does not classify canonical constraints or the full finite-h S4 kernel.

## 4. Fixed-radius small-h persistence, without exchanging limits

Choose any sufficiently small R for which(5) is invertible on the spatial block. Then choose h small enough for the native algebraic kernel inversion and remainder bounds on this fixed compact chart. Integrating the full formal expression and its retained face terms gives, in the same nonzero reporting normalization,

    S4bar_(R,h)=h^-1 Hbar_R+O_R(1).                     (6)

The spatial block of h S4bar_(R,h) tends to Hbar_R, so its determinant stays nonzero for 0<h<h_R. This proves a rank-at-least6 integrated formal coefficient on one fixed ordinary ball at finite sufficiently small coupling. No numerical h_R is supplied. No statement at h=1/12 follows.

The order of choices matters: R first, then h_R. This is not a uniform simultaneous shrinking-domain estimate, and it does not prove that V_R fits inside B457's nonlinear auxiliary CK domain for those same h. That compatibility would need its own bound. In particular this result cannot be substituted for the missing convergent right inverse of the harmonic metric response.

The conclusion is an available coefficient for an evolving-metric approach. It is not an actual connection resolvent, a justified Schur elimination on a function space, a full ten-equation noncharacteristic test, or a proof that the four remaining metric equations propagate. The formal qualifier remains load-bearing.

## 5. The fixed shape control cancels the quadratic term

For the positive Frobenius ball tr(u²)<R², off-diagonal entries occur twice in the norm. Transforming to Euclidean coordinates gives normalized variances R²/12 for diagonal entries and R²/24 for off-diagonal entries. The exact matrix is

    sum_(i) B2_(Eii) + (1/2)sum_(i<j) B2_(Eij+Eji)=0.  (7)

Therefore the normalized H moment for that ball is O(R^4). This is cancellation only through quadratic order; neither its exact integral nor its higher coefficients are zero by this calculation. It does not contradict(5), since these are different sets of metric values, not two coordinate descriptions of the same fixed set. The transformed Jacobian is constant and cancels in each normalized average.

This control prevents a regulator-independent interpretation. The ordinary coordinate-ball coefficient is a valid native mathematical fact in its declared class, not a reason to select that shape as physics. No new regulator is adopted, and no positivity/state rule follows.

## 6. Verification and continuation

[Exact probe](../../tests/program-focus/d2_integrated_normal_probe.py), [certificate](../../lab/process/d2-integrated-normal-certificates.json), [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-integrated-normal-review.md). All 43 grouped checks pass. Initial certificate replay exposed only a Python-tuple/JSON-list mismatch in metric_order; normalized list encoding fixes it without changing any arithmetic. The full Taylor matrices and finite moments are exact; asymptotic persistence follows from the written compact-chart estimates, not finite quadrature. No Lean or external certification claimed.

Outcome ESTABLISHED, Brier .215. Counter469->470, LB307->308; Joint15/24 and Merge14/24 unchanged, LC471 next. Eight full U01 obligations remain, zero additions/closures; E1 unspent/not ready and U03 follow-ups deferred. No scientific matrix or ledger movement.

The next useful step must connect these actual integrated coefficients to a same-domain coupled evolution or inverse, retaining the remaining metric rows and fibre-face terms. More local ranks or alternative ball shapes would not close L1/L2.
