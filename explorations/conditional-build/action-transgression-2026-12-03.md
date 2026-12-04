---
title: Own-wedge transgression identity and the limits of the inserted form
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Resolve the declared transgression or residual-boundary identity without physical
  adoption.
actual_delta: ESTABLISHED exact half-transgression, odd-insertion differential formula and owned connection
  potential; boundary-only inference RULED OUT in the universal matrix grammar. Native gauge/physical
  boundary selection remains UNDETERMINED.
class_covered: Universal matrix exterior algebra with graded cyclic trace; Theta degree11, compatible-reference
  specialization; GU* K95 owner kept distinct.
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

# Own-wedge transgression identity and the limits of the inserted form

program_target: LB-CLASS
tier: T1
expected_delta: Resolve the declared transgression or residual-boundary identity without physical adoption.
actual_delta: ESTABLISHED exact half-transgression, odd-insertion differential formula and owned connection potential; boundary-only inference RULED OUT in the universal matrix grammar. Native gauge/physical boundary selection remains UNDETERMINED.

**GU-COMPARATOR-ROUTING.** INTERNAL_STRUCTURAL_ONLY. [Method](../../lab/methods/source-native-comparator-routing.md). No conventional particle model or SOURCE mechanism is adjudicated. Transgression and residual-square controls are typed comparisons only.

```gu-typed-objects
result: action identity and variational-domain classification
carrier: matrix-valued exterior forms on Y14; separately finite coefficient histories LAYER=ambient CHIRALITY=N/A
pairing: graded cyclic real trace; separately fixed nonsingular auxiliary Hermitian form ON=declared_bosonic_forms_or_coefficient_histories
real_structure: real normalized trace and complex coefficient control; no physical bar identified
grading: exterior degree; independent field variation; coefficient histories not quantized fermions
action_owner: repository-construction -- own-wedge; declared residual-square rival separately typed
target: transgression and boundary-current identities MAP-TYPE=intertwiner
```

## Reuse and question

Unweighted path-average coefficients and the source Chern–Simons comparison were already recorded in SC-ACT-01 and draft p57eq12.4. No novelty or fresh credit for discovering those coefficients. The new calculation is the **Theta-inserted transgression remainder**, checked against the existing full connection variation, with a dimension-correct countercontrol. Basis79bc3d53b; due LC251 completed first. Target LB-CLASS; no class-C change. Observer-readout premise: not applicable. Property layer: local action and variational current, not positive physical state space.

All products are ordinary matrix exterior products; the trace is graded cyclic. Set A_t=B+tT, A=A_1, F_t=F_B+tD_BT+t²T², C=integral_0^1 F_t dt. Curvature uses F=dA+A²; brackets of odd one-forms are graded, so [T,T]=2T². These conventions are explicit: historical source glyphs do not silently settle them.

## 1. Ordinary transgression — ESTABLISHED

    Q3(A,B)=2 integral_0^1 tr(T F_t)dt
           =2 tr(TF_B)+tr(T D_BT)+(2/3)tr(T³)=2 tr(TC).
    dQ3=tr(F_A²−F_B²).

Thus the requested half identity is **exact**, without an extra exact-form ambiguity. In a common local trivialization, CS3(A)=tr(A dA+(2/3)A³) gives

    Q3=CS3(A)−CS3(B)+d tr(BT).

