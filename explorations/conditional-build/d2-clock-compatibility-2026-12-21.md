---
title: Native clock solutions and the finite integrated metric compatibility map
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 9355b2c808e4d5bf016c66c16f06c70ecd89fa0c
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Actual regulated metric compatibility and nonzero real coupled tangents.
actual_delta: ESTABLISHED finite regulated metric compatibility and at least23 real p=0 coupled tangents; full L1/L2 UNDETERMINED.
class_covered: D2 zero-matter real small-h branch; nonzero real clock frequency; fixed compact local fibre regulator; interior connection and compact basic metric tests.
premises:
- explorations/conditional-build/d2-clock-source-2026-12-21.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-clock-mode-2026-12-20.md
source_bridge:
  status: conditional
  reason: Regulated local tangent construction for D2, not nonlinear integrability, a physical domain or SOURCE.
kill_condition: Failure of real invariant image independence, analytic reconstruction or full weak-row factorization invalidates this construction only.
---

# The metric equation is a finite compatibility condition for a fixed clock mode

**ESTABLISHED:** on the declared regulated local domain, the complete basic metric equation for native real clock-mode connection responses is a finite linear compatibility condition. An exact native symbol minor supplies 33 independent real initial image data. Consequently at least 23 independent connection perturbations with zero basic metric perturbation satisfy the coupled tangent equations, for each fixed nonzero real time exponent and sufficiently small nonzero h.

This is an existence statement for **linearized equations** using the full actual lower terms. It does not assert that these tangents integrate to nonlinear solutions, are nongauge, or belong to an admitted physical state/domain. The moment matrix is defined exactly but not numerically evaluated. Nonzero metric forcing remains a range problem. Full L1/L2, E1 and U03 remain UNDETERMINED; K95 held, K77 unused control.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. All operators and weak rows are D2. No W2 stationary Jacobian or external positivity result is substituted.

```gu-typed-objects
result: regulated native clock metric compatibility
carrier: real primary-minus connection one-forms and basic symmetric metric variations LAYER=ambient CHIRALITY=N/A
pairing: original D2 weak Hessian with base integration by parts ON=connection-fields-and-basic-metric
real_structure: real Clifford-coefficient primary-minus sector
grading: normal kernel/image; no gauge quotient
action_owner: repository-construction -- unchanged D2 own-wedge zero-matter branch
target: actual linearized coupled interior solution family MAP-TYPE=kernel
```

program_target: LB-CLASS; tier: T2; expected_delta: finite metric compatibility and real coupled tangents; actual_delta: ESTABLISHED regulated real coupled tangents.

## 1. Selection, criteria and scope

B437 follows B436 at counter437, before LC439. [Preregistration](../../lab/process/d2-clock-compatibility-preregistration-2026-12-21.json), published at `75130baa2`, fixes all seeds before computation; E/R/U=.65/.05/.30, verification-informed, not blind. The success criterion is native rank above ten plus a valid actual weak-row argument, not merely a rank census. A rank at most ten would be inconclusive. The alternative, full tangential L1, still needs an estimate outside the finite clock family. The reuse reader was attempted and rejected a pre-existing comparator entry whose kind is assessment. Targeted inspection of the clock, primitive and reuse owners supplied the fallback coverage check and found no earlier finite integrated compatibility construction; no exhaustive corpus novelty is claimed. That reader issue does not alter the scientific evidence.

Use the existing D2 stationary branch at constant basic g0=eta, zero independent matter/bars, epsilon=1 and real Tstar(h). Work on an open clock chart with rho=-y^-1(dt,dt)>0. Fix a relatively compact fibre regulator V contained in a common analytic collar and orbit chart, with nonempty interior and away from metric degeneracy. It is independent of x and of the perturbation. This is a local test regulator of the existing product type, not the old whole-fibre exterior and not a selected physical boundary law.

The test class is asymmetric as in the owners: connection tests compact in the full interior, basic metric tests p(x) compact in the base but not fibre-compact. All fibre-face contributions of the original weak metric variation are retained. [Wedge dynamics §2](wedge-shiab-dynamics-2026-11-27.md) proves background stationarity for exactly this fixed product-regulator class: g enters the zero-matter bosonic density through base derivatives, whose coefficients are base-independent. No additional stationarity under arbitrary boundary connection variations is asserted.

