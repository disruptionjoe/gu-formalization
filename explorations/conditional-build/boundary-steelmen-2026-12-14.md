---
title: Boundary steelmen — extension, loop compatibility and coefficient visibility
status: exploration
doc_type: structural-result
created: '2026-12-14'
program_target: LB-CLASS
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
expected_delta: Complete finite boundary and coefficient controls, with a ranked test portfolio
class_covered: Finite linear extension and symplectic graph controls; native joint-view complex coefficient maps
kill_condition: Fixed triangle nonzero-section implication only; no GU or SOURCE kill
canon_verdict_change: none
premises:
- explorations/conditional-build/joint-view-cover-2026-11-29.md
- explorations/conditional-build/record-interference-2026-12-03.md
source_bridge:
  status: conditional
  reason: Native coefficient map only; finite controls provide no D2 solution domain or physical transfer
actual_delta: ESTABLISHED complete finite extension criterion and native coefficient switch with rank128 visibility; RULED OUT local symplectic matching implying a nonzero global section in the fixed triangle class. Native physical transfers UNDETERMINED.
---

# One bounded wave: make the steelmen testable

Basis `cced70a5294032bb42b3c44ab484091a2c1e85b6`; preregistration
`498b1302c` published before calculation. [Criteria and forecasts](../../lab/process/boundary-steelmen-preregistration-2026-12-14.json).
One Joe-directed B362→363 / LB227→228 wave. LC363 is next under the existing rule.
No priority, packet, bet, physical choice, grade, matrix-cell/intersection, ledger verdict or SOURCE change.
Held K95; K77 is existing control only. The video supplies questions, not equations or evidence for these results.
**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; `lab/methods/source-native-comparator-routing.md`; these are internal structural extractions, not imported physics.

program_target: LB-CLASS

tier: T1

expected_delta: Execute ready exact boundary and coefficient controls, rank remaining test obligations.

actual_delta: ESTABLISHED scoped extension/switch criteria; RULED OUT nonzero loop implication in fixed class; native transfer UNDETERMINED.

## Result first

Three tests completed, 37 exact checks plus fresh replay and limited Lean:

| Test | Outcome | What changed |
|---|---|---|
| A: complete extension residual | ESTABLISHED, finite linear class | Gives a precise completeness test for a proposed “unfinished lock”; also exposes the independent ambiguity in its fillings. |
| B: local symplectic matching implies nonzero global section | RULED OUT, fixed triangle class | Local Lagrangian matching can leave only the zero section; another separately fixed triangle leaves two dimensions. This is a calibration of already-owned holonomy ideas. |
| C: form-preserving native coefficient sign-switch | ESTABLISHED, joint-view coefficient carrier | An explicit involution swaps q+ and q− and reveals exactly 128 previously hidden coefficient components while preserving an auxiliary semidefinite form. |
| D2 solution extension, native admitted symmetry, persistent physical records | UNDETERMINED | Actual solution trace image/domain, native dynamics compatibility and physical record instrument remain separate obligations. |

These controls sharpen the hypotheses: **a compatibility residual, a space of compatible histories, and distinguishable records are three different objects**. A residual that vanishes on all allowed histories cannot by itself remember which allowed history occurred.

## Typed objects and construction boundary

`carrier`: LAYER=toy; CHIRALITY=N/A. A uses real finite vector spaces X,E,B; B uses real two-dimensional symplectic fibres over a triangle. `action_owner`: comparator, no native action. `pairing`: A has none; B uses ω with matrix [[0,1],[-1,0]], and difference form −ω⊕ω. `real_structure`: ordinary real. `grading`: none. `target`: MAP-TYPE=not-a-map; exact compatibility criteria, not physical detectors. No norm, state or domain is selected.

`carrier`: LAYER=ambient; CHIRALITY=S-FULL-DIRAC. C uses the **same coefficient carrier and maps** as [joint-view-cover](joint-view-cover-2026-11-29.md), E=(14 one-form slots + scalar)⊗S, complex dim S=128, complex dim E=1920. `action_owner`: repository-construction, frozen coefficient task maps; no new action. `pairing`: auxiliary O†O using ordinary coordinate Hilbert forms, semidefinite rank384, not source adjoint, native current or energy. `real_structure`: same coefficient field/conjugation as owner; the identities work over real or complex scalars. `grading`: no new chiral restriction. `target`: MAP-TYPE=intertwiner; algebraic q+S=q− only, not evolution intertwining. F/A/B/J are coefficient maps, not detectors. No D2 or W2 transfer follows.

