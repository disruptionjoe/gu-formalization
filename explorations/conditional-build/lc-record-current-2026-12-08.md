---
artifact_type: exploration
status: exploration
doc_type: conditional-build
created: '2026-12-08'
title: 'LC: joint record plus independent dual carries base current but not the full realization'
program_target: BET-2PLUS1
tier: T1
expected_delta: 'Decide fixed O384 cotangent descent of the D2/E2 current and interaction preservation.'
actual_delta: 'ESTABLISHED temporal/base principal current descent; RULED OUT full fixed-record cotangent descent on unrestricted E1920, with fibre-flux and actual-interaction witnesses. Physical admitted-state descent UNDETERMINED.'
class_covered: 'GU* K95 fixed split reference, complex E1920, fixed O384, independent dual p=eta O; full native principal/lower coefficients and actual John vertices through quadratic order.'
classification: INTERNAL_STRUCTURAL_ONLY
premises:
  - explorations/conditional-build/d2-common-functional-2026-12-08.md
  - explorations/conditional-build/e2-action-adjoint-2026-12-08.md
  - explorations/conditional-build/joint-record-transfer-2026-11-29.md
source_bridge:
  status: conditional
  reason: 'Repository K95 coefficient construction and declared D2 action; no SOURCE K77 physical-state or family-count bridge.'
kill_condition: 'A nonzero O A (I-JO) excludes only the fixed O cotangent candidate for that map on the unrestricted carrier.'
---

# LC record/current interface

program_target: BET-2PLUS1

tier: T1

expected_delta: decide whether the new action-derived current descends through the existing joint record.

actual_delta: temporal/base principal components descend; full current and fixed cotangent preservation fail in the declared class.

**GU* working premise:** K95, not a SOURCE signature closure. This is
INTERNAL_STRUCTURAL_ONLY. No family count, physical detector, energy norm,
source kill or adopted boundary/state law follows.

## Frozen test and object types

Basis `1f4d907cac8289134b324265a25f55ae83a6a495`; criteria and forecast
published `6c76f2d9c` before computation in
[preregistration](../../lab/process/lc-record-current-preregistration.json).
E/R/U = .15/.65/.20, first registered **record-current-descent** attempt;
this is agent judgment, not a GU posterior. The due LC rule selects BET-2PLUS1
(4 remaining versus 3 for each other bet). This is a new variational-current
map supplied by D2/E2, not another unrestricted F visibility or window bound.

| Object | Type and owner | Status at scope |
|---|---|---|
| E | Complex 1920 coefficient carrier, 15 slots times spinor128 | ESTABLISHED, held K95 construction |
| O,J | O=(F,FN4,FN5):E→V, dim complex V384; J:V→E, OJ=I | ESTABLISHED, joint-record-transfer |
| Independent dual | p=w barChi A0; u=Chi; no conjugation of u imposed | ESTABLISHED D2/E2 variational coordinate |
| Current | j0=p u; ja=p Na u, Na=(A0)^−1 Aa; real action uses Re current | ESTABLISHED local Noether insertion, not yet physical current |
| Candidate | r=Ou, p=eta O, arbitrary eta in V* | Declared cotangent pullback; not adopted |
| Evolution | Held full lower L and actual first/quadratic John vertices | ESTABLISHED coefficient owners; not a simultaneous backreacted solution |
| Pairing/star | Complex dual evaluation, real canonical form Re(dp∧du); no positive adjoint selected | Physical positivity UNDETERMINED |
| Domain/boundary | Pointwise finite carrier; arbitrary coefficient states; no full coupled trace law | Physical admitted class UNDETERMINED |

Observer/readout premise: fixed O384 and all its kernel; no tuned sector removal,
no autonomous dynamics assumed. Moving views and smaller derived admitted classes
remain outside the tested candidate. These readouts are coefficient task maps.
The independent eta is additional unselected dual data: O u alone does not determine these bilinear currents. This is descent to (eta,r), not reconstruction from r alone. The current action is unchanged; no choice-budget change.

```gu-typed-objects
result: fixed joint-record cotangent descent of the D2/E2 coefficient current
carrier: complex E1920 and independent dual; V384 record and its independent dual LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: complex dual evaluation with real part for real action; no positive adjoint ON=fermion_coefficients_and_independent_dual
real_structure: complex coefficients regarded as real fields; no physical star selected
grading: primal/dual and one-form slots, not a particle grading
action_owner: repository-construction -- D2 local action and E2 independent-dual current
target: O:E1920 to V384 with OJ=I; current on eta and r MAP-TYPE=homomorphism
```

## 1. The exact interface criterion

Let P=I−JO. Then OP=0, P²=P and im P=ker O. For any coefficient map A,

```
D_A = O A P = O A − (O A J) O.
```

The bilinear current eta O A u descends to (eta,r) for **every** independent
eta iff D_A=0. Sufficiency uses decoder K_A=OAJ. Necessity follows because
linear functionals separate V: if D_Aw≠0, choose eta with eta D_Aw≠0;
u=Pw and u=0 have equal record and different current. This also excludes
nonlinear decoders of the same record. Over the real action, choose the phase
of eta so the nonzero value has nonzero real part; no physical adjoint is used.

Here j0 is a temporal current/charge **density**. A conserved integrated charge additionally needs an integration domain and side-flux control, neither supplied here.

