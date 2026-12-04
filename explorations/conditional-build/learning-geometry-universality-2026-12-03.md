---
title: Universality of bending, dilation measure and finite record information
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Resolve native physical-state requirements and distinguish universal
  geometry from GU-specific completion.
actual_delta: Forced bending and the dilation-volume obstruction persist in all six
  declared metric-bundle variants; finite record information is general linear algebra,
  not a GU-specific principle.
class_covered: Declared tautological same-metric connection metrics with Lorentz base
  n=3,4; lambda=0 or1/2 with sigma=+1, and sigma=-1 at lambda1/2; finite linear records.
premises:
- lab/process/work-packets/learning-packet-2026-12-03.md
- explorations/conditional-build/source-chimeric-trace-compatibility-2026-11-13.md
- explorations/conditional-build/temporal-dilation-quotient-2026-12-03.md
- explorations/conditional-build/joint-record-transfer-2026-11-29.md
source_bridge:
  status: conditional
  reason: Declared GU* realization and comparison family; no source-selected physical
    state, boundary or measure.
kill_condition: A failed exact identity excludes only the declared comparison or boundary
  class; missing domain or uncomputed owned coefficients remain UNDETERMINED.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: No scientific cell, SOURCE, ledger, pillar or adopted choice
  change.
---

# Universality of bending, dilation measure and finite record information

program_target: LB-CLASS
tier: T1
expected_delta: Resolve native physical-state requirements and distinguish universal geometry from GU-specific completion.
actual_delta: Forced bending and the dilation-volume obstruction persist in all six declared metric-bundle variants; finite record information is general linear algebra, not a GU-specific principle.

**Wave2/4.** Family frozen before computation in the [packet](../../lab/process/work-packets/learning-packet-2026-12-03.md). No alternative selected as physics. K95 remains held; other signatures are controls. No fixed/positive global view or autonomous partial observer is required. `property_layer`: geometry/measure and finite record maps, not physical Hilbert space.

**GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). General geometric and record-factorization statements do not adjudicate SOURCE.

```gu-typed-objects
result: declared-family geometry universality and record factorization
carrier: Lorentz metric bundle with tautological horizontal metric and nondegenerate trace-modified vertical metric LAYER=ambient BRIDGE=declared-family CHIRALITY=N/A
pairing: pseudo-Riemannian Ksigma,lambda and finite record linear maps ON=metric_tangents
action_owner: repository-construction -- geometry controls, no new action
real_structure: real symmetric metric tensors
grading: horizontal and vertical directions, not particles
target: second fundamental form, measure character and minimum record information MAP-TYPE=intertwiner
```

## Fixed criteria and declared family

For n=3,4, m=n(n+1)/2, define

    Kσλ(U,V)=σ[tr(y⁻¹Uy⁻¹V)−λtr(y⁻¹U)tr(y⁻¹V)].

Use λ=0,1/2 at σ=+1 and λ=1/2 at σ=−1. These are comparison constructions, not additional GU members asserted by the source. Nondegeneracy requires σ≠0 and 1−nλ≠0. n2,λ1/2 is a degeneracy control only. F2 passes when the exact same-metric Koszul source forces II≠0; F5 passes when complete temporal orbits have infinite fixed-base native density and the quotient slice weight varies. F6 passes as an exact map-factorization theorem; the native count must remain instance-specific. A counterexample in one of these declared variants narrows scope; unavailable action/operator transfers are UNDETERMINED.

## F2: bending is generic to this lift

At the same-metric section y=g, compatibility makes the tangent horizontal. For vertical V,

    Kσλ(II(X,Y),V)=−V(X,Y)/2.

Thus, writing S=sym(gX⊗gY),

    II(X,Y)=−[S+λ tr(g⁻¹S)g/(1−nλ)]/(2σ),
    H=tr_g II=−g/[2σ(1−nλ)],
    (II,II)=[m+λn/(1−nλ)]/(4σ),
    (H,H)=n/[4σ(1−nλ)].

H is the **unnormalized** trace, not the trace divided by n. The two contractions are indefinite contractions, not positive squared norms. The harness verifies every Koszul matrix component and both contractions, not just H. II is forced independently of GU's completed fermion operator or lower connection term. The plain Frobenius variant already bends. Curved observed g does not remove this pointwise argument: use its normal frame at the point.

| n | λ | σ | Ambient signature | K(g,g) | H/g | (II,II) | F2 |
|---|---|---|---|---|---|---|---|
|3|0|1|(6, 3)|3|-1/2|3/2|ESTABLISHED at scope|
|3|1/2|1|(5, 4)|-3/2|1|3/4|ESTABLISHED at scope|
|3|1/2|-1|(5, 4)|3/2|-1|-3/4|ESTABLISHED at scope|
|4|0|1|(10, 4)|4|-1/2|5/2|ESTABLISHED at scope|
|4|1/2|1|(9, 5)|-4|1/2|2|ESTABLISHED at scope|
|4|1/2|-1|(7, 7)|4|-1/2|-2|ESTABLISHED at scope|

