---
title: PH04 — negative fibre directions do not yet define an ADM constraint map
status: exploration
doc_type: feasibility-report
created: '2026-11-29'
program_target: LB-CLASS
tier: T3
expected_delta: Determine whether owned CW data can be projected to the shift/conformal sector and compared with native ADM constraints; calibrate the proposed geometric match.
actual_delta: Fifteen exact comparator controls confirm the K95 negative shift-plus-trace block and the flat ADM symbol, while exposing their different carriers. The owned CW calculation holds the metric fixed and supplies no canonical metric-momentum map. A typed bridge specification replaces the proposed component projection; equivalence and obstruction remain undetermined.
class_covered: Owned frozen K95 printed endpoint descriptor and its CW-compatible state space; flat vacuum ADM comparator at nonzero spatial momentum; K77 relative fibre sign only, no dynamics transfer.
premises:
- explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
- explorations/conditional-build/layer-aware-observer-synthesis-2026-11-29.md
- GEOMETER-VS-PHYSICS-OBJECTS.md
source_bridge:
  status: conditional
  reason: The source endpoint template and independent metric and translation variations are owned; the selected CW product dictionary is conditional and no canonical projection or physical state selection is supplied by these results.
kill_condition: A mismatched induced constraint symbol rejects an explicitly declared bridge. Without that bridge, report the missing tuple rather than a no-map theorem.
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Feasibility and calibration only; no source, ledger, scientific cell or pillar verdict change.
---

# PH04 remains a testable bridge hypothesis

**GU* feasibility result:** the negative-direction computation is correct for
K95. It does not identify those tangent directions with GR constraint equations.
The requested direct projection is not defined on the owned CW carrier.
That is a missing construction, not a proof that no construction can exist.

| State | Finding |
|---|---|
| ESTABLISHED | Exact K95 negative block: three shift-like mixings plus trace. Flat ADM has four independent linear constraints on twelve metric/momentum coordinates. The selected CW system instead restricts adjoint-connection data at fixed metric. |
| RULED OUT | No new GU class is excluded. Treating the displayed four fibre directions alone as the ADM constraint map fails the type/control check: canonical momentum and constraint generators are not specified by that tangent block. |
| NOT MODELED / UNDETERMINED | A native map carrying CW-compatible data into ADM constraint data; equivalence of kernels, gauge orbits or hypersurface-deformation brackets; K77 CW rerun; derivation of one-time physics, positivity or observer gluing. |

> **GU-COMPARATOR-ROUTING — scope before inference.** ADM/York/HKT are
> Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`. These are
> conventional gravitational comparators. They do not replace GU's native
> metric, connection, current, state or observation maps. No comparator
> failure moves a GU verdict without the declared bridge. Read
> [source-native routing](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: PH04 constraint-map feasibility and known comparator controls
carrier: K95 Sym2(T*X4) fibre tangent; distinct ambient adjoint-one-form CW carrier and ADM Sym2(T*Sigma3) plus momentum LAYER=ambient BRIDGE=not-yet-constructed-CW-to-ADM CHIRALITY=N/A
pairing: trace-reversed fibre bilinear versus canonical ADM symplectic pairing, not identified ON=declared-separate-carriers
real_structure: real fibre/ADM controls; complex Fourier CW coefficients; K77 relative sign conditional
grading: tensor type only; no physical chirality
action_owner: repository-construction -- selected printed descriptor; ADM is a literature comparator
target: proposed constraint transfer MAP-TYPE=intertwiner
```

## 1. Preflight and reuse

program_target: LB-CLASS
tier: T3
expected_delta: Decide native-map feasibility and give exact comparison controls.
actual_delta: Native map missing; exact negative-block and ADM controls clarify its required types.

Basis c39f7baa75a9c03fc5b56f1852fdc9f9573cb9c0, counter185. This is the
third ordered test after LC and exact moving quotient. It does not reopen
stationary seeds or change cadence. No global positive observer, autonomous
partial view or unchanged current is assumed. Property layer: ambient state
admission versus canonical initial-data constraints.

Reuse lookup inspected CW full-system, compatible-state lifting, cubic
compatibility, printed jets/symbol, layer-aware synthesis, shape-factorization,
GEOMETER distinctions and the signature branch correction. A bounded
CW/ADM/York/PH04 search in current conditional reports and reuse/progress
indexes found proposals and scope cautions, not the required native map.
This is a statement about those owners, not a global absence theorem.

## 2. What the geometry really fixes

At g=diag(-1,1,1,1), use

    K(h,k)=tr(g^-1 h g^-1 k) - (1/2)tr(g^-1 h)tr(g^-1 k).

An exact orthogonal basis consists of three symmetric h_0i, g itself, and
six tracefree tensors. The probe obtains

    diag K = (-2,-2,-2,-4,12,2,6,2,2,2).

Thus the four-dimensional negative span is shift-like plus conformal, and
the traceless complement has signature(6,3). The h_00 coordinate has
K(h_00,h_00)=1/2, but K(g,h_00)=1: a positive coordinate vector is not an
orthogonal positive factor. Nor is the negative span observer-independent;
a chosen timelike frame defines this decomposition.

Under the declared relative fibre sign reversal, the diagonal reverses and
the fibre becomes(4,6), giving ambient K77 with the held(3,1) base. The same
four directions are then positive. This is a concrete signature discriminator,
not a derivation of the source's asserted K77 or a transfer of any operator.
The [branch correction](signature-rationale-and-build-branch-retype-2026-08-08.md)
and SIGNATURE-AMBIENT remain unchanged.

