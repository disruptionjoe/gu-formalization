---
title: Partial terminal records and residual-layer selection
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: BET-2PLUS1
tier: T2
expected_delta: Extend finite residual-layer domain classification to partial record
  endpoints and positive versus indefinite auxiliary Gram controls.
actual_delta: ESTABLISHED partial-record conormal condition and positive-Gram selection
  criterion; an indefinite null residual can preserve the same terminal record as
  the first-order shell.
class_covered: Finite regular commuting coefficient residual-square control with continuous
  K(t), fixed nonsingular Hermitian H, fixed initial state and prescribed full-row-rank
  terminal record Mpsi(T). No native fermion/physical boundary law.
premises:
- explorations/conditional-build/bet-2plus1-residual-boundary-2026-12-03.md
- explorations/conditional-build/john-view-transfer-2026-11-30.md
source_bridge:
  status: conditional
  reason: Own-wedge and total-residual extension are repository constructions; source
    layering is not an operator identity or selected physical domain.
kill_condition: Only the explicitly stated algebraic inference or finite endpoint
  class is adjudicated; no SOURCE kill.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counter/evidence only.
---

# Partial terminal records and residual-layer selection

program_target: BET-2PLUS1
tier: T2
expected_delta: Partial-record boundary classification with explicit indefinite control.
actual_delta: ESTABLISHED finite conormal/Gram criterion; unchanged coarse endpoint can hide residuals with indefinite H.

GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY. Finite residual-square comparator only, not a SOURCE action or 2+1 family count. [Routing](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: partial-record terminal selection
carrier: C^n coefficient histories and C^r terminal records LAYER=toy BRIDGE=finite-residual-control CHIRALITY=N/A
pairing: fixed nonsingular auxiliary Hermitian H ON=finite_commuting_coefficients
real_structure: complex commuting fields varied through real components; physical bar unassigned
grading: first-order shell vs residual branch, not particles
action_owner: repository-construction -- finite residual-square rival control
target: terminal record and residual transport MAP-TYPE=homomorphism
```

## Preflight and owned extension

Due LC263; all active bets17/24, choose BET-2PLUS1 at tie because its prior finite residual-layer domain control is the direct owner. This is a new partial-record endpoint classification, not a rerun or a native generation result. Criteria and H=I / separate H=diag(1,-1) controls fixed in0754f0fd0. No physical boundary choice adopted. This LC result is not absorbed into a scientific matrix row.

Reuse r=psi'−Kpsi, p=Hr, p'=−K†p from the prior finite action. Fix psi(0)=x0 and **Mpsi(T)=d**, where M:C^n→C^r is onto. Allowed endpoint variations lie in ker M. Thus stationarity requires

    p(T) ∈ (ker M)^perp = im M†,
    p(T)=M†lambda,

with orthogonality here only the auxiliary coordinate duality. It does not require p(T)=0 unless every endpoint variation is allowed (r=0).

Let Phi(t,s) be the invertible propagator of K. Exact adjoint transport and variation of constants give

    p(s)=Phi(T,s)† M†lambda,
    psi(T)=Phi(T,0)x0 + W_T M†lambda,
    W_T=integral_0^T Phi(T,s) H^-1 Phi(T,s)† ds,
    M W_T M†lambda = d−M Phi(T,0)x0.                 (1)

This is the partial-record endpoint equation. W_T is Hermitian; it need not be positive or invertible when H is indefinite. The terminal residual momentum has r complex free coordinates before imposing (1), not a physical degree count. Existing coefficient ranks F128/O384/Oall1408/M1536 illustrate how many endpoint conormal coordinates would be retained **if** used as M in this finite comparator; that does not instantiate a native action/adjoint transfer.

## Positive auxiliary control

If H>0 and T>0, W_T>0 because Phi(T,s) is invertible and the integrand is positive on every nonzero vector. Onto M implies M† injective, hence M W_T M†>0. Equation(1) has a unique lambda. Its stationary history lies on the first-order shell exactly when

    d = M Phi(T,0)x0.

An arbitrary prescribed terminal record is therefore a selection input and can require a nonzero residual; without the positive-H (or suitable endpoint nonsingularity) hypothesis, coarse agreement alone is not an automatic first-layer selection theorem.

Exact2D control: K=diag(1,-1), H=I, T=log2, M=(1,1), x0=0,d=1. W_T=diag(3/2,3/8), M W_T M†=15/8, p(T)=(8/15,8/15), psi(T)=(4/5,1/5). The natural conormal condition holds; r is nonzero. Direct differentiation checks both Euler equations and endpoints.

## Indefinite auxiliary control

Take the separately declared K=0,H=diag(1,-1), M=(1,1), x0=0,d=0. For every scalar a,

    psi(t)=(a t,−a t),   r=(a,−a),   p=(a,a).

The bulk and natural endpoint equations hold, and the terminal record is exactly the same zero record as the first-order solution. For a≠0 the residual is nonzero, while r†Hr=0. Here M W_T M†=0. Thus the positive-control implication “matching the first-order terminal record selects its shell” does not extend to indefinite H without a further nondegeneracy/domain condition. This is the explicit finite countercontrol, not a GU positivity verdict or a native boundary no-go.

## Result and scope

**ESTABLISHED:** equation(1), its positive-H uniqueness/shell criterion, and the indefinite stationary null-residual family. **UNDETERMINED:** a native physical adjoint/measure, coupled fermion/PDE boundary transfer, any recursive commit law or 2+1 realized family count. No claim about a boundary instrument being physical follows from a variational endpoint calculation.

21 exact checks in [probe](../../tests/program-focus/residual_record_endpoint_probe.py), [certificate](../../lab/process/residual-record-endpoint-certificates.json), plus scoped internal T2 review. Reproduce with `python3 tests/program-focus/residual_record_endpoint_probe.py --verify` (SymPy). No Lean/full-PDE claim. Forecast LC E with .8 prior, Brier .065; reported adjoint-current attempt lower bound14, older undocumented attempts unknown. Counter263→264; BET-2PLUS1 17→18,6remaining; LB153 unchanged. SOURCE, ledger, pillars and physical choice budget unchanged. `linkage`: residual-layer selection is a domain question; no native interface hierarchy or causal write rule supplied. Continue OA2-N under the separate unchanged packet authorization.
