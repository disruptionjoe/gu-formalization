---
title: A residual-square layer needs a domain statement
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-2PLUS1
tier: T2
expected_delta: Classify mixed-endpoint versus fixed-endpoint selection for the finite regular
  first-order residual-square control; no native transfer assumed.
actual_delta: ESTABLISHED mixed-endpoint selection of the first-order shell in a regular finite coefficient
  system; fixed endpoint data need not select it. Native fermion/PDE transfer remains UNDETERMINED.
class_covered: Finite regular first-order complex coefficient histories with continuous K(t), fixed
  nonsingular auxiliary H and explicitly compared endpoint laws. No native PDE/Grassmann/physical-adjoint
  transfer.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/wedge-shiab-action-recheck-2026-11-27.md
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
- explorations/conditional-build/source-layer-state-closure-2026-11-28.md
source_bridge:
  status: conditional
  reason: Own-wedge and total-residual extension are repository constructions; source layering is
    not an operator identity or selected physical domain.
kill_condition: Only the explicitly stated algebraic inference or finite endpoint class is adjudicated;
  no SOURCE kill.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counter/evidence only.
---

# A residual-square layer needs a domain statement

program_target: BET-2PLUS1
tier: T2
expected_delta: Classify mixed-endpoint versus fixed-endpoint selection for the finite regular first-order residual-square control; no native transfer assumed.
actual_delta: ESTABLISHED mixed-endpoint selection of the first-order shell in a regular finite coefficient system; fixed endpoint data need not select it. Native fermion/PDE transfer remains UNDETERMINED.

**GU-COMPARATOR-ROUTING.** INTERNAL_STRUCTURAL_ONLY. [Method](../../lab/methods/source-native-comparator-routing.md). No conventional particle model or SOURCE mechanism is adjudicated. Transgression and residual-square controls are typed comparisons only.

```gu-typed-objects
result: finite residual-square endpoint and Cauchy-domain classification
carrier: finite C^n coefficient histories on an interval LAYER=toy CHIRALITY=N/A
pairing: fixed nonsingular auxiliary Hermitian H ON=finite_coefficient_histories
real_structure: complex commuting coefficients varied in real components; no physical bar identified
grading: ordinary commuting coefficient variables; no Grassmann or quantum interpretation
action_owner: repository-construction -- declared finite residual-square rival control
target: residual transport and endpoint selection MAP-TYPE=intertwiner
```

## Declared class and new delta

All active bets had8runs left at counter251. Choose2PLUS1 because the requested total-residual candidate touches its unresolved action/bar/domain bridge. One declared rival coefficient-square control; no new physical action adopted. Reuse source-layer-state-closure §5 and the August factorization: H2=J^dagger GJ, extra second-layer modes and the zero restricted Green form are already owned. **New delta:** classify the mixed endpoint law and the exact extra Cauchy datum for a regular first-order residual. No claim that squaring by itself cures positivity or yields a family count.

Let psi:[0,L]->C^n, K(t) continuous, H fixed nonsingular Hermitian (may be indefinite), Dpsi=psi'−Kpsi=r. The auxiliary real functional is I2=1/2 integral r†Hr. Variation of real and imaginary components gives

    p=Hr,  p'=−K†p,
    delta I2=Re[p†delta psi]_0^L + bulk,
    psi'=Kpsi+H^-1p.

Adjoint ODE uniqueness, not positivity, controls the extra branch. This is a commuting coefficient control; no physical adjoint, Grassmann norm, common native PDE domain or source total-residual action is assumed.

| Declared law | Exact result |
|---|---|
| psi(0) fixed, psi(L) free | Natural endpoint condition p(L)=0 implies p=r=0 everywhere. Stationary histories are exactly Dpsi=0 with the fixed initial state. |
| Cauchy psi(0),p(0) arbitrary | 2n complex initial coordinates; p(0)=0 is the n-coordinate restriction restoring the first-order shell. This is not a physical degree count. |
| Both psi endpoints fixed | No natural p endpoint condition; extra residual solutions can occur. |

Scalar control D=d/dt−lambda, real lambda>0: psi=a exp(lambda t)+b exp(−lambda t), r=−2lambda b exp(−lambda t). The mixed endpoint forces b=0. The two-endpoint matrix has determinant −2sinh(lambda L), so arbitrary prescribed endpoints determine a stationary history, and it is first-order iff psi(L)=exp(lambda L)psi(0). This scalar uniqueness is not generalized to indefinite matrix systems at conjugate endpoints.

The mixed rule is **declared**, not selected by GU. It demonstrates that the second layer's solution space depends on its domain. Redundancy means first-layer solutions solve the square equations; it does not establish the reverse implication without a domain law. Retaining a boundary condition in the inventory is therefore concrete, not an invocation of a vague missing datum. No first-order gauge or causal physical selection follows from terminal uniqueness in this control.

**ESTABLISHED** endpoint/Cauchy classification; **RULED OUT** automatic converse solely from residual squaring in the declared class; **UNDETERMINED** transfer to the completed interacting fermion PDE and physical pairing. This ODE statement is signature independent; the motivating completed carrier is GU* K95. Forecast attempt13 for adjoint-current (historical count incomplete). Counter251->252; BET-2PLUS1 16->17,7remaining. No ledger or generation result. `linkage`: source bosonic square, declared total residual and adjoint/domain requirements; native current remains gated.

## Verification and custody

[Exact probe](../../tests/program-focus/action_reconstruction_probe.py), [certificates](../../lab/process/action-reconstruction-certificates.json), [limited Lean](../../Lean/GUFormalization/ActionTransgression.lean), [internal review](../../lab/process/hostile-reviews/2026-12-03-action-reconstruction-review.md), [run evidence](../../lab/process/action-reconstruction.json). Forecast753334a2d preceded computation. The finite ODE proof above is supplemented by exact controls; Lean certifies only named finite coefficient identities. No physical norm, boundary law, action or measure adopted. No SOURCE/ledger/pillar/choice-budget change.
