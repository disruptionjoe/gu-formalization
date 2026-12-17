---
title: D2 global residual-zero T1 review
status: review
doc_type: internal-review
created: '2026-12-17'
---

# Internal T1 review

Candidate: [global zero theorem](../../../explorations/conditional-build/d2-global-zero-2026-12-17.md). Two read-only specialists and one hostile reviewer inspected the proof, probe, certificate, preregistration and inherited owners. No reviewer edited files or ran computations; the lead serialized all verification.

- Spectral specialist: ACCEPT. Normalization P=Delta^3 Bspec is correct. Real/complex/Jordan equality cases are exhaustive, with the finite weight-difference term retained at the Jordan boundary. Static and shifted rank-one equivalences are correct. Full tensor vanishing remains an inherited theorem, not a projection inference.
- Stationary/measure specialist: ACCEPT. Distinct spatial eigenvalues exclude three active shifts by the Hessian determinant; repeated eigenspaces admit the stated rotations. Singular-face null directions have opposite signs by strict copositivity. Their non-origin axis endpoints transport zero active gradient, contradicting the positive transverse derivative. The sequential-functional measure argument uses vector integrability correctly.
- Hostile reviewer: ACCEPT. No missing degeneracy or quantifier step found. Suggested explicitly covering repeated transverse eigenvalues by continuity in the distinct-block formula; integrated. The result binds only the leading reconstructed coefficient on A and does not supply a physical realization or SOURCE statement.

Lead replay passed28 exact checks and seven limited core Lean arithmetic statements, with three planted-error controls. Native tensor-to-polynomial and spectral authentication remain inherited dependencies. Lean does not formalize the global theorem. Forecast validator caught the omitted requirement-index entry; the entry was added without changing the already published criterion, probabilities or timestamp. Existing typed-carrier defects are reported as baseline, not silently repaired by this run. Internal review is not external certification.
