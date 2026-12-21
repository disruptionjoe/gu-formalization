---
title: Exact finite initial metric matching does not propagate under connection evolution alone
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 659cc8e905cc1f16494d2ed9a9d48dcf04a5b7ff
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test metric residual preservation on actual nonlinear connection solutions.
actual_delta: ESTABLISHED actual connection families with arbitrarily many exact zero initial metric time jets and a nonzero next jet; full coupled solutions UNDETERMINED.
class_covered: One fixed B457/B458 small-h constant-eta zero-matter analytic system, one clock and ordinary fixed fibre regulator, all finite initial time-jet orders.
premises:
- explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md
- explorations/conditional-build/d2-quantitative-harmonics-2026-12-21.md
- explorations/conditional-build/d2-temporal-response-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native reconstructed equation comparison on a local regulated domain, not a physical state/domain or SOURCE verdict.
kill_condition: The witnesses do not exclude full coupled solutions, a stronger action-owned admission condition or evolving basic metrics.
---

# Initial metric matching is not an automatic preservation law

**ESTABLISHED:** fix one of the owned small-h systems, its clock and its ordinary fibre regulator. For every finite m>=0, there are arbitrarily small actual nonlinear connection solutions for which all ten original metric residual components and their first m time derivatives vanish exactly at t=0, but the next time derivative is nonzero. The connection equation holds exactly throughout their common local domain. Thus finite initial metric-residual time-jet matching alone does not make the fixed-metric connection evolution solve the coupled system.

This is an actual-family statement, not a truncated formal solution. It is also not a statement that the ten metric equations are ten Hamiltonian constraints, nor a failure of a domain that additionally imposes full metric dynamics or spatial/fibre constraints. Full coupled L1/L2 remains **UNDETERMINED**; eight U01 obligations remain open. E1 is unspent; U03 follow-ups remain deferred.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: actual nonlinear connection families with finite initial metric matching and subsequent metric residual
carrier: native real primary-minus connection fields, fixed basic eta and zero matter LAYER=ambient CHIRALITY=N/A
pairing: original raw fibre-integrated weak metric covector ON=basic-metric-tests
real_structure: conjugate-completed analytic harmonic data giving real fields
grading: time jets and auxiliary amplitude, neither a physical constraint count nor modes
action_owner: repository-construction -- unchanged D2 Sw at zero matter
target: initial metric residual jets versus all-time compatibility MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: native preservation test; actual_delta: ESTABLISHED exact transient witnesses, full coupled preservation open.

## 1. Registration and the distinction from prior work

[B457](d2-nonlinear-domain-2026-12-21.md) and [B458](d2-quantitative-harmonics-2026-12-21.md) give one analytic connection-solution map and its original metric residual, with all nonzero harmonic response matrices invertible on one fixed system. They construct formal amplitude corrections for all time. They do not supply the exact finite **time-jet** witnesses below. [B461](d2-compatible-traces-2026-12-21.md) establishes general small analytic connection trace extension, with the integrated metric row explicitly separate.

[Preregistration](../../lab/process/d2-metric-initial-jets-preregistration-2026-12-21.json), published at `62a5ad28c`, fixes the transient polynomial and first metric coordinate before exact controls. E/R/U=.90/.01/.09; readiness-informed, one attempt, at most60 grouped controls. No cap is reopened and no canonical constraint classification is attempted. No new harmonic determinant or native coefficient bank is claimed here.

## 2. Fix the system once, before choosing the finite jet order

Use B458's fixed h, ordinary V, omega>0 and nested periodic analytic neighborhoods. Let B be its small real analytic input space, S:B->fields the actual nonlinear connection solution map and

    G(b)(t)=E_g(S(b))(t) in R^10.

S(0)=Tstar, G(0)=0, E_T(S(b))=0 exactly. G is analytic into a fixed smaller time strip, with zero temporal mean. Its derivative has an owned right inverse on every finite nonzero harmonic sum. More precisely, with the same ten seed data b_l and coordinate volume v_R,

    H_j(v)=h exp(i j omega t) sum_l b_l [v_R Q_j]^-1_(l,a) v_a,
    DG(0) H_j(v)=exp(i j omega t) v,   j>=1.             (1)

This is minus B457's cancelling lift; h and raw volume are not omitted. The formula is on the complexification. Taking real parts, equivalently half the sum with the conjugate, gives real fields and residuals. No zero-frequency inverse is introduced.

All h, V and omega choices precede m below. The common analytic ball and geometric domain are unchanged. Individual finite correction norms and allowable amplitudes can depend on m.

## 3. Every finite metric time jet can be adjusted independently

