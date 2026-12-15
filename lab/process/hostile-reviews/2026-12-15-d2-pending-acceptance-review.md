---
title: Pending D2 cone and spectral-form acceptance review
status: process
doc_type: internal-review
created: '2026-12-15'
program_target: LB-CLASS
tier: T1
claim_effect: none
---

# Result: core arguments survive; corrections and integration remain

**ESTABLISHED review findings:** the pending candidates have reproducible exact certificates, and the fresh reviewers found concrete scope errors. **UNDETERMINED final acceptance:** this report does not promote the candidate results onto main. No matrix, forecast outcome, scientific counter, physical choice or SOURCE status changes here.

Main basis: `175aa6ecd87591425a09c528dd9d09a3c9d996a0`. Candidate inspected: `3076b3d4e58bf0c01d54692a8eabc4197b018b3f` on `origin/claude/d2-global-balance`. The other preserved branch, `origin/conflict/cone-acceptance`, ends at `f598fe367`. All candidate citations below are pinned to the inspected branch, not claims that their files exist in accepted main.

Preflight: finish pending Tier1 review before new science. Expected delta: independently check the proofs and produce exact correction and integration instructions. Kill condition for acceptance: any unrepaired proof, scope, reproducibility or provenance gap. This is completion work on existing attempts, not a new scientific trial; no new forecast or counter credit. Observer premise: native leading D2 coefficient geometry, not a physical readout/state or adopted regulator.

## Sources and actual review

