---
title: Native geometric lower-action assembly on the real tensor seeds
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 8e72281164b44b9191eef091e40dc75db357ef27
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Assemble native geometric lower columns and an untruncated background interaction evaluator.
actual_delta: ESTABLISHED exact geometric seed lower columns and full-background interaction evaluator; full descriptor remains UNDETERMINED.
class_covered: Constant-basic-metric zero-matter D2 connection row at the B454 fibre point, natural W196 seed fields, original Clifford and Hodge conventions.
premises:
- explorations/conditional-build/d2-tensor-response-2026-12-21.md
- explorations/conditional-build/d2-mixed-tensor-2026-12-21.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Same reconstructed D2 connection operator, no SOURCE identification.
kill_condition: An assembly failure does not establish native solution nonexistence.
---

# Actual geometric lower columns, not another frequency limit

**ESTABLISHED in the declared assembly scope:** all eleven selected real-sector seed fields now have executable exact geometric lower-action columns. The implementation includes the covariant derivative of the normal symbol and of the tensor labels. An exact evaluator for the full background interaction is provided separately. It accepts a supplied background; no finite-coupling background has been substituted by its leading coefficient.

**UNDETERMINED:** full finite-coupling background evaluation, invariant field closure, the complete W196 descriptor and forced mixed-response matrices, and a fixed-regulator preconditioned estimate. No full U01 obligation closes. U03 remains deferred, E1 unspent/not ready, and all eight identified U01 obligations remain open.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: native geometric seed lower-action columns
carrier: real primary-minus Clifford-valued one-forms, W196 natural labels LAYER=ambient CHIRALITY=N/A
pairing: original ambient trace-reversed metric and own-wedge Hodge ON=connection-forms
real_structure: real Clifford coefficients of grades1,2 modulo4
grading: Clifford grade, not particle multiplicity
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: coefficient assembly for the native connection operator MAP-TYPE=differential-operator
```

program_target: LB-CLASS; tier: T2; expected_delta: native lower-action assembly; actual_delta: ESTABLISHED exact seed lower columns; full descriptor open.

## 1. Registration and reuse

[Preregistration](../../lab/process/d2-native-lower-preregistration-2026-12-21.json) was published at `15736181d` before the new computation. E/R/U=.60/.02/.38, readiness-informed, one attempt, cap45 grouped controls.

B482 and B493 give finite exact systems but explicitly leave their native matrices unassembled. B430 computes a three-field **imaginary** family and a leading-background interaction, not these real W196 fields. B494 computes an ordered-limit bilinear response, not a finite-parameter descriptor. A read-only readiness review rejected another point-response polynomial observation as a substitute for a fixed positive regulator estimate. The present change supplies actual native coefficient actions needed for assembly; it does not claim the requested uniform estimate.

## 2. Frame and fields

At y*=diag(-1,4,9,16), use B454's rational adapted frame F=diag(I4,V), held **constant as a coordinate frame near this point**. The columns of V are the four diagonal metric tensors y* times (1,-1,0,0), (1,1,-2,0), (1,1,1,-3), (1,1,1,1), followed by the six off-diagonal symmetric tensors. It diagonalizes the ambient metric at the point, not throughout the neighborhood. All coefficients below are rational.

Let rho=-y^-1(dt,dt), n=d rho. At the point n has four entries -1 in slots4–7 and zeros elsewhere; q(n)=1/2. The eleven labels are B493's ten correction labels followed by (0,0). For label(i,j), use the constant-coordinate tensor w=e^i tensor e_j and

    a(y)=I_y(w),  r(y)=P(n_y)^2 a(y).

At the point a=e^i gamma_j, with gamma_j=c(e_j) and gamma_j²=G_jj. This is a specified natural extension of the initial image seed, **not** its solution under the connection equation. It is equivariant as a W-labelled family; a single fixed label need not be invariant.

## 3. Complete geometric derivative on this seed family

Write Gamma^c_ab for the ambient Levi-Civita connection in the constant frame. The probe differentiates G=diag(y,K_y), retaining the derivative of the trace-reversed vertical block, then applies the full Koszul formula. It checks torsion freedom and metric compatibility on every index triple. H_ab=(nabla_a n)_b is the actual rho Hessian, including the connection term. It satisfies

    H_ab=H_ba,   2 sum_b n_b H_ab/G_bb = n_a

at rho=1, the derivative of q(n)=rho²/2.

Parallelism of Clifford multiplication, Hodge and Theta gives nabla_a P(n)=P(nabla_a n). The label derivative is not zero:

    nabla_a I(w_ij)
      = -sum_b Gamma^i_ab e^b gamma_j
        +sum_b Gamma^b_aj e^i gamma_b.

Consequently

    nabla_a r = P(H_a)P(n)a + P(n)P(H_a)a
                 + P(n)^2 nabla_a I(w),
    D r = sum_a P(e^a) nabla_a r.                     (1)

D is the actual geometric first-order own-wedge term. There is no frozen-frame omission in (1). The sparse symbol implementation is independently checked against the complete ordered exterior/Clifford/Hodge expression, both on each seed and on each complete lower column.

The certificate separates the two normal-symbol derivative terms from the label-derivative term. Both omission controls are detected. The number of nonzero coordinates in the complete geometric columns, in label order, is

    25,24,24,24,24,14,14,24,14,24,58.

These are coefficient-support counts, not ranks or physical dimensions.

For extraction of the initial-face tangential operator, set Z=n-sharp/q(n), so d rho(Z)=1. The certificate also stores

    nabla_Z r,   D_tan r = D r - P(n)nabla_Z r.          (2)

Equation(2) depends only on the restriction of the seed field to rho=1: changing an extension by (rho-1)v changes its two terms by the same P(n)v. This is the initial-face action needed for kernel/image assembly. It is **not** yet a matrix of G_W in a complete basis. One must transport the entire field family and specify the radial frame before treating repeated point-vector actions as invariant closure.

## 4. Full interaction evaluator and the missing background input

For an arbitrary supplied connection one-form T and perturbation v, the producer implements the exact polarized interaction

    V_T v = -(2/3)*^-1{
       Theta(Tv+vT)+(Tv+vT)Theta-vTheta T-TTheta v }.

It checks this against [N(T+v,T+v)-N(T-v,T-v)]/2 on declared real-coefficient controls with several grades, and verifies linearity in T. No order-by-order h truncation is used in this evaluator. Thus the lower action on a seed can be evaluated as

    D r + h^-1 r + V_T r

once the full T is supplied. The controls are algebra tests, not certified finite-h stationary backgrounds.

The native stationary branch is analytically owned by the finite-dimensional implicit-function construction in wedge-shiab-dynamics §2. Its leading coefficient and existence do not supply evaluated full branch coordinates to this code. W2's stationary data are a different construction. This run therefore does not call V_T1 the actual finite-h interaction, nor claim the complete C_h block has been assembled.

## 5. What remains for the fixed-regulator estimate

The usable addition is an exact native geometric action and an interaction evaluator. Next assembly must retain field transport and generate a closed family, evaluate or rigorously represent the full native stationary background, and form the actual kernel/image blocks. Only then can it test the proposed finite-h cancellation with the original regulator and forced mixed response. The eleven point columns alone do not establish closure, the response, its spectrum, or a nonlinear inverse.

No claim of nonexistence follows from these outstanding implementation steps. No easier point limit replaces the fixed-h/fixed-R target. Eight full U01 obligations remain open.

## 6. Validation and continuation

The exact producer and deterministic replay pass38 grouped controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-native-lower-review.md) accepts this assembly scope. E/R/U=.60/.02/.38; outcome ESTABLISHED, Brier .3048. These are native algebra checks, not a proof-assistant certificate or a numerical solution theorem.

Counter496->497, LB327->328; Joint18/24 and Merge18/24 unchanged. B497 is the next ordinary B slot. Continue with the full native stationary-background representation and transport-aware closure; do not reinterpret these point columns as a closed matrix. Eight U01 obligations remain open, U03 deferred, E1 unspent/not ready.