A four-dimensional conformal variation delta g=phi g includes both a lapse
variation and a spatial conformal variation. York's conformal unknown concerns
a spatial three-metric with chosen momentum/mean-curvature and boundary data;
it is not automatically this whole fibre direction. The owned
[shape result](wedge-shape-factorization-2026-11-28.md) also supplies no pure
local Weyl gauge identity in its leading wedge class.

## 3. ADM control: multipliers, constraints and solved data differ

[ADM](https://arxiv.org/html/gr-qc/0405109v1), eqs3.9–3.17, separates the
spatial metric h_ij and momentum pi^ij from lapse and shift multipliers.
The latter enforce constraints; the constraints do not simply set those
multipliers to zero. At flat vacuum data, pi=0, the linear symbols, up to an
overall scalar-constraint sign, are

    H(p) = |p|² tr(delta h) - p_i p_j delta h_ij,
    M_i(p) = -2 i p_j delta pi^j_i.

For p=(k,0,0), k!=0: H=k²(delta h22+delta h33),
M=-2ik(delta pi11,delta pi12,delta pi13). The exact4x12 matrix has rank4,
kernel dimension8. Gauge reduction would be an additional operation; this
kernel count is not the physical graviton mode count.

Controls: a transverse traceless h22=-h33 passes. A spatial conformal
variation gives H=2k²phi. Identical metric data with pi=0 and pi11!=0 have
different momentum-constraint admission. The fibre metric components alone
therefore cannot decide ADM admission without momentum data or a rule for it.
GR constraints are local differential equations; solving the conformal
constraint elliptically is nonlocal. Nonlocal solution methods do not by
themselves identify them with a CW spectral condition.

[Hojman–Kuchar–Teitelboim](https://www.academia.edu/21803228/Geometrodynamics_regained)
uses canonical generators representing hypersurface deformations, with stated
canonical-variable and time-reversal assumptions. Refoliation consistency is
an algebra of generators, not an equality between four negative directions
and four constraint rows. PH04's stronger interpretation remains SPECULATION.

## 4. The actual CW object has a different input

[Craig–Weinstein](https://arxiv.org/abs/0812.0210) proves constrained
codimension-one well-posedness for a linear ultrahyperbolic equation; it does
not derive ADM constraints. The owned
[full-system extension](cw-fullsystem-domain-2026-11-27.md) fixes the selected
printed K95 product dictionary. It has

    L_kappa = kappa I + P(partial),
    Omega_kappa = {xi: r²=q(xi)>kappa²/4},
    E_fin(xi) = direct sum ker(lambda_a,± A_t + C(xi)).

The compatible states are adjoint-valued one-forms T on Y14. A_t is singular;
the finite-evolution descriptor kernels and the support cut are distinct
parts of admission. Neither is a map to delta h and delta pi. Fourier
covectors along fibre directions are also different objects from metric
perturbations valued in those directions.

[Printed source custody](printed-equation-jets-and-symbol-2026-11-27.md#1-source-custody-and-the-question-that-remains-live)
binds independent metric and translation variations to draft§§5–7 and p45eq9.7; the endpoint template is
SC-ACT02, p45eq9.8. In the selected connection variation, delta_varpi g=0.
Consequently the CW linearization cannot supply delta g by projecting its
connection-component array onto four fibre coordinate labels. A coupled
metric/connection system could supply such a map; it has not been supplied
by these owners. The strict cutoff's nonlinear failure and later compatible
lifts retain their own scopes; none becomes a GR-constraint theorem here.

## 5. Exact revival tuple and cheapest next check

A proposed native transfer must specify:

1. background section g and a spatial foliation with compatible domains;
2. the coupled linearized native carrier E, canonical form and constraint rows;
3. a source/action-derived map R:E -> (delta h,delta pi), including how normal
   dependence and connection variables determine canonical momentum;
4. an admission operator or spectral projector Pi_CW, distinguished from
   algebraic descriptor constraints and gauge generators;
5. the observation/gauge quotient and allowed boundary conditions.

The first necessary test is

    C_ADM(p) R(p,eta) Pi_CW(p,eta) = 0,

on the declared domain, with R nontrivial on the physical transverse tensor
sector. A zero R would satisfy it vacuously. Equality of images with ker C_ADM
modulo gauge, dynamics intertwining and the deformation brackets are later,
stronger tests. An arbitrary fitted R is not a native identification.

**Decision:** keep PH04 as an open bridge task; do not prioritize more component
counts or call it agree/differ without R. The next useful PH04 evidence is a
native canonical map from an already-owned coupled variational system, not a
second rederivation of the negative fibre directions. Current zero-quadratic,
CW and partial-view results do not fill that tuple by name alone.

## 6. Linkage and limits

Shared objects: section/frame, fibre bilinear, selected printed descriptor.
Co-delivered: exact K95/K77 sign distinction and a calibrated ADM target.
NOT MODELED / UNDETERMINED: physical positivity, constraint/gauge removal,
CW-to-view gluing, record formation, Einstein scale and source selection.
No choice family, source prediction, ledger or pillar verdict changes.

Fifteen exact checks are in the
[probe](../../tests/program-focus/ph04_constraint_map_probe.py).
This T3 report calibrates and specifies a missing bridge; it proves neither
its existence nor nonexistence. No new Lean or novelty claim is made.
