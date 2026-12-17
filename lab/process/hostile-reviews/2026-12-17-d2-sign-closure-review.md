---
title: D2 full split-sign T1 review
status: review
doc_type: internal-review
created: '2026-12-17'
---

# Internal T1 review

Candidate: [full split-sign closure](../../../explorations/conditional-build/d2-sign-closure-2026-12-17.md). Two read-only specialists and one hostile reviewer inspected the candidate, probe, certificate, preregistration and inherited proofs. None edited files or executed heavy checks; lead serialized verification.

- Topology specialist: ACCEPT. Both D-positive sign components are convex and nonempty. Relative closure of strict feasibility follows from the boundary lemma, including exclusion of t=(0,0). No compactness or assertion at infinity/D=0 is needed. An isolated feasible component cannot evade the exact controls.
- Algebra specialist: ACCEPT. Strip roots, determinant, stationary point/value and equality-family signs are correct. A nonnegative boundary stationary point is exactly an aligned-shift or zero-shift metric, so Theorem4 applies. Native dependency chain is spectral-form -> split-sign polynomial -> copositivity -> face-sign equality -> present closure; no independent native curvature derivation is claimed.
- Hostile reviewer: ACCEPT. No circularity found in the aligned-shift dependency. Singular face Hessians and repeated eigenvalues are covered by the predecessor. Recommended limiting the next-question consequence to integrable nonnegative measures and distinguishing residual cancellation from full coefficient cancellation; lead integrated this wording.

Lead deterministic replay passes21 exact checks; seven core Lean arithmetic statements pass. Lean does not formalize the connectedness argument or native coefficient theorem. Initial JSON replay found tuple/list serialization mismatch in the control records; fixed by emitting lists, then regenerated and replayed without mathematical change. A forecast-index variable error was fixed and published before computation; probabilities stayed unchanged. No external certification is claimed.