**Counterconstruction / limit:** a product lift with horizontal coefficient g(x) independent of y has no vertical Koszul source and can have II=0. It is a different geometric lift, not a source-compatible repair established here. Thus F2 is not universal to every possible “observer-in-geometry” theory. The four-dimensional trace-reversed sign control gives K77 but still bends, with changed contraction signs.

## F5: the volume issue precedes the completion

For every nondegenerate member, vertical metric volume is

    dV_vertical=Cσλ |det y|^{−(n+1)/2} dy.

Multiplying by the tautological horizontal volume yields the fixed-base fibre density

    dν=Cσλ |det y|^{−n/2}dy.

Temporal congruence D_t=diag(e^t,1,…,1), y↦D_tᵀyD_t has coordinate Jacobian e^{(n+1)t} and determinant multiplier e^{2t}. Hence dν transforms by e^t, whereas dV_vertical is invariant. The full natural lift also transforms base coordinates with Jacobian e^{−t}; its **full ambient** volume is invariant. The obstruction concerns disintegration at a held base point, not failure of ambient covariance.

In the timelike-coordinate witness chart,

    y=[−r², rwᵀ; rw, S−wwᵀ], r>0, S positive,
    det y=−r² det S, |Jac|=2r^n,
    dν=2Cσλ(det S)^{−n/2}dr dw dS.

The harness checks the full Schur-coordinate Jacobian, not only diagonal metrics. The conditional radial measure along r∈(0,∞) is infinite; consequently an invariant set containing a transverse open witness has infinite ambient fibre measure. This is not a claim that an individual one-dimensional orbit has positive measure in the whole fibre. With t=log r, dr=e^t dt, so an unmodified native density does not factor as quotient density times Haar dt. Lapse slice r=1 versus determinant slice r=(det S)^{−1/2} changes its contracted slice density by (det S)^{−1/2}. These are the same mechanisms as the owned quotient result, now checked for all six variants. Compact transverse witness pieces have finite slice measure but fail this unmodified slice-independence test.

**ESTABLISHED:** F5 persists for every declared variant and under the relative-sign control. **RULED OUT in this class:** obtaining a finite complete invariant fibre reference or Haar-factorized slice-independent native density by changing λ, σ or n among these variants. **UNDETERMINED:** transported/renormalized measures, boundary charges, or a source-selected quotient. Fibre-only invariant volume is a different measure, not a free repair of the owned action/branch.

## F6: finite record theorem and its minimum hypotheses

For finite linear maps over one common scalar field, R:V→W (record) and H:V→Z (interaction output), an induced output K on imR exists with H=KR iff kerR⊆kerH. Proof: define K(Rv)=Hv; this is well-defined exactly when record-equivalent inputs have equal outputs. The minimum number of additional scalar **linear** coordinates needed to determine H given R is

    rank([R;H])−rankR = rank(H restricted to kerR).

Necessity: any added record must distinguish that residual quotient. Sufficiency: choose a basis of its independent H coordinates. This is standard quotient/observability algebra, not a newly discovered GU theorem. The fixed four-coordinate control checks the rank identity and a minimal two-coordinate completion. Nonlinear coding, operational bits, entropy, probabilities and physical parameter budgets are not counted. The owned 128 count and three-interaction injectivity remain specific to their matrices and domains.

## Learning, verification and next condition

Geometry, not GU-specific completion, accounts for F2/F5 in this family. F6 is still more general. F1 and F3 require the operator checks in wave3; F4 requires the action and stationary branch and cannot be transferred from matching dimensions. No complete native Omega/chi or positive physical state was supplied by this comparison.

[Shared harness](../../tests/program-focus/learning_packet_probe.py), geometry stage:120 exact checks PASS; [certificate](../../lab/process/learning-packet-certificates.json). Narrow Lean coefficient identities and the three T1 reviews are linked in the [review](../../lab/process/hostile-reviews/2026-12-03-learning-packet-review.md). Analytic geometry and general finite-map proof remain reviewed mathematics, not a full Lean formalization.

`linkage`: one tautological lift explains bending and measure behavior but supplies neither a boundary law nor positivity. Counter233→234, LB130→131; learning2/4. Old budgets unchanged. [Requirements](../../docs/positivity-physical-state-requirements.md) updated; continue declared operator/action controls, with microlocal admission still gated.
