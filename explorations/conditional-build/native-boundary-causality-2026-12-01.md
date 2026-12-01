---
status: exploration
doc_type: structural-result
created: '2026-12-01'
program_target: LB-CLASS
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Conditional-build evidence only; source, ledger, pillar and choice-budget verdicts unchanged.
title: The mixed-boundary current has a native future-tail response
expected_delta: Test whether the full mixed-boundary response supplies future-independent current records; distinguish
  unrestricted probes from on-shell histories.
actual_delta: The terminal-matched bar extension responds to future coefficient changes even at fixed current state
  and barred record. The native upper-lower product has a nonzero -3 gamma04 block; the fixed-terminal full response
  also has a nonzero 114 gamma04 block. A causal current cannot be inferred from this one-history boundary functional.
  On-shell future-intervention transfer remains unbuilt.
class_covered: GUstar K95 same graph and mixed endpoint comparator; actual John coefficient directions at phase
  zero, arbitrary bounded smooth off-shell external control histories on the owned base-space interval. Not two
  on-shell connection histories with identical pasts.
premises:
- explorations/conditional-build/native-boundary-current-2026-12-01.md
- explorations/conditional-build/native-graph-variation-2026-12-01.md
kill_condition: A nonzero future-tail response excludes future-insensitive readout in this unrestricted external-control
  class; without an admitted physical future-intervention bridge it is not a source or commit kill.
source_bridge:
  status: conditional
  reason: SC-OP-04 and source p46 eq9.16-20 supply independent bars, not a physical adjoint or endpoint law. SC-META-52
    leaves the ambient boundary problem open. This tests the owned K95 base-space member only.
---

program_target: LB-CLASS
tier: T1
expected_delta: Test whether the full mixed-boundary response supplies future-independent current records; distinguish unrestricted probes from on-shell histories.
actual_delta: The terminal-matched bar extension responds to future coefficient changes even at fixed current state and barred record. The native upper-lower product has a nonzero -3 gamma04 block; the fixed-terminal full response also has a nonzero 114 gamma04 block. A causal current cannot be inferred from this one-history boundary functional. On-shell future-intervention transfer remains unbuilt.

# A full variational current is not automatically a causal record

**ESTABLISHED:** exact future-tail dependence of the terminal-matched current in the declared external-control class, with native John witnesses. **RULED OUT:** identifying that one-history mixed-boundary response with an unconditional future-insensitive current record for all such controls. **NOT MODELED / UNDETERMINED:** whether two full coupled, CW-admitted physical histories with the same past realize those variations, or whether another physical state/boundary law supplies a causal current. No GU acausality or physical commit no-go is claimed.

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Variational response, conditioned boundary data and causal expectation are different objects.

```gu-typed-objects
result: native future-tail test of mixed endpoint response
carrier: completed K95 E1920 and V1536 LAYER=observed BRIDGE=owned-adapted-frame-vertex CHIRALITY=S-FULL-DIRAC
pairing: independent covector-state evaluation ON=coefficient-task
real_structure: no physical positive adjoint selected
grading: full scalar/oneform carrier and Clifford grades
action_owner: repository-construction with independent-bar structural grammar
target: future dependence of graph/bar current MAP-TYPE=restriction
```

## 1. Preflight and class distinction

Counter201 LB-CLASS, T1. The preceding calculation supplies a full response instead of the unchanged bare-current proxy. The live discriminator is now causal export. Before calculation: zero future-tail product permits this factorization; nonzero product kills it in the stated control class; missing on-shell intervention map remains open. No new background, seed, norm, bath or discrete record rule. `observer_readout_premise`: same shared domain, global indefinite state and partial/moving views; no demand that an individual view predict alone. `property_layer`: candidate shared current record. `close_match`: a two-ended response functional versus a retarded readout, specified below without identifying either as GU physics.

The two actual John quadrature histories are linear on-shell and have their checked quadratic completion. Multiplying one by a future-supported time cutoff generally does NOT solve the connection equation. Accordingly the variations in this note are bounded smooth external source probes/off-shell action variations. They are legitimate derivatives of the structural functional, but physical intervention admissibility is an additional bridge. The result must not be summarized as two CW-admitted worlds with the same entire past.

## 2. Future dependence at fixed current summaries

Hold U(t,0), hence L_t,P_t, fixed while changing the history after t. Let V=U(T,t), K=V U(t,0)J, P_T=M K. In the [mixed-boundary extension](native-boundary-current-2026-12-01.md),

    E_t^[T]=P_t P_T^-1 M V.