For A=I, j0=eta r and Re(p du)=Re(eta dr) at fixed O. Thus the canonical
potential pulls back exactly. This conormal restriction is a presymplectic
reduction candidate, not a positive graph or a boundary-Lagrangian law. For a
finite fixed-background u'=Lu, p'=−pL, p∈im O* is preserved iff ker O is
L-invariant, precisely D_L=0. Spatial PDE adjoints also contain derivatives;
this finite identity alone is not a full PDE boundary theorem.

## 2. Full native calculation

[Certificate](../../lab/process/lc-record-current-certificates.json),
[probe](../../tests/program-focus/lc_record_current_probe.py). All15 slots
and exact native Clifford coefficients retained; no spectral truncation.

| Map/current coefficient | Result | Consequence |
|---|---|---|
| Time identity | ESTABLISHED descent | Temporal current density is a function of (eta,r) |
| Base spatial N1,N2,N3 | ESTABLISHED descent | All three base principal current components are functions of (eta,r) at this reference |
| Normal N4,N5 | ESTABLISHED descent | These two normal components also descend |
| Normal N6,…,N13 | RULED OUT descent | Eight normal fluxes require information discarded by O |
| Full held lower L | RULED OUT preservation | Fixed cotangent constraint is not evolution-invariant on the unrestricted coefficient carrier |
| Actual first-real and first-imag John vertices | RULED OUT coefficientwise preservation | Failure already at first interaction order |
| Six actual quadratic John vertices | RULED OUT coefficientwise preservation | All three owned corrected pairs retain defects in both quadratures |
| Old off-shell C4,C5 / C6 controls | ESTABLISHED preserved / RULED OUT preserved | Known-answer controls only, not substituted for actual John coefficients |

The criteria are coefficientwise for the declared formal John expansion. A
first-order nonzero coefficient cannot be canceled by a second-order term as a
formal identity. No claim is made about isolated tuned finite amplitudes, a
new background, the simultaneously backreacted action branch, or a selected
admitted history space. D2's stationary branch differs from the split reference;
its −55/kappa insertion is not used as a stability result here.

### Exact witnesses

Reuse the **pre-existing** W:S128→E,
ζ4=v/2, ζ5=−γ4γ5 v/4, other slots zero. OW=0, while

```
(F N6) W = (3/4) gamma0 gamma4 gamma6,
F V_first_real W = −18 gamma0 gamma4 gamma6 gamma7.
```

Both are invertible Clifford monomials times nonzero scalars. Therefore any
nonzero spinor input gives a nonzero output, and a dual eta supported on the
first record block detects it. The same record r=0 thus admits unequal current
flux/insertion values. This is a direct witness, not a rank inferred from
floating-point thresholds.

**Important control:** O L W=0 for this particular W. It does not witness the
lower defect. That defect instead has a nonzero (record block1,input slot1)
coefficient −3/4 gamma2 in O L P. The certificate stores the complete defect
hash and a deterministic first coefficient for each map, not a fabricated
universal W. Complex Cl14 is faithfully represented on S128; a nonzero
Clifford block therefore has some nonzero matrix entry. The principal result
is signature-specific to the held K95 construction; the factorization theorem
itself is signature-independent.

## 3. What changes, and what does not

**RULED OUT:** the one declared fixed O384 cotangent candidate carrying all
D2/E2 current components and preserved by the full held coefficient dynamics.
**ESTABLISHED:** temporal/base principal current descent, the exact missing
flux/interface criterion, and native witnesses.
**UNDETERMINED:** a physical admitted class/dual relation on which the defects
vanish, a physical detector, positivity, and full boundary/current descent.
A failure on arbitrary coefficients is not an on-shell physical counterexample.

The useful distinction is between **base current components at a fixed point**
and **a closed, interaction-preserved current realization**. The first survives;
the second does not follow. In particular, simply deleting normal flux from
the report would leave the independent lower/John preservation failure.

No invariant of this calculation identifies a true family or imposter, and no
realized count is computed. Source-native 2+1 remains subject to its own grading,
observation, domain and physical-count bridge. Lane-C evidence is not absorbed
into a lane-B matrix cell. Requirements(i)–(iii) stay separate and unclosed;
D3 is not ungated and E2's cap is not reset.

## 4. Verification and disposition

75 exact checks passed on write and independent replay. The abstract Lean file passes `lake env lean -j1`; the two specialists and hostile reviewer accepted the scoped statement after corrections. Generic
factorization and hidden-current decoder obstruction are checked separately in
[Lean](../../Lean/GUFormalization/RecordCurrentDescent.lean). Lean does not
certify the native Clifford matrix calculation or an unowned physical domain.
Review disposition is in the [internal review](../../lab/process/hostile-reviews/lc-record-current-2026-12-08.md).
Forecast outcome RULED OUT, Brier .185, attempt1 on this target. Counts are not a
GU posterior or evidence of a physical failure. BET-2PLUS1 remains active;
one LC run20→21, program counter307→308, LB counter unchanged.

Reuse: D2/E2 supplies the new current; joint-record-transfer supplies O,J,W;
native-graph-preservation supplies actual John coefficients. No new action,
record, pairing or domain is fitted. Next informative input: a **derived
admitted class or moving-record/dual law** tested against D_A, including lower
and actual interactions, rather than another static F-kernel census. A moving
record requires O_dot+O L=K O; choosing O_dot to force that equality is not a
derivation. Single best next test, once such a class is owned: whether its
allowed hidden tangents lie in the common kernel of the current defects.
