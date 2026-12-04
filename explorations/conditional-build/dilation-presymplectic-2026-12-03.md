---
title: 'Dilation presymplectic test: tangent domain before charge'
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Distinguish gauge, bulk charge and boundary charge using the native action and an
  explicit domain.
actual_delta: Explicit full-potential assembly and native tangency obstruction; native bulk/boundary
  nullity remains UNDETERMINED. Proper-time control and trace-relative-lapse decomposition established.
class_covered: GU* K95 held own-wedge epsilon=1 eta=0 action, closed base R times T3, native compact
  fibre reference; separately labeled frozen printed LC control and finite symplectic controls. No
  boundary law or measure selected.
premises:
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
- explorations/conditional-build/temporal-dilation-quotient-2026-12-03.md
- explorations/conditional-build/requirements-native-chain-2026-12-03.md
source_bridge:
  status: conditional
  reason: Own-wedge is a repository construction, not an identified printed/fermion action; SC-META-52
    supplies no boundary realization.
kill_condition: A completed native contraction or integrable charge on an explicitly admitted domain
  supersedes the UNDETERMINED disposition; countercontrols only refute their stated implications.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counters/evidence only; no scientific cell, source, ledger, pillar or adopted
  physical choice.
---

# Dilation presymplectic test: tangent domain before charge

program_target: LB-CLASS
tier: T1
expected_delta: Distinguish gauge, bulk charge and boundary charge using the native action and an explicit domain.
actual_delta: Explicit full-potential assembly and native tangency obstruction; native bulk/boundary nullity remains UNDETERMINED. Proper-time control and trace-relative-lapse decomposition established.

```gu-typed-objects
result: dilation status and scoped controls
carrier: own-wedge base metric and ambient connection displacement; distinct printed LC control LAYER=ambient BRIDGE=own-wedge-canonical-variation CHIRALITY=N/A
pairing: real trace/form action pairing; not a positive physical norm ON=bosonic_boundary_fields
real_structure: real primary-minus coefficient grammar
grading: differential-form and field-space degrees, not particles
action_owner: repository-construction -- own-wedge first action; printed control separately typed
target: native phase-space/charge requirements MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING.** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). Standard symplectic/Noether/FP machinery is a comparator until the native map and domain are supplied. No single global positive observer or unchanged positive full-carrier readout is assumed. Property layer: admitted action phase space, boundary and physical output. This result does not identify those with coefficient F/M/J maps.


**ESTABLISHED at scope:** the contraction assembly below and failure of fixed-box tangency. **UNDETERMINED:** whether temporal dilation is null on a completed admitted solution space. A non-tangent vector has no contraction as a vector on that phase space; its moving-face flux is not evidence for H-P or H-B.

## T1: retain both primitive sectors

Use boundary-phase-space's potential, K=Theta T−T Theta (degree12):

    theta_conn(delta)=tr[(delta B+delta T/2)K],
    theta_geom^mu[p]=f_I^(mu nu) partial_nu p^I
                        +(g_I^mu−partial_nu f_I^(mu nu))p^I.

The second expression results from the primitive metric chain rule; beta[p]=delta B contains second base derivatives. f,g contain native Euler/geometry contractions, not freely adjustable coefficients. For commuting variations, with omega(delta1,delta2)=delta1 theta(delta2)−delta2 theta(delta1),

    omega_conn(delta_dil,delta)
      = tr[(delta B+delta T/2) delta_dil K
            −(delta_dil B+delta_dil T/2) delta K],
    delta K=deltaTheta T+Theta deltaT−deltaT Theta−T deltaTheta.

Add the antisymmetrized variation of theta_geom and the boundary intersections exactly once. For field-dependent extensions use the field-space exterior derivative, subtracting theta([delta_dil,delta]); the displayed commuting formula is a chart formula, not permission to drop that term. The already owned canonical corner shift (1/2)<w,M Q2> must be retained. The remaining theta -> theta+delta b+dY ambiguity changes omega by d(delta1Y(delta2)−delta2Y(delta1)); no b or Y is chosen here.

This assembly does **not** evaluate the complete f,g, Omega/chi or mixed linearized solution space. Those are owned computations left unfinished, not missing source formulas. Covariant phase space can bypass completion of canonical Omega/chi; the immediate computational gap for this test is the full primitive metric contraction, not a logical requirement to finish the canonical chain first. In particular, imposing only the connection linearized equation does not define an arbitrary admitted variation of the coupled primitive system.

| Trace/domain class actually inspected | Result |
|---|---|
| Closed base, fixed native fibre box | ESTABLISHED non-tangency: at y00=−b, Z(y00)=2ab; nonzero dilation moves the face. Full contraction on this fixed-domain phase space is undefined, not nonzero. |
| Owned radial/maximal-isotropic connection traces, metric boundary jets fixed | Connection flux feasibility survives, but dilation changes the fixed metric boundary data (flat connection jets may remain zero); this is not a tested total dilation phase space. UNDETERMINED extension. |
| Transported regulator embedding | delta X=−Z cancels domain motion kinematically; it does not cancel the free connection symplectic curl. Edge/corner action and allowed mixed variations UNDETERMINED; not adopted. |
| Noncompact renormalized realization | UNDETERMINED decay, traces and subtraction; no new measure selected. |

Thus neither bulk-null/boundary-zero, bulk-null/boundary-nonzero nor bulk-nonzero **native on-shell** branch of the preregistered test is certified. T1 actual outcome UNDETERMINED; no posterior shift assigned. Stage `presymplectic` verifies the finite lift and metric-concomitant controls, not a native nullity verdict.

## T4: dilation is not pure conformal zoom

At g=diag(−1,1,1,1), take A=diag(a,0,0,0), D=diag(3,1,1,1). Then

    delta y=−A^T g−gA=diag(2a,0,0,0)=(a/2)(D−g),
    K(delta y,delta y)=2a².

D is g-traceless. Temporal dilation combines relative lapse/spatial scale with trace; it is neither the tilt block nor the pure trace line. The norm here is the vertical trace-reversed fibre form, not the full phase-space energy. This K95 localization must not be transferred to K77 without its relative-sign control.

Under simultaneous x0 -> exp(a)x0, y00 -> exp(−2a)y00, the proper-time square −y00(dx0)² is unchanged. Ratios of two transported coordinate intervals are also unchanged. These are **ESTABLISHED geometric covariance controls**, not a native physical-clock/readout construction. Physical relational readouts remain UNDETERMINED. F/M/J are coefficient task maps; no change in one establishes H-P. Invariance of selected quantities is consistent with all three hypotheses: a physical Hamiltonian symmetry can also preserve observables (see wave3).

No unforced gauge/clock identification follows. NI1 and trace-clock follow-ups stay UNDETERMINED. T4 has no separate wave or attempt; T1 is attempt6 for dilation-status, a lower-bound inventory. Counter244->245; wave1/3.


## Reproduction and claim ceiling

Use `python tests/program-focus/dilation_status_probe.py STAGE --write` with the stage named below. [Certificate](../../lab/process/dilation-status-certificates.json), [forecast](../../lab/process/scientific-forecasts.json), [packet](../../lab/process/work-packets/dilation-status-2026-12-03.md). Exact controls verify only their named algebra; they do not evaluate the complete native Omega/chi chain, functional boundary phase space or physical charge. Limited [Lean algebra](../../Lean/GUFormalization/DilationStatus.lean) is not a formalization of covariant phase space. [Internal review](../../lab/process/hostile-reviews/2026-12-03-dilation-status-review.md) states the accepted scope. Forecasts were frozen in df3ced98e before these calculations. No physical choices adopted.
