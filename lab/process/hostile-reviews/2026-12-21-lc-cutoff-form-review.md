---
title: Tier1 review of common-domain cutoff form obstruction
status: process
operational_state: reviewed
created: '2026-12-21'
---

# Review scope

Candidate: [lc-cutoff-form](../../../explorations/conditional-build/lc-cutoff-form-2026-12-21.md), preregistration c884803cd, unchanged scalar full-occupation Wick quartic. Two independent specialist reviews and one hostile review; internal reviews are not external certification.

## Specialist1

Accepted the associated-form domain argument, normal-order matrix-element stabilization, normalized actual-operator trial and lower-semibounded extension contradiction. Requested explicit definition of semibounded as bounded below; incorporated. Preliminary readiness review rejected a ground-energy estimate alone as not meeting the queued dense-domain comparison; the accepted test includes the common D_alg and exact cutoff stabilization.

## Specialist2

Independently accepted the common-domain and stabilization proof, trial coefficient and constant, and extension obstruction. Domain enlargement or stronger topology cannot rescue the retained-domain lower bound. The moving-projection example demonstrates only that spectral-bottom divergence does not imply strong-resolvent failure; it is not asserted to reproduce the quartic limit form.

## Hostile review and controls

No decisive defect found in the full-operator or infinite-domain argument. The trial span need not be evolution-invariant and does not replace H_M. Independently replayed the exact probe: PASS30, certificate matched. Normal-order external cancellation, internal-element retention and planted unordered-contraction/normalization errors are covered. The moving-projection numerical controls check a rational bound; the exact complex resolvent identity and strong convergence remain analytic statements in the owner.

Lead Lean check: `lake env lean Lean/GUFormalization/LCCutoffForm.lean`, PASS six arithmetic lemmas, using the repository toolchain. This does not formalize Fock domains, normal ordering, variational principles or infinite-dimensional convergence. Lead exact probe also PASS30.

## Acceptance ceiling

ESTABLISHED eventual full-cutoff scalar matrix elements on common dense D_alg. RULED OUT only lower-semibounded extensions containing D_alg and preserving those elements. Actual full resolvent limit, altered domains/representations, original bet and native K95 remain UNDETERMINED. No construction-space exhaustion, new interaction, datum, physical norm, cap or priority effect.