```gu-typed-objects
result: finite extension residual and loop compatibility
carrier: real finite vector spaces and two-dimensional symplectic graph fibres LAYER=toy CHIRALITY=N/A
pairing: difference symplectic form minus-omega plus omega ON=doubled-real-edge-fibre
real_structure: ordinary real
grading: none
action_owner: comparator -- finite linear controls, no native action
target: extension and fixed-space criteria MAP-TYPE=not-a-map
```

```gu-typed-objects
result: native coefficient sign-switch and visibility
carrier: joint-view complex E1920 and S128 coefficient carrier LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: auxiliary semidefinite O-adjoint-O, not energy ON=complex-coefficient-E
real_structure: same coefficient conjugation as joint-view owner
grading: no chiral restriction
action_owner: repository-construction -- frozen coefficient maps, not new dynamics
target: q-plus S equals q-minus MAP-TYPE=intertwiner
```

## A. Extension has a complete residual and a separate ambiguity

Let A:X→E and T:X→B be finite-dimensional linear maps. Put K=ker A,
C=T(K), and let π:B→B/C be the quotient. Then

\[
\exists x\ (Ax=0,Tx=b)\quad\Longleftrightarrow\quad \pi(b)=0.
\]

Proof: the left side says exactly b∈T(K), the kernel of π. If x₀ is a filling, every filling is x₀+(ker A∩ker T). Thus compatibility does not imply unique filling. A candidate linear diagnostic R:B→Z is necessary iff RT|K=0; it is complete iff ker R=C. Necessity alone is not enough. With a basis matrix K, completeness can be checked by RM=0 and rank R=dim B−rank M, where M=TK. These are rank tests, not visual “closure.”

Fixed control: X=R⁴, A=(0,0,1,0),

\[
T=\begin{pmatrix}1&0&0&0\\0&1&0&0\\1&1&0&0\\1&-1&0&0\end{pmatrix},\quad
W=\begin{pmatrix}-1&-1&1&0\\-1&1&0&1\end{pmatrix}.
\]

C has dimension2, W has rank2 and ker W=C. The first row alone accepts b=(0,0,0,1), while Wb=(0,1), so that boundary cannot extend. Fillings of admitted data have one free coordinate x₄. Every admitted b has Wb=0; W alone distinguishes none of them. A “signed residual” is canonically a quotient class, not a preferred signed scalar or energy. Changing the basis of its quotient changes its coordinates.

For Ax=f, first establish solvability and choose Ax₀=f; the obstruction is [b−Tx₀], independent of which lift x₀ was chosen. No infinite-dimensional closed-range, trace regularity or nonlinear existence theorem follows.

**Reuse:** [D2 realization](d2-boundary-realization-2026-12-11.md) and [interpretive triage](../../lab/process/interpretive-ideas-triage-2026-12-11.md) already separate internal flux cancellation from actual solution traces. This result packages the complete finite certificate and a planted incomplete-diagnostic failure; it does not discover that distinction anew or complete the exterior.

## B. A closed loop can remove nonzero compatible data

For a connected graph with invertible transports Ue, take reverse-edge transport to be the inverse, then choose a root and spanning tree, with transports Pv from root to v. A chord u→v requires

\[
H_e z=z,\qquad H_e=P_v^{-1}U_eP_u.
\]

Every tree-compatible section is uniquely determined by z; the chords give precisely these equations. Hence global sections identify with ∩e ker(He−I). A change of vertex frame conjugates the root holonomies, preserving this dimension. Nontrivial holonomy need not remove every nonzero vector: its fixed space is what matters.

Fix R=[[0,−1],[1,0]]. On an oriented triangle:

| Transports | Holonomy | Global dimension | Full 6×6 constraint rank |
|---|---|---|---|
| R,R,I | −I | 0 | 6 |
| R,R,−I | I | 2 | 4 |

Every transport is symplectic. Its graph has dimension2 and zero restriction of −ω⊕ω, hence is Lagrangian. Nevertheless the first loop has **no nonzero** compatible section. The zero section always exists. Both controls were fixed before computing; the second is not a tuned repair of the first.