Define the bounded finite output map

    J_m f=(f(0),f'(0),...,f^(m)(0)) in R^(10(m+1)).

Boundedness follows from Cauchy estimates on the fixed output strip. The scalar matrix

    V_ell,j=(i j omega)^ell,  ell=0,...,m, j=1,...,m+1

is invertible: its Vandermonde determinant is the product of the nonzero differences i omega(j-k). For any prescribed real scalar jet d, solve V a=d over C and take Re sum_j a_j exp(i j omega t). Its real derivatives at zero are d. Apply (1) componentwise to obtain a real finite-rank map

    R_m:R^(10(m+1))->B,
    J_m DG(0) R_m=Id.                                  (2)

This is an exact finite-dimensional right inverse. It asserts neither a bounded inverse on all temporal functions nor a bound uniform in m. The real-part operation is essential: this is not a complex-only family disguised as a real solution.

## 4. A zero-mean tangent with its first nonzero jet prescribed

Put n=m+1 and fix v=(1,0,...,0) in the owned metric-row ordering. Define

    p_n(t)=Re[i^(-n) exp(i omega t)(exp(i omega t)-1)^n].  (3)

Its only frequencies are +/-1,...,+/-(n+1), so it has zero mean and respects the owned output restriction. Expanding at zero gives

    p_n(t)=omega^n t^n+O(t^(n+1)),
    p_n^(ell)(0)=0 for ell<n,
    p_n^(n)(0)=n! omega^n !=0.                           (4)

Use(1) on its finitely many coefficients to produce a real input psi_m with

    DG(0) psi_m=p_n(t) v.

Thus J_m DG(0)psi_m=0, while the next output derivative is nonzero. In particular DS(0)psi_m cannot vanish as a field, since its metric linear response is nonzero. This is not a physical inequivalence or instability assertion.

## 5. Exact nonlinear initial matching

For real sigma and a in R^(10(m+1)), let

    F_m(sigma,a)=J_m G(sigma psi_m+R_m a).

It is a finite-dimensional real analytic map, F_m(0,0)=0 and D_a F_m(0,0)=Id by(2). The ordinary analytic implicit-function theorem gives a unique small analytic a(sigma) with

    a(0)=0,  a'(0)=0,  F_m(sigma,a(sigma))=0.            (5)

The zero first derivative follows from J_m DG(0)psi_m=0. Shrink sigma so the input remains in B's original small ball. Then

    T_sigma=S(sigma psi_m+R_m a(sigma))                  (6)

is an **actual** nonlinear native connection solution on the owned common domain, and all ten metric residual jets0..m vanish exactly, not merely to a finite amplitude order. Its next derivative obeys

    partial_t^(m+1) E_g(T_sigma)|0
       =sigma (m+1)! omega^(m+1) v+O(sigma²).            (7)

For every sufficiently small nonzero real sigma this vector is nonzero. Analyticity in t makes the metric residual nonzero at arbitrarily close nonzero times: its leading time term is order m+1. No quantitative instability rate or duration is inferred. The field depends nontrivially on time, since a base-independent field has identically zero metric residual in this class.

For each finite m there is its own amplitude interval. There is no claim of a uniform nonzero amplitude as m->infinity, or one analytic field with every initial derivative zero yet nonzero residual later. The latter would contradict analyticity. No contradiction with B457's all-amplitude-order formal repair arises: it is a different matching problem, and neither construction establishes full coupled convergence.

## 6. What this means for L2

The exact kernel constraint of the connection equation is preserved by these fields, as B461 requires. The independent integrated metric equation is not automatically preserved by that fact. Its vanishing, even together with any chosen finite number of initial time derivatives, does not characterize an invariant admissible set inside this broad connection-solution class.

Surviving possibilities include imposing the full metric equation as part of coupled dynamics, an action-derived equality condition involving fibre/spatial data, or a stronger invariant admission domain. This run supplies none of them and rules none out. It does not identify lapse/shift constraints, test the capped Legendre classification, or declare a general failure of diffeomorphism covariance. The fixed regulator and all original weak terms remain precisely those of the reused owners.

The next native step must produce an actual coupled extension or an additional owned preserved restriction, rather than treating finite initial metric matching as sufficient. No repeated higher finite time-jet checks are needed after this all-finite-m argument.

## 7. Verification and postflight

[Probe](../../tests/program-focus/d2_metric_initial_jets_probe.py), [certificate](../../lab/process/d2-metric-initial-jets-certificates.json), and [independent review](../../lab/process/hostile-reviews/2026-12-21-d2-metric-initial-jets-review.md) cover the finite Vandermonde/real-completion identities, zero-mean transient jets, h/volume lift and the nonlinear matching inference. Native applicability is the fixed analytic solution/response proof, not a toy computation or numerical continuation. No Lean certification is claimed.

Eight full U01 obligations remain, with no additions or closures. E1 remains unspent/not ready. U03 follow-ups stay deferred after its bounded comparison. LC463 is due next; the subsequent ordinary slot returns to the native full metric compatibility problem.