At fixed local coordinates v,lambda its change is

    delta E_t=P_t P_T^-1 M delta V (I-L_t E_t).           (1)

Therefore delta E_t L_t=0: the two bars agree on every currently admitted state. But for an insertion C_now,

    delta j_now=lambda (delta E_t) C_now L_t v           (2)

need not vanish. The future can alter an unrecorded barred component that an interaction probes.

At small time near the phase-zero event, a future probe in direction C_future has delta V=epsilon C_future to first order in its integrated pulse area, with the background propagators approaching I. Equations(1)–(2) then have leading coefficient

    lambda M C_future H X C_now J v.                     (3)

For both directions equal to the actual real John event insertion C_R, the exact entire block(11,1) is

    [M C_R H X C_R J]_(11,1)=-3 gamma_(0,4).             (4)

There are11 nonzero blocks. Smooth spatial packets detect (4). For disjoint smooth probe pulses separated by small positive times, strong continuity on the common smooth core preserves a nonzero bilinear response for some rows/columns and sufficiently small interval. No operator-norm Taylor expansion of the unbounded spatial generator or numerical coupling radius is claimed.

This comparison fixes the current restricted row lambda. It need not keep the terminal row b fixed. With b fixed instead, the complete variational response(4) of the companion is already future dependent through U(T,t). Its small-time two-insertion coefficient is M C_R C_R J, with entire block(0,1)

    [M C_R C_R J]_(0,1)=114 gamma_(0,4).                 (5)

Thus the dependence is not created solely by renormalizing lambda. These are two explicitly different conditioning protocols; neither is an unconditional observed probability law.

## 3. Finite controls and the one-history variational restriction

Take M=(1,0), J=M^T, C_now=[[0,0],[1,0]], C_future=[[0,1],[0,0]], and future evolution V=I+f C_future. Then P_T=1, E=(1,f), EJ=1. The present insertion current is lambda f v: current summaries are unchanged while future f changes it. A tangent insertion I gives no such effect. With two ordered pulse parameters x,y the endpoint functional is W=-(1+xy), so its mixed Hessians both equal -1.

More generally, for any twice differentiable scalar one-history endpoint functional with commuting even controls, its second variation is symmetric. If its gradient were required to be strictly retarded off the time diagonal, symmetry would force the advanced and retarded off-diagonal kernels both to vanish. This is a scope statement about response gradients, not a prohibition on causal dynamics from a local action. A local Euler system may have retarded solutions; a two-ended generating functional is a different object. Native(5) supplies an off-diagonal response in this comparator, so it cannot be relabeled an unconditional retarded current without additional state/response structure.

## 4. What this changes, and what it does not

| Requirement on this same mixed-boundary candidate | Finding |
|---|---|
| Independent-bar action and complete source response | ESTABLISHED, companion |
| Terminal extension compatible with dual evolution | ESTABLISHED, conditional and unselected |
| Current determined by present shared state/bar summaries for all future external controls | RULED OUT by(4) |
| Full fixed-terminal response future independent | RULED OUT by(5) |
| Physical causality or commit on coupled CW-admitted histories | NOT MODELED / UNDETERMINED; intervention/domain map missing |
| Physical positive reality / probabilities | NOT MODELED / UNDETERMINED |

**Linkage:** the same upper/lower John blocks that produce parameter curvature and dual-current ambiguity now locate a future-tail effect. This identifies the exact information that a boundary-conditioned bar can carry. It does not establish an arrow, a memory mechanism, superluminal signaling or a discrete observer bit. No physical rule is adopted and10/4/net6/0 is unchanged.

**Postflight / reranking:** this completes the immediate endpoint-law comparator. Source custody selects neither the initial-dual nor terminal-dual prescription. Further arbitrary endpoint variants under the same missing physical map are low value. The strongest successor is a source/common-domain discriminator: identify whether the released joint Euler/normal-jet system supplies a physical bar and response law, or prove a structural compatibility condition on that class. For causal-record credit specifically, an allowed future intervention class and a measured/current map are required. A continuum bath or another freely chosen positive norm does not supply them. No source, ledger or pillar change.

## Doubled-history exploration follow-up

The [CTP initial-dual exploration](ctp-initial-dual-current-2026-12-01.md) records a formal doubled-history comparator and five finite symbolic controls checked against `50bc4e22a`. Its coefficient-level causal/variational response survives; physical reality, positivity and the actual John/common-domain extension remain incomplete. Terminal gluing replaces fixed terminal literal bars; the present one-history result and M C_R H incompatibility are unchanged. No priority or verdict change.