This is an H⁰/fixed-section question, not an H¹ obstruction claim. On the −I loop, H−I is invertible, so its kernel and cokernel are both zero. Conversely the identity-holonomy compatible root space can be equipped with an auxiliary form diag(1,−1); compatibility itself does not choose positivity. The rotations in the displayed controls also preserve Euclidean positivity, so their failure is not a negative-energy result.

**Reuse:** [July dynamical prong](../construction-prong2-dynamical-2026-07-21.md) already treats a two-element orientation torsor; [graph holonomy](k2138-graph-holonomy-mass-transport-2026-10-27.md) already obstructs parallel intertwiners. This finite linear extraction distinguishes torsors, vector sections and extension cokernels. Bare identity transmission composes already; a D2 loop requires actual solution transport between interfaces, which this test does not supply.

## C. A form-preserving sign-switch can reveal hidden coefficient data

The joint-view owner supplies onto O=(F,A,B):E→S³ and a right inverse J, OJ=I. Define D(f,a,b)=(f,a,−b) and

\[
S_E=I+J(D-I)O.
\]

Using OJ=I gives S_E²=I and OS_E=DO. With q±=(F,A±B), therefore q+S_E=q− and q−S_E=q+. Since D†D=I,

\[
S_E^\dagger O^\dagger O S_E=O^\dagger O.
\]

No assumption that J is orthogonal is needed; S_E need not preserve the ambient Euclidean form. The fixed finite probe includes a nonorthogonal right inverse to verify that distinction.

On ker q+, the onto O-coordinates are (0,−b,b). After the switch the q+ output is (0,−2b), ranging over exactly one S block: **newly visible complex rank128**. Thus the switch does not descend to a map on the q+ record alone. It does act on the joint O record by D and fixes ker O pointwise. The joint record still has complex rank384 and complex kernel dimension1536; no information has been created or recovered from that common hidden kernel.

The formula depends on the chosen right inverse J, although its O-level action and visibility rank do not. This is not a canonical physical operation. Native evolution commutation, domain preservation, source-pairing behavior and implementation cost remain UNDETERMINED. Auxiliary-form preservation does not establish zero work or free control. The existing [record-interference](record-interference-2026-12-03.md) toy sign-switch already gives the generic mechanism; the new extraction is its exact lift and rank on these owned coefficient maps. All native ranks here are complex; realification doubles them (E3840, joint rank768, newly visible rank256). The finite probe uses real matrices and transpose; the native proof uses the conjugate transpose. The probe verifies finite identities and tensor ranks, not a freshly rebuilt 1920×1920 native operator.

## Test portfolio: all distinct obligations extracted in this wave

Impact is expected effect on a research decision, not confidence or evidence. **H** could resolve a native rule obstruction; **M** sharpens a necessary criterion or prevents an invalid transfer; **L** is chiefly vocabulary. Difficulty: **low** is an exact owned-input check in this wave; **medium** needs a named assembly; **high/unpriced** needs a missing construction, not an invented run estimate. This is a complete decomposition of the five supplied steelmen used here, not every imaginable derivative test.

