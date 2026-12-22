---
title: Spatial compensation leaves a native lapse residual
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 61591888067e5e0ed516b53dde5c3f94657fd253
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test all retained metric rows after full leading spatial compensation.
actual_delta: ESTABLISHED exact spatial compensation with a nonzero retained lapse residual; actual coupled construction remains UNDETERMINED.
class_covered: Regular-small-h native zero-matter D2 coefficient at basic eta, y=diag(-1,4,9,16), homogeneous temporal frequency1 and original coordinate density.
premises:
- explorations/conditional-build/d2-longitudinal-metric-2026-12-21.md
- explorations/conditional-build/d2-longitudinal-lift-2026-12-21.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Reconstructed-action coefficient and fixed-regulator continuity, not a physical domain or SOURCE result.
kill_condition: No native route kill; retain singular-small-h homogeneous connection corrections and untested frequencies.
---

# Cancelling the spatial rows does not cancel the lapse row

**ESTABLISHED:** in B474's full leading-h coefficient, the six spatial rows can be cancelled uniquely for unit lapse input. The same correction leaves the lapse row

    -90634002624 / 27964214323 != 0.

The other three longitudinal rows vanish in this test. Thus spatial compensation alone does not complete this particular leading regular-small-h solution. **UNDETERMINED:** actual finite-h coupled solutions and full constraint preservation. This is neither a native class kill nor a new failure of the already-owned finite-frequency homogeneous-connection correction.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix, ledger, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: exact spatial compensation and retained lapse residual
carrier: ten real basic symmetric metric amplitudes with leading algebraically eliminated connection LAYER=ambient CHIRALITY=N/A
pairing: original weak action pairing normalized -ReTr/128 ON=coefficient-per-native-volume
real_structure: real native K95 geometry, real temporal coefficient characters
grading: regular coupling order, not physical modes or canonical constraints
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: all-ten-row leading coupled metric coefficient MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: full compensation check;
actual_delta: ESTABLISHED retained nonzero lapse coefficient.

## 1. Registration, reuse and exact object

[Preregistration](../../lab/process/d2-spatial-compensation-preregistration-2026-12-21.json) was published at `71a32a928` before evaluating the new coefficients: E/R/U=.75/.01/.24, one attempt, at most40 grouped controls. No point or frequency search.

[B474](d2-longitudinal-metric-2026-12-21.md) supplies the ten-by-four longitudinal columns, full coordinate-curvature implementation and action normalization. [B454](d2-temporal-response-2026-12-21.md) already supplies actual finite-frequency correction using homogeneous connection solutions. Repeating that rank statement is not this test. [B472](d2-shrinking-normal-2026-12-21.md) supplies a normal-frequency-first fourth-order coefficient of order h^-1; it is not the fixed-frequency order-h coefficient calculated here.

At regular small h, the connection equation gives T=h(-J(g))+O(h²), with J=-Einstein_G. This coefficient identity holds for spatial as well as longitudinal variations. Its leading effective density is

    (h/2)[Ric_G²+(5/2)R_G²] dmu_G.

The leading connection equation is algebraic. Its vanishing removes the derivative of the eliminated field in the test variation, so the mixed derivative of this density is the original order-h metric row along the leading forced connection response. This statement is formal away from an actual regular family; no finite-h inverse is presumed. As in B474, connection boundary terms begin at h² under this regular substitution. Metric/reference fibre derivatives are retained by direct coordinate curvature, with no fibre integration by parts.

Fix y*=diag(-1,4,9,16), basic eta, a=e^-t E_alpha and p=e^t E_beta, and symmetric slots (00,01,02,03,11,12,13,22,23,33). Characters extract constant-base differential coefficients; they are not adopted noncompact test functions. The matrix below is the coefficient of h per original native volume with whole-action normalization -ReTr/128.

## 2. Symmetry reduces the calculation without dropping rows

For each diagonal spatial sign matrix L=diag(1,s1,s2,s3), both eta and y* are fixed. Its natural lift acts on symmetric fibre entries by congruence. Coordinate curvature contractions and the volume density are natural under this simultaneous action. A component ij has character s_i s_j (s_0=1).

Consequently all four diagonal slots have trivial character, while the six off-diagonal slots have six distinct nontrivial characters. An invariant bilinear coefficient pairs only equal characters. This proves a four-by-four diagonal sector and six separate scalar sectors, not a truncation to selected equations.

