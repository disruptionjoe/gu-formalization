---
title: Record kernels do not yet define an interference domain
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T3
expected_delta: Calibrate record equality against a quantum branch functional, then test raw inverse-CTP support and the effect of minimal record refinement.
actual_delta: Orthogonal quantum pointer records suppress cross terms, but coefficient-record distinction alone does not. Actual John coefficient histories can have different records and nonzero inverse-CTP kernel; a minimal 128-coordinate refinement leaves the unchanged round-trip pairing equal to 1.
class_covered: Finite qubit-plus-pointer quantum calibration; held K95 coefficient maps and actual leading/quadratic John response blocks; independent-row inverse-based doubled functional. No physical GU decoherence functional or coupled state domain.
premises:
- explorations/conditional-build/joint-record-transfer-2026-11-29.md
- explorations/conditional-build/john-view-transfer-2026-11-30.md
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
- explorations/conditional-build/ctp-initial-dual-current-2026-12-01.md
source_bridge:
  status: conditional
  reason: The independent-bar coefficient grammar and record maps are owned; physical adjoint, branch class operators, record instrument and joint admitted domain are not selected.
kill_condition: A distinguished pair with a nonzero cross kernel defeats the proposed automatic support identity at that scope; failure of R1 criterion-only equivalence forbids interpreting the later raw checks as GU interference.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Result

program_target: LB-CLASS
tier: T3
expected_delta: Determine whether record sufficiency already supplies the algebra of decoherence.
actual_delta: It does not: equality of linear summaries and orthogonality of branch states are distinct relations. A physical pairing and a record operation remain missing.

| Test | Three-state result | Meaning |
|---|---|---|
|R1 standard quantum control|**ESTABLISHED** with Hilbert pairing and orthogonal pointer projectors|The textbook cancellation is reproduced|
|R1 bare kernel criterion equivalent to decoherence|**RULED OUT** in the finite comparison|Different coefficient summaries can have nonzero overlap; the interpretation gate does not pass|
|R2(i) raw doubled kernel supported only on equal-record histories|**RULED OUT** as an automatic coefficient identity|Nearby actual John coefficient histories have distinct records and kernel near 1|
|R2(ii) record distinction enforces zero or structural suppression|**RULED OUT** as an automatic identity|No record projector/overlap factor occurs; physical GU suppression remains **UNDETERMINED**|
|R3 adding the required information suppresses the unchanged pairing|**RULED OUT** for the explicit whole-carrier coefficient comparison|The minimal refinement distinguishes the pair while the tested cross pairing stays 1; the original restricted chart cannot represent both initial states|
|R4 observer-relative gluing|**UNDETERMINED / not run**|Optional and calibration-gated; no quantum measurement cover supplied|

**R1's interpretation gate is respected:** R2–R3 below concern a raw coefficient kernel K, not quantum interference D. No probabilities, Born rule, measurement, collapse, physical positivity or contextuality claim follows. No source, ledger, pillar or matrix-cell verdict changes.

```gu-typed-objects
result: record-information versus branch-pairing comparator
carrier: two-qubit control; held K95 E1920 coefficient carrier with M rank 1536 and J right inverse LAYER=ambient+observed BRIDGE=declared-record-and-doubled-coefficient-maps CHIRALITY=S-FULL-DIRAC
pairing: Hilbert adjoint only in the control; independent bars and inverse evolution in GU kernel ON=separate_declared_classes
real_structure: ordinary complex quantum control; GU physical adjoint unselected
grading: history labels and record coordinates, not physical generations
action_owner: repository-construction -- formal doubled independent-row grammar
target: record distinction versus cross-kernel support MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING — scope before inference.** `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). The standard quantum control does not donate its Hilbert pairing or measurement projectors to GU. The native record criterion remains valid for its information task.

## Preflight, calibration and source custody

Basis 36288804a, one T3 LB-CLASS wave at 218. No LC currently due; next counter 219 is LC. Full physical-state constraint analysis remains first. `observer_readout_premise`: partial coefficient summaries on a global possibly indefinite carrier; no requirement of a positive full observer. `property_layer`: summary information, branch orthogonality and physical records kept separate. No new rule is adopted.