| # / steelman | Test / impact / difficulty | Inputs, disposition and first next step |
|---|---|---|
| 1 residual | Is the residual complete for extension? M / low | **Executed A.** Cokernel and rank certificate; native version needs actual T(ker A). |
| 2 residual | Is a filling unique, and what information survives? M / low | **Executed A.** ker A∩ker T; native trace injectivity must be tested separately. |
| 3 gluing | Does local symplectic matching imply nonzero loop compatibility? M / low | **Executed B.** Existing holonomy framing, new fixed linear control. |
| 4 global restriction | Is loop failure frame-independent? M / low | **Executed B.** Conjugation invariant rank; no invariant meaning assigned to one signed coordinate. |
| 5 phase | Can a form-preserving switch change the retained view? M / low | **Executed C.** OJ=I owned; native coefficient visibility rank128. |
| 6 phase | Does that switch preserve native evolution and its domain? H / medium→high | **Deferred.** First choose an already-owned same-construction evolution/readout pair, compute its commutator with the declared J-lift, then address domain. No physical symmetry inferred from C. |
| 7 phase | Is the switch implementable with zero physical work? H / high/unpriced | **Deferred.** Needs an owned Hamiltonian/control and work functional, not O†O. Existing [protected-erasure control](k2356-protected-erasure-record-2026-10-31.md) separates finite resources from protected information. |
| 8 persistence | Is the record kernel evolution-invariant? H / low, answered | **Reuse.** [Record horizon](record-horizon-2026-12-07.md) already excludes a uniform initial-F horizon in its class; no repeat F-kernel test. Revive on a richer owned record/admitted domain. |
| 9 persistence | Can a protected record survive erasure? M / low, answered control | **Reuse K2356.** Native application requires actual state encoding, noise channel and recovery/readout, not conserved scalar norm. |
| 10 persistence | Does this extension residual distinguish admitted inputs? M / low | **Executed A.** Residual zero cannot distinguish admitted inputs; no evolution, conservation or physical persistence is tested. |
| 11 gluing | Is nested bare identity matching associative? L / low, answered | **Reuse Dec11 triage.** Actual nested propagation needs the intervening solution relation. |
| 12 global restriction | Does positive-view agreement yield a positive extension? H / low, answered controls | **Reuse joint-view-cover and [positive merge](lc-positive-merge-2026-12-13.md).** Attach native overlap/domain questions to PL3/current bet, no new bet. |
| 13 gluing | Is the actual two-sided D2 solution trace space isotropic/maximal and branch-containing? H / high/unpriced | **Deferred, capped scope.** Requires actual solution/Green/domain bridge; flux cancellation alone already insufficient. No exterior reopening. |
| 14 residual | Does a D2 residual quotient characterize nonlinear extension? H / high/unpriced | **Deferred.** First a declared linearized solution-to-trace image with range/topology; nonlinear existence then separate. A supplies the finite benchmark only. |
| 15 global restriction | Can compatibility select a unique positive physical rule without extra data? H / high/unpriced | **Deferred H-INTERFACE/PL3.** Need same-system admissible histories, current and physical readout before asking uniqueness; B supplies no positivity. |
| 16 global restriction | Does a future matching rule change a same-past earlier readout? H / high/unpriced | **Attach H-H1/PL1.** A typed selector, intervention class and readout needed; no two-ended datum adopted. |
| 17 persistence | Does a persistent coefficient subsystem represent a physical observer? H / high/unpriced | **Attach PL5/H-INTERFACE.** Need causal record instrument and admission, not just an invariant or protected finite code. |

Counts by distinct portfolio row: **6 executed obligations** (1–5,10), **4 reused** (8,9,11,12), **7 deferred/attached** (6,7,13–17), total17. Three tests cover the six executed obligations. No numerical score determines selection.

## Hypotheses and next choice

Adopt the **testable mathematical cores**, not the interpretations. Gluing/global restriction attaches to H-C2, PL3 and H-INTERFACE; residual completion to H-INTERFACE/H-RECURSIVE-COMMIT; persistence to PL5 and the record work; phase switching to the existing joint-view/record-kernel line. No new hypothesis family, physical choice or priority is created. No claim about consciousness, personal identity or metaphysical survival is tested.

The most informative native continuation is a **solution-to-trace bridge**: for a declared action-owned linearized class, identify T(ker A), its annihilator and its filling ambiguity, then compare with the already-owned flux-matching relation. It would decide whether a boundary residual describes genuine extendibility. It is not ready merely because the finite rank test is cheap: its coupled solution/domain inputs and any capped exterior authority must be satisfied first. Among smaller future coefficient checks, the J-lift commutator can be dispatched only after its exact native evolution pairing is authenticated. Neither overrides LC363 or existing ordinary-B selection.

## Validation and closeout

[Probe](../../tests/program-focus/boundary_steelmen_probe.py), [certificate](../../lab/process/boundary-steelmen-certificates.json), [limited Lean](../../Lean/GUFormalization/BoundarySteelmen.lean), [review](../../lab/process/hostile-reviews/2026-12-14-boundary-steelmen-review.md). General quotient, spanning-tree and lift arguments are written proofs; Lean checks elementary scalar consequences, not the full native construction. Verification forecasts E/R/E score .035/.015/.035 (Brier sum convention), not discovery calibration or GU odds.

**Plain English:** The steelmen yielded three exact controls rather than a new physical rule. We can now distinguish a complete obstruction to filling a boundary from the information inside a filling; local matching can kill all nonzero loop histories without saying anything about positivity; and an allowed algebraic sign-switch can expose one hidden spinor block without creating information or proving a free physical operation. The native next test is the actual solution-to-trace image on one declared system, subject to its existing domain and cap constraints.
