---
title: A certified coefficient oracle for the full native stationary background
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 554e1e835bd58b6d95fe2eccc53a778c71cf12e4
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Supply executable native stationary coefficients at fixed small coupling with rigorous tail and interaction error bounds.
actual_delta: ESTABLISHED native fixed-small-h coefficient oracle and explicit error transport; full descriptor remains UNDETERMINED.
class_covered: Own-wedge invariant zero-matter branch on the flat-base K95 metric bundle, coefficient l1 norm, declared small-coupling interval and original product-regulator primitive metric variation.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md
- explorations/conditional-build/d2-native-lower-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed D2 stationary branch, not W2 stationary data or SOURCE identification.
kill_condition: Failure of the quantitative certificate would not establish native stationary nonexistence.
---

# The full native background now has a computable error bound

**ESTABLISHED in the declared native small-coupling class:** the native own-wedge stationary branch can be approximated at fixed rational coupling by exact rational arrays with a certified, geometrically decreasing coefficient error. The producer evaluates three nonzero iterates and supplies an arbitrary-accuracy interface. It also transports the coefficients and their error bound into B496's frame. This is a controlled approximation to the full fixed-h branch, not a Taylor coefficient substituted for that branch.

The certified interval is conservative:

    0 < h <= h0 = 1/14630097881612002913157240.

The recorded evaluation uses h=h0/2. Nothing certifies h=1/12, an optimal radius, the response minor at this particular h, or compatibility of this particular sample with all later frequency/regulator requirements.

