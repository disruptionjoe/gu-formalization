---
title: Symmetry rigidity and finite-jet ambiguity manuscript
status: draft
doc_type: paper-package
created: '2026-11-26'
program_target: LB-CLASS
tier: T2
expected_delta: A standalone mathematical draft with explicit hypotheses, geometric example and checked prior-art positioning.
actual_delta: Ten-page manuscript with editable LaTeX, full proofs, explicit local Dirac example, primary references and reviewed scope.
classification: INTERNAL_STRUCTURAL_ONLY
---

# Symmetry Rigidity and Finite-Jet Ambiguity for Analytic Extensions on Metric Fibres

**Working draft, not a publication candidate or submitted paper.**

[Read the PDF](manuscript.pdf) · [Edit the LaTeX](manuscript.tex) · [Premise ledger](CLAIM-AND-PREMISE-LEDGER.json) · [Verification](VERIFICATION.md) · [Review](review.md) · [2026-12-14 readiness and companion assessment](READINESS-2026-12-14.md).

## The paper's argument

Within a precisely specified class, symmetry forces constant linear-hyperplane seeds onto the trace plane. That surviving plane supports every analytic section history, while invariant seed profiles leave infinitely many bulk extensions indistinguishable through any fixed finite section-normal jet.

The draft leads with the rigidity result and follows it with exact filtered ambiguity. Equivariant CK extension is established mathematics, so finite-jet nonuniqueness alone would be a weaker publication claim. The combined theorem is a specific structural synthesis, not a new general CK theorem or a worldwide-priority assertion.

A self-contained local pseudo-Riemannian Dirac example verifies that the operator class is nonempty. It is an affine geometric example, not an identification with GU's source operator. The reconstructed vector-spinor application is a short, conditional discussion. The main argument requires no physics-ledger vocabulary or internal research history.

```gu-typed-objects
result: manuscript on seed rigidity and finite-jet extension ambiguity
carrier: finite-dimensional complex modules V and nonzero W; analytic fields on an affine metric bundle LAYER=ambient BRIDGE=physical_domain_unproved CHIRALITY=N/A
pairing: no physical positive pairing; explicit pseudo-Riemannian metric only in the Dirac example ON=declared_carriers
real_structure: real eta-self-adjoint metric variables and complex carrier modules
grading: normal polynomial degree only, not chirality or particle families
action_owner: repository-construction mathematical example and conditional reconstructed operator application
target: section observation and analytic extension MAP-TYPE=intertwiner
```

> **GU-COMPARATOR-ROUTING.** Classification: `INTERNAL_STRUCTURAL_ONLY`. See [source-native routing](../../../lab/methods/source-native-comparator-routing.md). The ordinary Dirac example is not a source-operator replacement. K95/K77, fullU/additionalSp, independent barred fields/physical adjoint, total/observed/physical gradings and literal observation/physical quotient remain distinct. No GU, class-C, generation, chirality, ghost or ledger verdict follows.

## Scope and next use

The manuscript distinguishes constant seeds from unrestricted profiles, finite jets from all analytic jets, and bulk nonuniqueness from failure of observed predictivity. A chosen state space or quotient can restore uniqueness. The main missing physical input remains a source-supported admissibility or quotient rule.

The 2026-12-14 preparation pass replayed the independent checks, reviewed the analytic proofs, clarified germ conventions and added the Craig-Weinstein precedent. The appropriate next manuscript step is author review of the revised draft and its narrow contribution claim. Research continuation remains the existing source-supported restriction/quotient and separately scoped weak-response work; drafting creates no checkpoint or priority change. A decision to stage or submit is separate from completion of this draft.

To rebuild from the repository root:

```sh
bash papers/drafts/symmetry-rigidity-finite-jets/build.sh
```

The script uses cached Tectonic resources and writes intermediates under `_local/`. See verification for first-use font resources and the formalization boundary.

## Independent finite verification (2026-12-11)

A [separate standard-library implementation](INDEPENDENT-CHECK.md) reproduces selected finite representation, conormal, Jacobian and counting certificates with139 exact checks. Run `python3 papers/drafts/symmetry-rigidity-finite-jets/independent_check.py --verify` from the repository root. This adds reproducibility, not a new theorem, full analytic formalization or publication-status change.
