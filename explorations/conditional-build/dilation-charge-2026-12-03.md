---
title: 'Dilation charge: exact connection surface component and missing native terms'
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Distinguish gauge, bulk charge and boundary charge using the native action and an
  explicit domain.
actual_delta: Connection surface form extracted with its bulk remainder; full coupled integrable
  conserved charge remains UNDETERMINED.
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

# Dilation charge: exact connection surface component and missing native terms

program_target: LB-CLASS
tier: T1
expected_delta: Distinguish gauge, bulk charge and boundary charge using the native action and an explicit domain.
actual_delta: Connection surface form extracted with its bulk remainder; full coupled integrable conserved charge remains UNDETERMINED.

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


**ESTABLISHED at scope:** a connection-sector surface component and its exact remainder. **UNDETERMINED:** full native charge, on-shell bulk-constraint reduction, integrability and conserved values on the stationary branch. Neither a nonzero current density nor this surface component classifies H-G/H-P/H-B.

## T2: compute rather than discard the remainder

In a fixed local frame, for field-independent spacetime Z, put

    lambda_Z=i_Z B+(1/2)i_Z T,
    S_Z=i_Z F_B+(1/2)i_Z D_B T−(1/2)[i_Z B,T].

Cartan's identity for connection/displacement gives

    L_Z B=i_Z F_B+D_B(i_Z B),
    L_Z T=i_Z D_B T+D_B(i_Z T)−[i_Z B,T],
    theta_conn(L_Z)=d tr(lambda_Z K)
                        +tr(S_Z K−lambda_Z D_B K).

Therefore the exact degree12 **component** is Q_conn_Z=tr(lambda_Z K). The sign follows deg(lambda_Z)=0 and d tr(lambda_Z K)=tr(D_B lambda_Z K+lambda_Z D_B K). The local spin-frame lift can add its gauge parameter to lambda_Z; this expression has not fixed a physical frame or shown frame-independent charge.

The Noether current is J_Z=theta(L_Z phi)−i_Z L, not theta_conn alone. The full expression also needs theta_geom, the native spin/lift dependence, metric Euler contractions and corners. For a genuinely covariant field-independent symmetry the usual identity is

    omega(delta,delta_Z)=delta J_Z−d(i_Z theta(delta))+i_Z(E·delta phi).

The native symmetry parameter is a base field xi(x), lifted to the metric bundle; g is a base field and its Euler equation is fibre-integrated. It is invalid to replace this with arbitrary14D diffeomorphism parameters and declare J_Z=dQ_Z+constraints without deriving the native integrated identity. Even on shell, the displayed remainder has not been evaluated or shown to vanish. A boundary Hamiltonian would additionally need closedness of its variation and absence of admitted flux (conservation); those are independent checks.

## Actual solutions: what can be evaluated honestly

| Family | Native status / test power |
|---|---|
| Analytic stationary T_w, large abs(kappa), compact witness | Solves **all permitted primitive integrated bulk equations**, per wedge-shiab-dynamics §2. Translation/affine covariance is not a boundary realization. Full charge value is UNDETERMINED because metric contractions and compatible trace/domain integration are unfinished. No numerical zero claimed. |
| Parameter variations of T_w | Coupled bulk perturbations where differentiated branch exists; dilation moves fixed g0/reference data and fibre faces. Need tangent extended-domain map before a charge comparison. |
| Owned John/perturbative printed solutions | Different action/operator owner; no own-wedge solution intertwiner is owned. Cannot insert them into this charge as actual solutions of the same action. |

A symmetric branch with zero variation would have low power to distinguish gauge from a physical symmetry stabilizing that branch. None of these families currently distinguishes H-G/H-P/H-B. That is an execution/domain gap, not evidence against any hypothesis.

Stage `charge` checks the surface Leibniz bookkeeping, degrees and countercontrols only; it is not a numerical full-branch evaluation. Verified comparator sources: Iyer–Wald, Phys.Rev.D50(1994)846–864, [gr-qc/9403028](https://arxiv.org/abs/gr-qc/9403028); Donnelly–Freidel, JHEP09(2016)102, [1601.04744](https://arxiv.org/abs/1601.04744). They establish the applicable framework, not its native GU realization. T2 attempt7 (lower bound), actual UNDETERMINED; counter245->246, wave2/3.


## Reproduction and claim ceiling

Use `python tests/program-focus/dilation_status_probe.py STAGE --write` with the stage named below. [Certificate](../../lab/process/dilation-status-certificates.json), [forecast](../../lab/process/scientific-forecasts.json), [packet](../../lab/process/work-packets/dilation-status-2026-12-03.md). Exact controls verify only their named algebra; they do not evaluate the complete native Omega/chi chain, functional boundary phase space or physical charge. Limited [Lean algebra](../../Lean/GUFormalization/DilationStatus.lean) is not a formalization of covariant phase space. [Internal review](../../lab/process/hostile-reviews/2026-12-03-dilation-status-review.md) states the accepted scope. Forecasts were frozen in df3ced98e before these calculations. No physical choices adopted.
