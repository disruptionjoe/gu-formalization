---
title: Internal review of scalaron backreaction and tensor-factor continuation
status: review
doc_type: review-record
created: '2026-12-03'
program_target: BET-COSMOLOGY
tier: T1
claim_effect: none
---

# Accepted at the stated perturbative scope

[Result](../../../explorations/conditional-build/bet-cosmology-admission-roll-2026-12-03.md). Three read-only agent reviews under the repository's standing request; these are internal mathematical reviews, not independent human or external validation. Reviewers did not edit owner truth or run parallel verification jobs. Lead ran the exact probe and Lean serially.

```gu-typed-objects
result: review of rolling tensor-factor compatibility
carrier: K95 leading-wedge FLRW and TT coefficients LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: variational background equations, no selected positive physical norm ON=reduced_metric
real_structure: real smooth amplitude families
grading: background scalar and tensor polarization
action_owner: repository-construction -- same leading wedge
target: scope and exact compatibility verification MAP-TYPE=intertwiner
```

- **Factor specialist — ACCEPT.** Independently derived the complete arbitrary smooth variations v=A/x² and j=B0/x²+A(q+2d)/(2x³)−w/2 and the common residual. No missing function can cancel the forcing power. First-order factor variations vanish for q>12. Both nonresonant and logarithmic cases pass. Requested explicit amplitude differentiability into C²(I), now included. Inspected the probe and limited Lean scope after they were written.
- **Background specialist — ACCEPT.** Recovered the same-action scalar energy, H correction and fixed-conformal-time scale variation. Verified the native growth/coefficient relation, moment bound and resonant z,q. Constrained smooth ODEs supply local regular families; the Hamiltonian removes constant scale-response freedom while the conformal-origin freedom remains. No V''' or second scalar coefficient enters this stress order. No correction required beyond the same mixed-regularity clarification.
- **Hostile reviewer — ACCEPT.** Strongest objection was summary overbreadth: the exclusion must name the two specified seeds, unit k² coefficient, mode-independent local p,r and pure-growing homogeneous perturbation. All now explicit. No allowed smooth deformation escaping the residual was found. Novelty is the homogeneous on-shell backreaction compatibility, not the old factor theorem, moment bound or inhomogeneous scalar-wave anisotropic forcing. Inspected the47-check probe and seven Lean statements; arbitrary-q and zero-scalar controls are meaningful. Acceptance was conditional on successful compilation, subsequently completed by the lead.

Verification:47 exact symbolic checks and replay PASS; seven finite Lean lemmas PASS. The finite code does not certify ODE existence or the analytic quantifiers; those are reviewed derivations. **ESTABLISHED:** internal acceptance of the stated calculation. **RULED OUT:** only the report's smooth continuation class. **UNDETERMINED:** physical admission/positivity, empirical transfer and SOURCE necessity. No ledger, source, pillar or choice-budget promotion.