Fix any finite real lambda != 0 before solving. Solutions may be exp(lambda t) on a local base interval; they are not required to be compactly supported. Compact support belongs to the test variations. Lambda=0 is deliberately excluded because the metric row then vanishes by base independence without the compatibility test.

## 2. An authenticated real invariant image of dimension at least33

At a clock representative, the SO(3) isotropy representation on the ambient tangent is

    3 trivial lines + 2 standard three-spaces + one spin2 five-space.

Choose an adapted pseudo-orthonormal frame: indices0,1,2 are the three scalars (clock, positive normal, remaining scalar); 3..5 is the positive spatial vector block; 6..8 the negative tilt block; 9..13 the positive spin2 block. Its signature is

    (-,+,-,+,+,+,-,-,-,+,+,+,+,+) = (9,5).

This is an orthonormal basis change within the same native symbol, not a changed signature. The positive normal1 is proportional to d rho. Its nonzero normalization does not affect image rank. The clock scalar0 is orthogonal to it.

All unions of the six invariant blocks

    {0}, {1}, {2}, {3,4,5}, {6,7,8}, {9,10,11,12,13}

define SO(3)-invariant Clifford blades: the scalars are fixed and each connected oriented representation preserves its top exterior power. Select the36 unions whose grade is1 or2 mod4, the native real primary-minus sector. Apply the complete native principal normal map P1 to e^0 gamma_I. The formula, in the owner's Hodge identification, is

    (P_j T)_a = - sum_{b distinct a,j} eta_j eta_b
                   {gamma_a gamma_j gamma_b, T_b}.          (1)

The [probe](../../tests/program-focus/d2_clock_compatibility_probe.py) gives rank33 and a33-square minor with determinant -8589934592 = -2^33; its rows, columns and all sparse images are in the [certificate](../../lab/process/d2-clock-compatibility-certificates.json). This proves a lower bound on actual real invariant image vectors. It is not the dimension of an unevaluated tensor-label Hom space, and not a full invariant-carrier census.

P1 is SO(3)-equivariant, so every image is invariant; its outputs remain in grades1,2 mod4. Controls check the spin2 infinitesimal action preserves its positive trace metric and has trace zero, hence its volume blade is invariant. The general covariance of (1) follows from its Clifford/Hodge contraction, rather than from counting alone.

## 3. Actual homogeneous solutions, with every lower term retained

Use the B436 construction with trivial auxiliary representation, in the full finite real SO(3)-invariant fibre. Constant-rank kernel/image projectors commute with SO(3). The complete native clock equations, including orbit derivatives, moving frames and background coefficients, are

    C q + D_lambda r = 0,
    A r' + B_lambda q + E_lambda r = 0,
    C = h^-1 I + G + O(h),
    q = -C^-1 D_lambda r,
    r' = -A^-1(E_lambda-B_lambda C^-1 D_lambda)r.           (2)

Here A is invertible on the normal image, and C is invertible on a compact collar for sufficiently small nonzero h. These facts are inherited through the full-real kernel-lower theorem as in [B436 §§3–4](d2-clock-source-2026-12-21.md), not through an imaginary-sector decoupling. No principal truncation or numeric bound at h=1/12 is claimed.

Choose initial image data in the33-dimensional subspace from §2, but evolve in the **full** real invariant image bundle. The33-dimensional seed space need not itself be invariant under lower terms. The finite analytic linear ODE supplies one common collar for the whole family; each finite basis solution extends on that collar. Orbit transport gives actual local fields exp(lambda t)v(y). The solution map from initial image data to fields is injective because their initial image projections recover those data.

Write this homogeneous solution map as v=U_lambda r0, r0 in R33. This notation uses the selected33 columns as coordinates, not the original redundant36 seeds. It retains all normal derivatives required in the weak metric row. Matter linearizations vanish at zero matter; epsilon's row follows from the action-owned dependent Noether identity when the connection row vanishes.