**UNDETERMINED:** transport-aware field closure, the full W196 descriptor, and the fixed-regulator preconditioned mixed-response estimate and nonlinear convergence. Eight full U01 obligations remain open. U03 remains deferred and E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: error-certified native stationary coefficient oracle
carrier: connected-isotropy invariant Clifford-valued one-forms in native full primary-minus carrier LAYER=ambient CHIRALITY=N/A
pairing: auxiliary coefficient l1 norm for certification, original action unchanged ON=coefficient-arrays
real_structure: real Clifford coefficient branch selected by existing uniqueness
grading: Clifford grade, not particle count
action_owner: repository-construction -- unchanged zero-matter own-wedge D2 Sw
target: full stationary connection background MAP-TYPE=nonlinear-fixed-point
```

program_target: LB-CLASS; tier: T2; expected_delta: fixed-h background oracle; actual_delta: ESTABLISHED native background oracle, full descriptor open.

## 1. What is reused, and what is new

[Preregistration](../../lab/process/d2-background-oracle-preregistration-2026-12-21.json) was published at `9321c1c7a` before computation, E/R/U=.80/.02/.18, cap45 controls, at most four successive Picard updates per replay.

The homogeneous analytic-vacuum owner §A4 already supplies a symbolic contraction/majorant argument for its W2 predecessor. The own-wedge dynamics owner §2 already establishes the native invariant analytic germ and its primitive metric stationarity. Neither generic fixed-point existence nor stationary existence is new here. B496 supplied actual geometric seed columns but left full stationary coefficients unevaluated.

New here are **evaluated own-wedge norm constants**, actual exact native Picard arrays, an executable tail-certified oracle, and explicit coefficient/error transport to the B496 frame. The implementation reuses the shared Nomizu geometry, Clifford/wedge/Hodge operations and invariant derivative only. It does not call the W2 K, N or Euler methods and does not read W2 roots or transplant their coefficients.

## 2. The actual native equation

Use the existing homogeneous rational frame: base eta=(1,1,1,-1), vertical U=-2 eta A, Gram

    (1,1,1,-1,-16,8,24,48,8,8,-8,8,-8,-8).

This is the same K95 geometry in a different frame from B496. For invariant one-forms,

    E_h(T)=h^-1 T+J+P T+N(T,T),
    J=-*^-1(Theta F_B+F_B Theta),
    P T=-*^-1(Theta D_B T+D_B T Theta),
    N(T,T)=-(2/3)*^-1(Theta T²+T²Theta-TThetaT).

Theta is constructed as the Hodge dual of the full triple insertion. The curvature is independently reconstructed from the native Nomizu geometry. The resulting J is exactly -21 gamma_a/4 in horizontal and trace slots and -15 gamma_a/4 in the other slots; its coefficient l1 norm is j=60.

The shared Engine.D is the **invariant Nomizu derivative**, including the bracket term. It is not a derivative on arbitrary fields. Natural own-wedge operations preserve the owned invariant space E216; iteration from zero therefore remains in that space. It also remains in the real coefficient branch. No59-dimensional ansatz or projection is imposed.

## 3. Explicit global coefficient bounds

Let ||.|| be the sum of absolute sparse coefficients in this homogeneous frame. This auxiliary norm does not adopt a physical state or positive energy. For diagonal Clifford metric d define

    M = product_a max(1,|d_a|),
    S = max coefficient magnitude of *^-1 on degree13 basis forms,
    theta = ||Theta||,
    A = 2 M sum_i ||spin_i||
         + max_k sum_(i<j) |[e_i,e_j]_m^k|,
    L = 2 S theta M A,
    B = 2 S theta M².

Every Clifford product coefficient is bounded by M because it is a product over the overlapping generator indices. Exterior multiplication contributes only zero or a sign. The invariant D formula then gives ||D T||<=A||T||. Hodge is a signed permutation with maximum coefficient S on the output degree. Thus

    ||P T|| <= L||T||,
    ||N(U,V)|| <= B||U||||V||,                          (1)

where N(U,V) denotes symmetric polarization, not the doubled derivative. There are six polarized triple-product terms, each with coefficient1/3, so the displayed B bounds them. These estimates hold on the whole coefficient array space on which the algebraic formulas operate; their interpretation as fields is restricted to invariant sections. The certificate records every rational constant. No finite sample is used to infer an operator norm.

Set

    h0 = 1/[2(j+L+2B)],  F_h(T)=-h[J+PT+N(T,T)].

For |h|<=h0 and ||T||<=1,

    ||F_h(T)|| <= |h|(j+L+B) < 1,
    ||F_h(T)-F_h(U)|| <= q||T-U||,
    q=|h|(L+2B)<1/2.                                  (2)

This proves self-mapping and contraction. Starting with T0=0 and T_(n+1)=F_h(T_n),

    ||Tstar(h)-T_n|| <= epsilon_n
      = q^n |h|j/(1-q).                               (3)

The same bounds on the complex disk give locally uniform convergence of holomorphic iterates. The limit agrees near zero with the already-owned IFT germ by uniqueness and supplies its continuation throughout this certified disk. This does not assert global stationary uniqueness outside the unit ball/invariant construction.

## 4. Executable certificate, residual and interaction

`BackgroundOracle.coefficients(h,epsilon)` accepts positive rational h<=h0 and positive rational tolerance; it iterates until (3) is below that tolerance and returns the exact coefficient array, error bound and iteration count. Every step uses the full native quadratic residual at the same h. The algorithm terminates mathematically for each positive tolerance; no claim of uniformly cheap resource cost is made.

The recorded T0,T1,T2,T3 have respectively0,14,35,285 nonzero coordinates. Those are support counts, not ranks or degrees of freedom. A fourth update independently verifies the exact residual identity for T3:

    E_h(T_n)=(T_n-T_(n+1))/h.

The certificate records the bounds justified by (1)–(3):

    ||E_h(T_n)|| <= (h^-1+L+2B)epsilon_n,
    ||V_Tstar-V_Tn|| <= 2B epsilon_n,                  (4)

in the homogeneous coefficient operator norm. The second bound follows from V_T(v)=2N(T,v). The primitive metric and redundant/matter rows retain the previously owned invariant stationary proof; it is not rederived from a small numerical residual.

## 5. Explicit transport to B496

The affine matrix L0 has nonzero entries L0_(0,3)=1, L0_(1,0)=1/2, L0_(2,1)=1/3, L0_(3,2)=1/4. It sends the old metric to y*=diag(-1,4,9,16) by inverse congruence. With F_old the Nomizu tangent basis and F_new B496's constant rational frame, the producer constructs

    H=F_new^-1 diag(L0, Sym²(L0^-T)) F_old,
    H^T G_new H=G_old.

The coefficient map sends e^a to sum_i(H^-1)_ai e_new^i and gamma_b to sum_j H_jb gamma_new_j. Clifford blades are transported by the exterior-power map: the columns remain mutually orthogonal for G_new, so no lower Clifford-grade contractions appear in their antisymmetrized products. The full matrix and transported T3 are stored. The canonical Clifford one-form and J independently replay in B496's frame, with the trace now at slot7. Constant basic metrics have zero base connection; the owned connection equation's independence of their particular constant values is unchanged.

A conservative rational l1 transport bound is

    C = max_a sum_i |(H^-1)_ai|
          product_b max(1,sum_j |H_jb|).

Consequently the transported coefficient error is <=C epsilon_n. The producer also records the B496-frame quadratic bound B_new, using its original normalized Hodge/Theta convention, and the corresponding interaction error <=2 B_new C epsilon_n. It does not silently transport (4) without norm factors.

This makes the oracle usable by the B496 interaction evaluator. It does not supply the tensor-label derivatives of a completed W196 field basis, nor prove that the particular recorded h has a nonzero integrated response determinant. The oracle can instead be evaluated at any sufficiently small rational h in the stated interval once the other readiness conditions are checked.

## 6. Continuation

The full native background no longer needs to be replaced by T1 for coefficient evaluation: it has a convergent fixed-h procedure with explicit error control. The next assembly obligation is transport-aware field closure and the actual kernel/image descriptor. Only then can the full fixed-regulator mixed-response cancellation be tested. Eight U01 obligations remain open; no new top-level obligation is introduced.

## 7. Validation and accounting

The exact producer and deterministic replay pass35 controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-background-oracle-review.md) accepts the registered scope without mathematical corrections. E/R/U=.80/.02/.18, outcome ESTABLISHED, Brier .0728. This is internal review and exact arithmetic, not external-expert or proof-assistant certification.

Counter497->498, LB328->329; Joint18/Merge18 unchanged. B498 next, LC499 due afterward. Eight U01 obligations remain open, U03 deferred, E1 unspent/not ready.