That is where the exact-form correction enters. Neither Q3 nor its half is asserted exact in general. This is standard quadratic Chern–Weil transgression, not a novel GU theorem; see [Mora et al., hep-th/0601081](https://arxiv.org/abs/hep-th/0601081).

## 2. Odd matrix insertion — ESTABLISHED with degree ceiling

For degTheta=11 define

    QTheta=integral_0^1 tr[Theta(T F_t+F_t T)]dt.

Graded cyclicity, not an ungraded trace rearrangement, gives

    QTheta=−tr[T(Theta C+C Theta)]=L_w.

With D_t=D_(B+tT), Bianchi D_t F_t=0 and D_tT=partial_tF_t imply

    d QTheta=−tr[Theta(F_A²−F_B²)]+RTheta,
    RTheta=integral_0^1 tr[(D_BTheta+t[T,Theta]_gr)(T F_t+F_t T)]dt,
    [T,Theta]_gr=TTheta+ThetaT.

Indeed D_t(TF_t+F_tT)=partial_t(F_t²), and differentiation past odd Theta gives the minus sign. This proves the formula for every associative matrix exterior algebra, not merely sampled matrices.

On the compatible reference D_BTheta=0, only its explicit contribution disappears. The t[T,Theta]_gr contribution need not disappear. Parallel transport along the entire A_t path is a stronger condition. In the free algebra, setting F_B=D_BT=D_BTheta=0 leaves RTheta=tr(Theta T⁴), demonstrating why dropping the path term is not a universal identity.

**Degree warning:** dQTheta, RTheta and Theta F² all have degree15. They are identically zero on actualY14. This formal differential identity does not exhibit nonzero native14D flux, a boundary charge or a local obstruction. Nor would RTheta=0 imply that the14-form action were a boundary functional.

### Dimension-correct control

On a14D coordinate patch take Theta=I dx1...dx11, B=0, and constant T with remaining coefficients E12,E21,diag(1,−1). Then D_BTheta=D_tTheta=0. The alternating matrix trace is6; QTheta=4 vol14 and the cubic Euler contraction for deltaT=T is12 vol14. A compactly supported variation supplies the same nonzero interior Euler coefficient. Hence even a central, path-parallel insertion need not give a boundary-only action. This is a2x2 matrix comparator, **not GU's canonical Clifford insertion**.

For the actual own-wedge reference, the already-owned nonzero J at T=0 (normalized squared contraction −2115/8 in wedge-shiab-dynamics) independently prevents treating L_w as a pure boundary term. That native result is reused, not inferred from the formal15-form remainder.

## 3. Boundary potential and Ward identities

The complete connection-derivative variation at temporarily fixed geometric structures is

    delta L_w=tr(deltaT E_T+deltaB E_B+deltaTheta E_Theta)+d theta_conn,
    theta_conn=tr[(deltaB+deltaT/2)(ThetaT−TTheta)].

The probe reproduces this potential and verifies cancellation of every D_B(deltaT),D_B(deltaB) term. Terms proportional to D_BTheta remain in the Euler rows; at compatibility they vanish, while the cubic and curvature Euler terms remain. This agrees with the owned action-recheck; no new endpoint equation is substituted for its corrected wedge equation.

This is the **variation potential of the inserted transgression**. It is not simply the ordinary local exact correction tr(BT), nor a selected boundary counterterm. Primitive substitution B=A0[g]^epsilon adds the metric chain-rule concomitant; Hodge/mass variations and corners remain as in boundary-phase-space.

The epsilon redundancy and temporal natural Ward identities remain those already derived from the full primitive symmetries. The identification supplies no new gauge degeneracy, no completion of Omega/chi, and no proof of the local dilation bulk identity. Temporal Ward Xi=0 is not promoted to first-classness.

**Status:** identities ESTABLISHED; universal boundary-only inference RULED OUT; physical/current/boundary realization UNDETERMINED. Signature independent algebra; native reference witness K95-scoped. New scientific counter252->253/LB144->145. Action-reconstruction attempt1 in the current ledger; earlier related action studies are not exhaustively counted. `linkage`: same T,B,Theta,C support the first action and its connection potential; no positivity or boundary gate closes.

## Verification and custody

[Exact probe](../../tests/program-focus/action_reconstruction_probe.py), [certificates](../../lab/process/action-reconstruction-certificates.json), [limited Lean](../../Lean/GUFormalization/ActionTransgression.lean), [internal review](../../lab/process/hostile-reviews/2026-12-03-action-reconstruction-review.md), [run evidence](../../lab/process/action-reconstruction.json). Forecast753334a2d preceded computation. Universal algebra proofs above are supplemented by exact normal forms; Lean certifies only named finite coefficient identities. No physical norm, boundary law, action or measure adopted. No SOURCE/ledger/pillar/choice-budget change.
