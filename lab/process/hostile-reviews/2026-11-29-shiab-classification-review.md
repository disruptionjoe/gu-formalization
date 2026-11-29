---
title: Fixed-linear Shiab classification internal review
status: process
doc_type: review-receipt
created: '2026-11-29'
---

# Review receipt

| Reviewer | Independence and scope | Disposition |
|---|---|---|
| shiab_algebra_review | Development-stage read-only check; contributed parity shortcut. Not counted as an independent acceptance specialist. | Algebra accepted |
| shiab_variation_review | Independent variational signs, finite Hessian/all-index extraction, real-form/Spin bridge and report | ACCEPT; compiler/axiom check passed |
| shiab_final_algebra_review | Independent matrix proof, centered adjoint and central remainder; final artifact | ACCEPT |
| shiab_hostile_review | Independent hostile counterexamples, omitted-premise controls, source-wide overclaim attack | ACCEPT; compiler/axiom check passed |

Read-only internal agent reviews; no external human certification. No reviewer
edited files or ran a heavy job. Lead compilation owns the verification receipt.

Corrections incorporated: Hessian symmetry now yields raw cyclicity even with
repeated exterior labels; trace adjoints and their centering are constructed;
the full zero-family converse is proved. The report spells out the exterior
skew hypothesis and the common factor2 in its expanded Hessian. Real matrices
are not identified with native u(H); normalized complex chirality is not asserted
to be a native real translation. Hodge2→12 Yang–Mills is outside the theorem.

Three controls independently suggested by the variation and hostile reviews
are checked symbolically on arbitrary Mat2 inputs: removing parity, quadratic
or cubic compatibility admits a nonzero exterior-skew map. Explicit cubic
failure −2 versus0 agrees with hand derivation. These are diagnostic controls,
not alternate physical choices or an anomaly/subgroup classification.

```gu-typed-objects
result: acceptance review of universal matrix and finite Hessian coefficient theorem
carrier: full finite matrix algebra over characteristic-zero field LAYER=ambient BRIDGE=written-realform-and-Spin-transfer CHIRALITY=N/A
pairing: bilinear matrix trace ON=full-matrix-carrier
real_structure: separate real and complex matrix instances; written native real-u(H) complexification
grading: exterior labels and conjugation parity only
action_owner: repository-construction -- source-shaped fixed-linear action with separately matched endpoints; smooth bridge not formalized
target: proof and scope review MAP-TYPE=intertwiner
```

## Validation and reproducibility

The two proof modules are checked on the pinned Lean/mathlib environment with
single-thread compiler jobs. The main coefficient theorem is universal, not a
128×128 numerical census. Exact code, build/axiom receipts and hashes are in
`lab/process/shiab-classification-formalization.json`.

Early proof-engineering failures were finite-sum simplification, matrix
coordinate rewrites, noncomputable adjoint declaration and module search path.
No mathematical failure was waived. A duplicate targeted compile briefly
overlapped while a polling result was misread; it was stopped/finished before
subsequent jobs. This resource-process error is not scientific evidence; later
verification is serialized. No full-project build is claimed.

Final report and source hashes are recorded in the evidence JSON. No source,
scientific cell, canon, physics-ledger, pillar or physical-choice change.