- [Cone candidate](https://github.com/disruptionjoe/gu-formalization/blob/3076b3d4e58bf0c01d54692a8eabc4197b018b3f/explorations/conditional-build/d2-cone-decision-2026-12-15.md).
- [Spectral/local-sign candidate](https://github.com/disruptionjoe/gu-formalization/blob/3076b3d4e58bf0c01d54692a8eabc4197b018b3f/explorations/conditional-build/d2-spectral-form-2026-12-15.md).
- [Inherited cone review](https://github.com/disruptionjoe/gu-formalization/blob/3076b3d4e58bf0c01d54692a8eabc4197b018b3f/lab/process/hostile-reviews/2026-12-15-d2-cone-decision-review.md).

Two fresh read-only specialists (cone/algebra and local analytic geometry) and one fresh hostile reviewer examined the pinned candidates. Their agreement is internal review, not external certification. The cone specialist separately reproduced the two rank-seven positive balances, the symmetric mu identity and both spectral expressions on the eight certificate matrices without importing the probe. The geometry reviewer checked the quartic equality set, smoothness through null directions and analytic remainder estimate. The hostile reviewer challenged measure support, covariance and integrability. Their common disposition is conditional acceptance after corrections, not acceptance of the unedited branch.

## Required corrections, ready for integration

| Location | Defect / exact correction | Effect on central claim |
|---|---|---|
| Cone headline item2 and section4 consequence | “No balanced positive measure” on the positively co-diagonal class is false. The point mass delta_eta is a counterexample because F(eta)=0. Replace with: **An integrable positive measure supported in this class balances iff it is carried by the conformal ray {a eta:a>0}. In particular no nonempty full-dimensional open region compactly inside this class balances.** | The strict sign away from the ray and open-region exclusion survive. |
| Spectral Theorem C proof(c) | Fixed-clock seven coordinates are not full Lorentz invariants; ell-star is explicitly not boost-invariant. Replace the premise with simultaneous Lorentz covariance of curvature and clock, and reflection parity of the particular ell-star contractions. State the degree-at-most-four clock-polynomial bound and why each component is even before using the rank-ten interpolation. | The interpolation argument needs this repaired justification; the checked formulas remain consistent. |
| Spectral Corollary G and open-region summary | Arbitrary positive Borel measures need not have a finite coefficient integral. Require integral ||F|| dnu < infinity for the vector conclusion. Without it only the extended scalar integral is strictly positive. For open regions require integrability; compact closure in the fibre suffices. | Compact-region noncancellation survives. |
| Spectral frontmatter and informal zero-set labels | “Triple-eigenvalue family” is too broad at Jordan points. Use **eta-multiple plus rank-one family y=a eta+c w w^T**. The candidate itself has an order-three nilpotent example with positive ell-star. | Preserves the actual proved equality set, including null rank-one directions. |
| Cone uniqueness summaries | Theorem3 identifies the K-average of a putative separator. Say **unique K-invariant/averaged obstruction**, not uniqueness of all functionals in the189-dimensional dual cone. | No full local dual-cone classification is claimed. |

The two significant geometric checks are sound at the stated coefficient scope. For the local lemma, the nonnegative quartic alone is insufficient, but the candidate also proves second-order vanishing of the remainder on its zero cone and transverse Hessian nondegeneracy. These give uniform control near the cone link. The rank-one cone is smooth away from zero even at null directions: the map w -> ww^T-tr_eta(ww^T)eta/4 is an immersion modulo w -> -w; elementary rank comparisons distinguish its two signed sheets. The gradient continuation can be clarified by clearing nonzero metric denominators and using a polynomial identity in (a,c,w), rather than relying on an implicit connectedness statement.

## Reproducibility and proof ceiling

Serialized replay on the pinned candidate:

- `python tests/program-focus/d2_cone_decision_probe.py --verify`: **PASS**,162 exact assertion evaluations; certificate unchanged.
- `python tests/program-focus/d2_spectral_form_probe.py --verify`: **PASS**,92 exact assertion evaluations; certificate unchanged.
- Core Lean4.32.0-rc1 direct checks of `Lean/GUFormalization/D2ConeDecision.lean` and `D2SpectralForm.lean`: **PASS**, both exit0. No build products or candidate files changed.

The default Python lacked SymPy; replay used the existing cached SymPy environment, without changing repository dependencies. This was an environment correction, not a failed mathematical check. Lean checks only the closed integer statements in those files. It does not formalize the averaging, moment-realization, covariance interpolation, analytic local lemma or full local sign theorem. No finite sample bank is promoted to a universal proof.

## Integration and provenance are unfinished

A no-commit merge trial against current main conflicted in `lab/process/scientific-forecasts.json` and its generated `.md` view. It was aborted, leaving the candidate branches unchanged. The repository Git rule stops a same-line conflict; this review continued on separable paths. No conflict markers or candidate edits remain on main.

The conflict is accumulated forecast history, not a reason to discard either side. Main has later registrations and retains the cone attempt as registered. The candidate additionally contains the spectral registration; both candidate outcomes are still null in its forecast JSON. The recommended reconciliation is a union by immutable attempt id, preserving main's later entries and both original probability vectors/provenance, then regenerate the readable view. Only after the corrected proofs pass acceptance should the existing attempts be closed and counters/evidence reconciled through the normal rules. Cone registration is explicitly post-scout verification confidence, not blind calibration; retain that exclusion.

Both candidate notes claim bookkeeping in matrix entries which are not present in current main, and the spectral note links a review file absent from the pinned candidate. A missing review artifact does not prove that no prior review occurred; it means the stored acceptance claim cannot yet be verified. Replace those premature completion statements with actual review and bookkeeping evidence at integration. This report supplies fresh review evidence, but does not silently close attempts or insert results.

## Closeout and next action

The substantive picture is promising but conditional: the reviewed leading coefficient can cancel globally, while sufficiently near the section it cannot cancel over an admissible open region. This concerns the leading reconstructed D2 coefficient only, not a physical regulator, finite coupling, state positivity or SOURCE. The corrections distinguish point-supported measures from open regions and fixed-clock invariance from covariance.

Next: integrate the five corrections, reconcile the forecast files without changing their priors, replay affected checks, then finish Tier1 bookkeeping. An explicit-radius calculation should wait until this acceptance is durable. Keep both existing candidate branches for their unique unfinished work; no new scientific branch or bet is needed. This report and manifest are the only main-branch effects of this run.

## Subsequent acceptance completion — 2026-12-15

The provisional findings above are preserved as history. Joe authorized the stated reconciliation by subsequent Go. The five corrections, fresh recheck, exact replay and original-prior bookkeeping are now recorded in [final acceptance](2026-12-15-d2-spectral-form-review.md). The corrected candidate results are integrated alongside this append; no unresolved forecast conflict remains.
