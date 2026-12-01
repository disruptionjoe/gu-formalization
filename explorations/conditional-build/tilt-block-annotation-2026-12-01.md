---
title: Tilt-block annotation of the held-geometry 24/21 split
status: exploration
doc_type: conditional-annotation
created: '2026-12-01'
basis_revision: 50bc4e22a3be24bb5caf3fc4b9831e9eb55a44e2
program_target: LB-CLASS
tier: T3
expected_delta: Preserve the read-only basis and normalization clarification of the owned 45/24/21 ranks.
actual_delta: The first defect kernel is the embedded so(6,1) fixing the three shift-like metric directions; consistent equal-negative-weight normalization preserves all three ranks. The kernel alone does not select the trace line.
class_covered: Constant normal tensor-frame generators on the held K95 completed base-space operator and shared moving imJ graph. Passive changes transport the complete tensor tuple; no active joint geometry or source gauge classification.
premises:
- explorations/conditional-build/native-joint-current-2026-12-01.md
- explorations/conditional-build/ph04-constraint-map-feasibility-2026-11-29.md
- tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py
- tests/program-focus/dirac_dressed_quotient_probe.py
source_bridge:
  status: conditional
  reason: This annotates a repository K95 completion, not a source-selected gauge or physical section mode. The source ambient-signature and coupled-response bridges remain open.
kill_condition: A consistent transported-basis calculation changing the ranks or reconstructed tilt plane defeats the annotation; physical gauge and clock interpretations require a separate bridge.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: None; no scientific credit, verdict or priority change.
---

# The first defect identifies a three-plane, not a trace-only mode

program_target: LB-CLASS
tier: T3
expected_delta: Preserve the read-only basis and normalization clarification of the owned 45/24/21 ranks.
actual_delta: The first defect kernel is the embedded so(6,1) fixing the three shift-like metric directions; consistent equal-negative-weight normalization preserves all three ranks. The kernel alone does not select the trace line.

Classification: `INTERNAL_STRUCTURAL_ONLY`. Routing:
[source-native comparator method](../../lab/methods/source-native-comparator-routing.md).

**GU*; held K95 data; checked against `50bc4e22a`.** This is a light
annotation of the [native joint-current result](native-joint-current-2026-12-01.md),
not a new gauge, anomaly, Lorentz-violation or physical-mode verdict.

> **GU-COMPARATOR-ROUTING — scope before inference.** This internal structural basis/control result does not identify a fixed-data stabilizer with physical gauge freedom, or a fibre sign with physical energy.

```gu-typed-objects
result: geometric annotation of the first and second graph-defect kernels
carrier: E=S128 tensor (oneform14 plus scalar), V=S128^12 LAYER=observed BRIDGE=declared-K95-completed-base-space-equation CHIRALITY=S-FULL-DIRAC
pairing: trace-reversed fibre K and independent coefficient maps ON=held-normal-tensor-frame
real_structure: raw real Clifford algebra; physical bar unselected
grading: base/normal oneform/scalar, not generations
action_owner: repository-construction -- held completed lower operator; no new action
target: A1 and A2 graph-defect maps MAP-TYPE=restriction
```

## 1. Exact basis identification

`adapted_congruence` in `tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py`
is the construction actually imported by `dirac_dressed_quotient_probe.native`.
For g=diag(-1,1,1,1), its normal basis is:

| Indices | Symmetric metric tensors | K weights |
|---|---|---|
| 4,5,6 | h12,h13,h23, with symmetric off-diagonal entries1 | 2,2,2 |
| 7,8 | diag(0,1,-1,0), diag(0,1,1,-2) | 2,6 |
| 9 | diag(3,1,1,1), g-traceless | 12 |
| 10,11,12 | h01,h02,h03 | -2,-2,-2 |
| 13 | g itself | -4 |

**ESTABLISHED:** the proposed labels are correct by construction, not merely
by matching weights. All indices4–12 are g-traceless. The tilt plane is
relative to the already chosen base time direction used for evolution.

## 2. Geometric meaning of the owned ranks

Write T=span(h01,h02,h03), U=T-perp=span(e4,...,e9,e13). Then
K|T has signature(0,3), K|U has signature(6,1). With the owned definitions
A1(R)=X[R,L]J and A2(R)=X[[R,L],L]J,

    ker A1 = so(U) embedded in so(6,4), fixing T pointwise.       (1)