Exchange of the two variations interchanges the temporal characters. Simultaneous time reflection restores their order; on diagonal slots its character is +1. Thus the diagonal-sector coefficient is symmetric. Scalar curvature uses a density here; moreover the full base/fibre lift has determinant (det L) times (det L)^5=(det L)^6=1, so no orientation sign is introduced. These are naturality identities, not an inference from sampled zeros. Three reversed-pair calculations and two forbidden-character calculations independently control the implementation.

## 3. Exact full coefficient and compensation

In order (00,11,22,33), the diagonal-sector matrix is

    [ 0       297/64    11/2       1485/256  ]
    [ 297/64  1101/64   1931/576   1543/512  ]
    [ 11/2    1931/576  578/27     4751/2304 ]
    [1485/256 1543/512  4751/2304  23547/1024].

The scalar sectors (01,02,03,12,13,23) have entries

    (0,0,0,1277/32,15473/256,5669/128).

This determines every entry of the ten-by-ten matrix. Nine new spatial coefficients supplement B474; its producer/dependency hashes are authenticated before reuse.

Let S be the spatial-six block in order (11,12,13,22,23,33), and b its lapse column. Then

    det S = 303840901562869718267219 / 356241767399424 != 0,
    c = -S^-1 b
      = (-5396376744,0,0,-5778027189,0,-5828920416)/27964214323.

For the full input p=(1,0,0,0,c), exact multiplication gives

    A p = (-90634002624/27964214323,0,0,0,0,0,0,0,0,0).

This is the retained lapse Schur residual A00-b^t S^-1 b. Omitting the lapse row would incorrectly call the correction a coupled solution. Neither the zero shift columns nor the coefficient signs are a physical gauge or energy classification.

## 4. What persists on an original regulator

All coefficient densities are smooth near y*. For ordinary fixed balls V_R centered there, normalize their integral by nu(y*) times coordinate volume. The integrated ten-by-ten matrix tends to A as R tends to zero. Therefore for every sufficiently small fixed R, its spatial block remains invertible and its lapse Schur residual remains nonzero. No pointwise choice c(y) is inserted into a basic metric: the integrated matrix is inverted once to obtain a single basic coefficient vector c_R. Away from the center additional entries may occur; continuity of the full matrix and Schur complement, rather than an assumed pointwise character split, proves this statement.

Connecting this coefficient to an actual family requires a common original domain and a regular h/amplitude expansion with enough derivatives to differentiate the action. Under those hypotheses, a unit-lapse frequency1 tangent cannot have all ten rows zero merely by its regular leading spatial correction. We do not assert that every native solution has such an expansion. B454's homogeneous corrections may have singular normal derivatives as h tends to zero and remain available. No h=1/12 conclusion, numerical regulator threshold, all-frequency exclusion or full native obstruction follows.

## 5. Verification, learning and next actual obligation

[Probe](../../tests/program-focus/d2_spatial_compensation_probe.py), [certificate](../../lab/process/d2-spatial-compensation-certificates.json), [review](../../lab/process/hostile-reviews/2026-12-21-d2-spatial-compensation-review.md). Eight grouped controls cover dependency authentication, all spatial reflection characters, nine new coefficients with inherited curvature identities, three reversed pairs, two forbidden pairs, full support/symmetry, exact solve/all retained rows and a wrong-compensation-sign control. Finite probes do not prove the naturality and regulator arguments; those are reviewed separately.

The useful restriction is on the proposed regular compensation, not a new rank theorem. The next actual candidate is the original all-ten-row residual of B473's exact shift-only natural connection family at finite h, retaining its fibre faces, or an actual coupled inverse controlling the existing homogeneous corrections. The leading linear shift zeros are not enough: quadratic shift terms and boundary terms must be tested, and restricted variation within the flat family cannot substitute for all ten metric tests.

Eight full U01 obligations remain, zero additions/closures. U03 follow-ups remain deferred and E1 unspent/not ready. Counter476->477, LB312->313; Joint16/24 and Merge15/24 unchanged. Outcome ESTABLISHED for the scoped coefficient calculation; Brier .1202. Shared action/domain object advanced; physical-state, ledger and SOURCE implications remain UNDETERMINED. No new physical datum or priority effect.
