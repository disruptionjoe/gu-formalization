---
title: "Native free Dirac certificate and rectangular Sylvester bridge"
status: process
doc_type: verification-report
created_at: "2026-12-07"
---

# Native free Dirac certificate and rectangular Sylvester bridge

## Fixed scope and acceptance

Target: LB-CLASS native remainder transfer; T3 verification hardening.
Basis: `21b7332825d1f732b2b83ef069afff05161fe8c4` and the
[previous Lean pilot](lean-operator-pilot-2026-12-05.md).
Expected delta: remove the same-algebra restriction from the Sylvester certificate,
and check an actual native small block with extraction provenance and quantitative
bounds. Stop on a missing bridge rather than assuming the full John certificate.

The source bridge remains conditional: K95 is a repository construction; F is a
coefficient task map, not an established physical detector. No physical pairing,
state selection or current is defined. Computational norms are declared below.
The certificate is not a source-level GU claim or new scientific discovery.

Read-only reconnaissance found two 960-coordinate components of the full lower L
in the owned Pauli basis. Taking a small coordinate minor would omit couplings.
An e0 Krylov reconnaissance had no dependence through degree9 and was stopped
on symbolic cost; this is not a no-go for smaller invariant spaces. The existing
free F quotient supplies the useful bounded test instead. Its lower-term
cancellation is replayed from the full operator, not imposed by deleting L.

Before implementation, acceptance required: full-lower intertwining, all128
quotient entries checked, explicit native block and inverse, rectangular
solvability and bound, perturbation transfer at a stated computational test point,
standard-axiom audit, corruption control and interaction-scope control.
No toolchain upgrade, new physical parameter or tuned subspace is permitted.

## What is now checked

| Item | Three-state result | Exact scope |
|---|---|---|
| Rectangular Sylvester | ESTABLISHED in Lean | Bounded maps X:E→F, A:E→E, D:F→F; F complete, D supplied invertible; power-norm product below one. |
| Solvability and bound | ESTABLISHED in Lean | Unique solution XA−DX=R, ordered powers and quantitative residual bound in the actual rectangular operator space. |
| Native free quotient | ESTABLISHED by exact Python replay | F L=0 and F(L−iN1)=D_F F, retaining the full lower L at k=1 and zero insertion. |
| Small native block | ESTABLISHED | All128 entries are checked: D_F=diag(i I64,−i I64). Coordinates0,64 give D=diag(i,−i); no coupling to other quotient coordinates. |
| Norm and inverse | ESTABLISHED in Lean | On complex pairs with sup norm: D²=−I, norm(D)≤1, (2I−D)^−1=diag((2+i)/5,(2−i)/5), inverse norm≤1/2. |
| Native rectangular instance | ESTABLISHED in Lean | The +i native eigenline drives the pair with receiver2I−D; unique two-by-one solution with norm(X)≤norm(R). |
| Pointwise perturbation | ESTABLISHED in Lean | For a bounded perturbation E on this pair, norm(E)<2 implies 2 belongs to the resolvent of D+E. |
| Full interacting certificate | UNDETERMINED in Lean | Actual John matrix norm/power enclosures, interacting state space and omitted native remainder are not imported. |

The test point **z=2 is a computational resolvent control**. It is neither an
adopted physical coupling nor the native John harmonic shift. A resolvent bound
at one point says nothing by itself about the absence of growing eigenvalues,
spectral counts or evolution stability.

## Rectangular bridge

[RectangularSylvester.lean](../../Lean/GUFormalization/RectangularSylvester.lean)
constructs T(X)=D^-1 X A on bounded maps E→F. It proves
T^m(X)=D^-m X A^m and norm(T^m)≤norm(D^-m) norm(A^m).
Block-power contraction then gives invertibility of I−T and unique solvability.
A vector residual estimate supplies the quantitative norm bound without treating
rectangular X as an element of an endomorphism algebra. No diagonalization or
commuting-factor assumption is needed. E need not equal F.

[NativeDiracCertificate.lean](../../Lean/GUFormalization/NativeDiracCertificate.lean)
instantiates the machinery with the actual free block and the stated test shift.
The original square-algebra pilot remains unchanged.

## Provenance and interaction ceiling

The exact fixture reconstruction and Clifford composition are Python checks.
Lean verifies the literal extracted block and its abstract surrounding theorems;
it does **not** verify the Python E1920 reconstruction. The runner checks the
Lean block definition against the extracted entries and records source hashes.
This boundary is explicit rather than represented as an axiom inside Lean.

A sign-flipped entry preserves D²=−I but fails the adapter-entry comparison;
checking only the square would miss that error. The same adapter validator rejects that value mismatch. This is an adapter-value
control, not an end-to-end mutation of the native fixture.
The exact interaction control uses the actual first real John vertex V and the
owned right inverse J0 of F. It finds
F V (I−J0 F) nonzero: coefficient **−18**, block(0,4), Clifford mask209.
Thus the free record cannot simply be reused as an autonomous interacting
quotient. This rechecks an existing limitation; it is not a new physical kill.
A future full John certificate must retain the missing interaction information.

## Verification

Replay with the existing research Python environment (SymPy and native fixture
dependencies):

```sh
python tests/program-focus/lean_native_certificate.py --verify
```

The runner performs the exact native extraction, target-only Lake build, serial
single-thread Lean elaboration, dependency audit, source/hash comparison, and an
intentionally false complex arithmetic theorem that must be rejected.
[Evidence](lean-native-certificate.json) records measured times, toolchain,
Mathlib revision, hashes and twelve audited theorem entrypoints. Their
transitive proof dependencies contain only propext, Classical.choice and
Quot.sound; there are no unfinished proofs or compiled numerical oracles.
Builds use warm dependency caches and are not clean-install benchmarks.
Internal read-only mathematical review checked factor order, rectangular typing,
completeness requirements and the free-versus-interacting ceiling. It found no
mathematical defect and clarified the adapter-control scope above. This is not
external-expert certification.

Initial measured source elaborations took 3.56 seconds (rectangular) and
4.03 seconds (native block) with cached dependencies.

## Closeout

Actual delta: a reusable rectangular analytic certificate and a genuine native
free-block instantiation replace the preceding scalar-only demonstration.
The native extraction remains outside Lean, and full interacting John norm
certification remains UNDETERMINED. The next informative step is an exact sparse
entry/row-norm certificate for one full960 John block, followed by its power
bounds, without dropping its lower terms or interaction channels.

No SOURCE verdict, scientific ledger, pillar, priority, choice budget, forecast
score or scientific counter changed. Counter286 and cadence remain unchanged.
This work hardens known mathematics and owned coefficient identities; it does
not establish physical positivity, a conserved physical current or an admitted
state space.