## 4. The original weak metric row gives ten moments

Let M[p,v] denote the fibre-integrated linearized basic metric Euler covector from [primitive blocks §3](d2-primitive-blocks-2026-12-12.md). Define it by the original second variation: for every compactly supported basic test a(x),

    delta² S[(p,v),(a,0)] = integral_Omega <a,M[p,v]> dx.  (3)

Perform base integration by parts only. Do not replace the mixed term by a fibre formal adjoint of the source and discard its face terms. For p=0 the original density is a finite sum of coefficient functions of y, v and its derivatives multiplying base derivatives of a. Every v=exp(lambda t)U_lambda r0 and its y derivatives has the same exponential factor. Spatial derivatives of the coefficients vanish; time integration by parts supplies powers (-lambda)^j. All integrals over V are finite by compactness and common analytic regularity. Thus exactly, including every retained lower term,

    M[0,exp(lambda t)U_lambda r0]
       = exp(lambda t) Q_lambda r0,
    Q_lambda : R33 -> Sym²(R4)*.                          (4)

Equation(3), the original density and (2) define Q uniquely. No invariance of V under the whole noncompact clock group is needed. No rank or numerical entry of Q has been computed here. The target has dimension10, even if identities further reduce its rank.

Rank-nullity therefore gives

    dim ker Q_lambda >= 33-10 = 23.                       (5)

Injectivity of U_lambda turns this into at least23 independent actual real solutions of **all the declared coupled tangent rows**, with p=0, on the fixed regulated local test domain. This is a restriction of actual solutions by global fibre moments, not assumed pointwise vanishing of the mixed metric row. The selected kernel depends on V,h,lambda; this construction does not supply a universal boundary rule or unrestricted initial-value domain. It need not provide an explicit kernel basis until Q is evaluated. A positive lambda is not a physical instability certificate without a physical domain and norm.

## 5. What nonzero metric forcing still requires

For p=exp(lambda t)p0, choose B436's linear particular connection response v_p[p0], with zero initial image datum. Add U_lambda r0. On the same common regulator,

    M[p,v_p[p0]+exp(lambda t)U_lambda r0]
      = exp(lambda t)(R_lambda p0+Q_lambda r0).            (6)

R includes the full H_gg term and the metric-induced particular response. It is a ten-by-ten linear map; Q here uses the certified33-dimensional homogeneous subfamily. The exact compatibility condition **within this declared response family** is

    -R_lambda p0 in im Q_lambda.                          (7)

Larger homogeneous families may enlarge the image; failure of(7) here would not exclude all native responses. Equivalently, every left-null covector z of Q must satisfy z R p0=0. The obstruction map is the projection of R to coker Q. A large homogeneous kernel does not imply Q is surjective. At present no nonzero imposed metric amplitude is certified by(7).

The substantive continuation is to evaluate or structurally constrain these actual weak moments on the common regulator, preserving fibre faces. This is the newly precise test beneath L2; another normal-symbol rank census would not decide it. L2 at its full initial-domain scope remains open, as does nonlinear solution realization. The eight full U01 obligations remain open; E1 stays unspent, U03 deferred under its pre-checkpoint readiness condition, and LC439 retains precedence.

## 6. Verification and claim ceiling

The deterministic probe passes27 grouped exact controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-clock-compatibility-review.md) accepts the stated regulated linearized result; its requested explicit N>10 acceptance assertion was added and replayed. The reviewer independently reproduced the prior26 controls and native minor; the lead reran all27 after hardening. Internal review is not external or Lean certification. The symbol minor certifies33 independent initial directions; the full native weak and analytic arguments supply their transfer to(4)–(7). Generic finite matrix and integration controls are not evaluations of Q or R. No matrix cell/intersection, shrinkage, ledger verdict, SOURCE, grade, physical choice, cap or bet changes.

Forecast: ESTABLISHED, Brier .215, one attempt. Counter437→438, LB283→284; bets unchanged. Observer/readout: auxiliary affine clock and regulator only, no physical state or readout. Requirements(i)–(iii), full U01 and the U03 goal remain unresolved.
