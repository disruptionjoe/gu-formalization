---
title: "Lean operator-certificate pilot"
status: process
doc_type: verification-report
created_at: "2026-12-05"
---

# Lean operator-certificate pilot

## Scope and fixed acceptance

Target: LB-CLASS native remainder transfer; Tier T3 proof infrastructure.
Basis: `b0854d65cd40678e961d425792caaa1da2c924cf`, especially
[finite John feedback](../../explorations/conditional-build/john-finite-coupling-2026-12-05.md).
Expected delta: reusable checked analytic lemmas, exact small controls and a
measured replay on the existing toolchain. Stop: a missing proof remains an
explicit obligation; no native numerical premise is silently assumed true.
This adds verification of standard mathematics, not a new scientific claim.

Before implementation, acceptance was fixed to compilation on the existing pin,
standard-axiom dependency audit, exact controls and a reproducible benchmark.
No diagonalizability assumption, fitted norm, physical pairing or state selection
is permitted. Carrier: an abstract normed ring for algebraic bounds, a complete
normed complex algebra for Sylvester existence. The norm is computational.
There is no action, real-structure or grading claim. The Sylvester theorem uses
one algebra for both left and right factors; native rectangular operator spaces
need an explicit realization or a bimodule extension.

## Results

| Proof group | Result | Coverage |
|---|---|---|
| Block power | ESTABLISHED | `norm(T^m)<1` implies invertibility of `1-T`; residual bound retains the sum of all lower powers. |
| Sylvester equation | ESTABLISHED | Exact ordered iteration, norm bound, and existence/uniqueness of `XA-DX=r` when D is a supplied unit and `norm(D^-m) norm(A^m)<1`. No commutation or diagonalization assumed. |
| Small controls | ESTABLISHED | Exact scalar instance, rational threshold arithmetic, conditional damping-window arithmetic, singular endpoint control. |
| Remainder transfer | ESTABLISHED | Relative perturbation norm below one preserves invertibility; applied pointwise to the resolvent on the same algebra. |
| Full native certificate | UNDETERMINED in Lean | Actual matrix reconstruction, inverse witness, norm choice and power/enclosure inputs have not been imported. |
| Evolution/physics | UNDETERMINED | No unbounded-operator domain, eigenvalue count, semigroup stability, conserved physical energy or physical-state selection follows from this pilot. |

The fourteen theorem statements and proofs are in
[OperatorCertificate.lean](../../Lean/GUFormalization/OperatorCertificate.lean),
imported by the root library. In particular, the existence proof treats
`T(X)=D^-1 X A` as a bounded linear operator, computes its powers exactly, and
applies the block-power invertibility lemma. It closes the abstract existence
gap in a supplied-solution estimate. The bound and existence theorem together
provide the reusable mechanism needed by the native certificate.

The control numerator **14938 is illustrative**: its rational identity with
`q=3/100` gives 15400, but this does not certify the native numerator.
The damping lemma proves arithmetic conditional on the derivative and Taylor
bounds; it does not prove those analytic premises. The remainder theorem is
pointwise resolvent transfer, not spectral counting or trajectory control.

## Verification and tool choice

- Toolchain: `leanprover/lean4:v4.32.0-rc1`.
- Mathlib: `96ec947e9b66a5e6059131fc9c6d13a14cef756e`.
- Fourteen theorem dependency audits contain only `propext`,
  `Classical.choice`, and `Quot.sound`; no unfinished proof, custom axiom or
  compiled numerical oracle is used.
- Two fresh single-thread Lean processes, with dependencies already cached:
  **2.509 seconds, 2.429 seconds**. These are warm-dependency source elaborations,
  not clean-install or large-matrix benchmarks.
- Independent Python rational arithmetic checks the scalar constants.
  An intentionally false rational theorem is rejected by Lean.
- During development, Lean rejected an invalid library lemma name; that step
  was replaced by ordered multiplication. Unused assumptions and a deprecated
  name were corrected. The final replay requires no warnings.
- Internal read-only mathematical review checked factor order, residual sign,
  existence/uniqueness and scope. Its initial supplied-solution caveat prompted
  the bounded-operator existence bridge. This is not external-expert review.

Replay: `python3 tests/program-focus/lean_operator_pilot.py --verify`.
[Runner](../../tests/program-focus/lean_operator_pilot.py) and
[recorded evidence](lean-operator-pilot.json) include theorem dependencies,
source hash, timing scope and explicit coverage limits. A target-only Lake build
checks library integration; broader existing scientific proofs are unchanged.

The pinned Mathlib already supplies the required Neumann-series and bounded
operator APIs. No upgrade or external numerical library was necessary.
LeanCert, SymLean and FloatLib remain candidates from the preceding ecosystem
survey; none was installed or benchmarked here. This pilot provides no measured
speed or correctness comparison against them.

## Closeout and next test

Actual delta: the abstract proof chain now includes both solvability and a
quantitative bound, followed by a conditional remainder-transfer theorem.
The most informative next certificate test is to reconstruct one actual native
operator block with its inverse and norm enclosure, then instantiate these
lemmas. For the full rectangular John graph, first specify the operator space
and check the needed bimodule version; a scalar demonstration is insufficient.
The omitted native remainder and common domain remain distinct obligations.

No SOURCE verdict, scientific ledger grade, pillar, priority, physical rule or
choice budget changed. This is tooling validation, not a new scientific attempt:
no forecast score or science-counter credit. Counter 286 and the LC/discovery
cadence remain unchanged. No physical conclusion is drawn.
