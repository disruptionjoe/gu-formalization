---
title: Internal T2 review of original-current radial weights and natural tangent controls
status: review
doc_type: review
created: '2026-12-11'
classification: INTERNAL_STRUCTURAL_ONLY
---

# Review scope

One separate read-only specialist reviewed the concrete note and probe under brief_version1.4. No owner edits, heavy parallel verification or external review. The finite-weight theorem is written mathematics supported by exact controls, not a Lean formalization of D2.

Accepted after these corrections:

- Use finite-pole h coefficients, not universal analyticity: independent tangent slots may not scale with h.
- Retain invariant natural Lie derivative for the displacement. A quadratic base vector field can change the ambient spinframe even at xi=partial xi=0.
- Compensated pullback is a generic finite-regulator parametrization identity. Equality to the native extended potential, original charges and first-class status remain uncomputed.
- Restrict the coefficient theorem to the action-derived algebraic finite-jet representative. An arbitrary improvement dY need not preserve finite weights.
- The exponential control checks a particular weight-set annihilator. The written highest-exponent argument, not that one check alone, excludes every finite Laurent solution of u'+hu=0 for h nonzero.

The affine lapse cancellation is also explicitly local to the cutoff-one neighborhood; transition terms are retained.

All corrections are incorporated. Producer and full replay pass177 exact component checks. No acceptance-blocking issue remains at the stated local-coefficient/control scope. Full coupled current evaluation, radial solution-domain bounds and global corner/preservation obligations remain UNDETERMINED. No physical or SOURCE disposition follows.