[b9a0e526's record result](joint-record-transfer-2026-11-29.md) says dA factors through O iff dA(ker O)=0. Its rank 384 O=(F,FN4,FN5) is not the rank 1536 M used in [ffb3262e](john-view-transfer-2026-11-30.md), which also retains all normal summaries and the scalar. This run uses the latter M and its actual first quadratic John response. No fresh full-carrier spectrum or three-task injectivity census is needed.

Literature comparator verified: [Hartle, arXiv:1608.04145v1, section III.5, equations 3.12–3.14](https://arxiv.org/html/1608.04145#S3.SS5) relates strong quantum records to orthogonal branch states. That result includes a Hilbert-space adjoint and record projections. It does not equate a linear map's equal-output classes with orthogonal quantum alternatives. We import neither Born's rule nor a GU realization from it.

Criteria were fixed first: reproduce a genuine unitary control; test whether kernel equality alone matches its branch functional; then inspect the natural inverse-CTP expression without silently replacing inverse by adjoint. If the calibration equivalence fails, further algebra earns no interference interpretation and optional R4 is deferred.

## R1 — a finite pre-measurement and recombination control

Start from |+>_S |0>_P. Let the unitary pre-measurement be

    U=|0><0| tensor I + |1><1| tensor R,
    R=[[c,-s],[s,c]], c²+s²=1.

For history alpha=0 or 1, first project onto that system path, evolve with U, then use the **same** final system projector |+><+|. This recombination avoids the trivial zero overlap of two orthogonal final system alternatives. The two branch vectors are

    psi0=|+> tensor |0>/2,
    psi1=|+> tensor (c|0>+s|1>)/2,
    D(0,1)=<psi1|psi0>=c/4.

The reduced system's pre-recombination offdiagonal density element is c/2. These are control calculations only, not GU probabilities.

| Pointer overlap c | Coefficient summaries O psi0, O psi1 | D(0,1) |
|---|---|---:|
|1|equal|1/4|
|1/2|different|1/8|
|0|different and orthogonal|0|

Here O=<+| tensor I extracts the pointer coefficients and J=|+> tensor I satisfies OJ=I. The information-factorization identity O(I-JO)=0 holds in **all three cases**, while the quantum cross term changes. Nonorthogonal pointer coefficient vectors are different mathematical data, but are not perfectly distinguishable classical records. That is exactly the missing distinction in the proposed identification.

At c=0, the self-adjoint orthogonal pointer projections Q0,Q1 satisfy Q0 psi0=psi0, Q1 psi1=psi1 and Q0Q1=0, giving D=0. More generally, if a physical pairing and self-adjoint orthogonal record projections select the respective branches, cross terms between different record sectors vanish. That is the conditional quantum match, not a consequence of ker O alone.

An opposite-direction control also separates the notions: O=(1,1) identifies e0,e1, although <e1|e0>=0. A=diag(1,-1) gives OA(e0-e1)=2, so this target needs fresh information despite that pair already being orthogonal. The record criterion is a test of a specified later task, whereas D is a pairing of histories.

**R1 conclusion:** standard decoherence is reproduced; the requested criterion-alone equivalence is not. This does not refute decoherence or the record theorem. It prevents naming the raw GU kernel an interference functional without an additional typed map.

## R2 — the natural inverse-based doubled kernel

On the existing common coefficient domain define

    K(beta,alpha)=b M U_beta(T,0)^(-1) U_alpha(T,0) J a.

This is the existing doubled generating kernel with distinct branch histories. It has no physical adjoint, density operator or history class projectors. It need not even be Hermitian: a two-coordinate control with M=(1,0), J=M^T, U0=I and U1=diag(2,1/2) gives K(0,1)=2 and K(1,0)=1/2. A general decoherence functional cannot be identified with this expression just from its two branch labels.

For the actual held K95 coefficient machinery, reuse the leading real John vertex V at the selected initial phase. Exact sparse composition gives

    (M V J)_(0,1) = (3/2) gamma4 gamma6 gamma7,
    [(3/2) gamma4 gamma6 gamma7]² = -18 I.

Thus take a supported in record slot 1 with any nonzero spinor v, and choose the independent row b with ba=1. Histories with generators G0(t)=L and G_epsilon(t)=L+epsilon V(t), using the complete prescribed leading John coefficient history, have different record derivatives in the F output: epsilon times this invertible block on v. These are coefficient histories with prescribed connection input, not a solved coupled physical state.

At T=0 their doubled kernel is ba=1. Finite-dimensional coefficient propagators are continuous and analytic locally for these smooth coefficients, so for sufficiently small positive T the records differ but |K|>1/2. The record difference is first order in epsilon T; no equal-record support identity or automatic orthogonality factor exists. The proof uses the exact nonzero derivative and continuity, not a sampled near-zero numerical verdict. No explicit uniform interval is claimed across all histories.

Both R2(i) and the proposed automatic suppression in R2(ii) therefore fail **for this raw expression**. A different physical functional with branch projectors, a physical adjoint or environmental reduction remains UNDETERMINED. The existing coefficient-level causal insertion result is unchanged.

## R3 — distinguish the missing information, hold the pairing fixed

Use the first actual quadratic John response R=F V_quad from ffb3262e. With H parameterizing ker M, its first block is

    B=(23800/1507)(2 gamma01-gamma12),
    B²=3(23800/1507)² I.

Inject B^-1 into the first H coordinate to obtain W with MW=0 and RW=I. This is the owned minimal 128-coordinate response witness. For x0=Ja and x1=Ja+Wv, v!=0, old records agree while the required response differs by v. Refine to M'=(M,R), of rank 1664, and use

    J'=(J-WRJ, W).

The probe verifies M'J'=I, J'M'x0=x0, J'M'x1=x1, and M'x1-M'x0=(0,v). It reuses the native interaction, not the earlier off-shell constant C4 control.

**Chart limit:** x1 is not in the old imJ. Consequently the original restricted Z with initial column Ja cannot represent both histories at all. To inspect the full record-kernel question, explicitly extend the independent-row coefficient expression to an arbitrary initial column x, keeping the same row bM. No physical rule is adopted by this algebraic extension.

For both initial histories subjected to the same invertible coefficient evolution U, their cross expression with that row is

    b M U^-1 U x1 = b M x1 = ba = 1.

After refinement transport the row as b'=(b,0). Since b'M'=bM, the expression is **still exactly 1**, even though the new record distinguishes the two states. The supplied additional information changes which states the summary identifies; it does not change the pairing or implement a measurement interaction. The full shared-state reconstruction under all three owned tasks likewise does not itself insert a dephasing operation.

Therefore the proposed R3 automatic removal fails for the unchanged full-carrier coefficient expression. For the original restricted chart it is not a defined two-state comparison; for a physical record-growth instrument it remains UNDETERMINED. Choosing a new pairing or multiplying K by a record-equality delta would impose the desired result, not derive it.

## Missing map and continuation

The precise revival input is a native branch/record construction with: a specified adjoint or pairing; history class operators or an instrument; record-sector projections compatible with that pairing; and an interaction rule that creates/preserves the relevant orthogonality. Positivity is separately needed for a probability interpretation; formal orthogonality alone does not derive it. These are requirements to identify in the existing physical-state/current work, not an adopted new completion or a new bar search.

R4 is not run: the calibration does not license a quantum-interference or Wigner's-friend interpretation of these coefficient covers. No gluing obstruction or discrete bit is inferred.

`linkage`: record kernels control task information; the doubled inverse kernel controls coefficient transport; neither currently supplies the other's physical pairing/record instrument. `close_match`: strong quantum records, conditional on orthogonal projectors, differ from equal-output classes of a linear summary. Priority unchanged; full Dirac gate remains first and LC is due next at 219. Choice budget 0. [Probe](../../tests/program-focus/record_interference_probe.py) and [certificate](../../lab/process/record-interference-certificates.json): 35 exact checks, finite quantum control first, then reused sparse K95 blocks. T3, not full quantum-state or source certification.