The common fixed vectors of these21 generators in the normal vector
representation are **exactly T**. This reconstructs the tilt plane without
relying on coordinate names. The24 non-kernel generators consist of21
T–U pairs and three pairs within T. A2 is injective on the21-dimensional
first kernel, by the already-owned exact certificate.

The kernel **does not select the trace line inside U**. For example,
R4,13 lies in ker A1 while its normal-vector action sends e13 to -4e4;
R10,13 fails A1. Thus "zoom fails only at second order" is too broad:
only generators confined to U first fail at second order. The metric
construction independently provides span(g); the first kernel does not isolate it.

## 3. Basis covariance and equal-weight control

Under a constant passive change of basis, transport L, the generator action,
J and X together. The resulting defect maps differ by invertible changes in
domain and codomain, so ranks and the geometric kernel are unchanged.
This is not an active transformation leaving all geometric coefficients fixed.
Rank45 for R -> [R,L] leaves zero Lie algebra for the tested fixed-L normal
stabilizer; its connected part supplies no further selection criterion.
**Discrete stabilizers are not classified.**

The exact control takes d13=1/sqrt(2), other d_a=1, so e13'=d13 e13
and all four negative weights become -2. Rescale the metric tensors,
gamma_a'=d_a gamma_a, s_a'=d_a^2 s_a and one-form components zeta_a'=d_a zeta_a.
The dual coframe rescales inversely. Let P scale the corresponding E slots,
and Q=diag(1,d4^-1,...,d13^-1,1) on the12 shared coordinates. Then

    L'=P L P^-1,     N_j'=P N_j P^-1,
    M'=Q M P^-1,     J'=P J Q^-1,     X'=X P^-1,
    R_ab'=d_a d_b P R_ab P^-1.                              (2)

`python tests/program-focus/tilt_block_annotation_probe.py` rebuilds the
native lower completion and maps over Q(sqrt2), checks (2), and re-evaluates
nonzero45x45,24x24,21x21 minors from the owned certificate. It also checks the
common fixed plane and a K-isometric tilt/trace mixing showing why numbered
labels alone are not invariant. All checks pass.

**ESTABLISHED:** the ranks45/24/21 and tilt-plane identification survive
consistent normalization, including equal negative weights. Changing only
`signs` would change the object. The split is not caused by the displayed
-2 versus -4 normalization, but is not fixed by signature alone either:
the held lower geometry and graph are essential data. Local varying frame
changes need additional derivative/connection terms and are not tested here.

## 4. Classification, linkage and future hint

| Claim | Three-state assessment |
|---|---|
| Basis-invariant tilt-versus-seven-plane separation in this held class | **ESTABLISHED / SURVIVES** under the stated passive controls. |
| A1 uniquely selects trace as a physical direction | **INCOMPLETE / UNDETERMINED** as physics; the kernel itself does not isolate that line. |
| Tilts are gauge/settings; trace is a physical clock or actuator | **INCOMPLETE / UNDETERMINED.** |

**Future-test priority hint only:** once a coupled section-response map exists,
compare the identified tilt plane with its seven-dimensional complement,
and separately resolve the canonical trace line within that complement.
This does not change current research selection or LC cadence. The missing
tuple remains joint gauge-reduced physical response, physical energy sign,
dimensional normalization and matter input/output maps.

Linkage: the same L,M,J,X and normal tensor action describe held current
exchange and graph sensitivity (**ESTABLISHED at scope**). Gauge, physical
positivity and section actuation remain **INCOMPLETE**. Basis covariance passes
the mathematical gate, but not the proposed physical L2 gauge/settings or L7
clock/actuator type gate; no new rule-layer row is added.

Observer/readout premise: the existing shared evolving graph, with no global
positive form or individual dynamical autonomy required. Property layer:
coefficient/shared-domain geometry. Close match: fixed-background stabilizer
versus passive tensor covariance, not a physical symmetry classification.
This T3 annotation reuses the accepted ranks and records prior read-only
controls; no SOURCE, ledger, pillar, choice-budget or priority change.

[Read-only specialist review](../../lab/process/hostile-reviews/2026-12-01-assessment-notes-review.md): ACCEPT at note/probe scope; no physical or SOURCE promotion.
