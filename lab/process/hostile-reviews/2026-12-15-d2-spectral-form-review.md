---
title: T1 review of pending D2 cone and spectral results
status: review
doc_type: specialist-review
created: '2026-12-15'
---

# Acceptance continuation: corrections required

**ESTABLISHED (review):** two mathematical specialists and a hostile reviewer independently inspected the pending cone and spectral arguments. Exact replay and limited Lean checks are recorded below. **UNDETERMINED (acceptance):** the candidate needs the corrections below and integration before its result claims can be treated as published repository truth. This review adds no scientific counter, forecast outcome, matrix status, SOURCE claim, physical choice, priority or cap change.

Reviewed revision: `f598fe367638183bfd94856c086654d570b28c9b`, branch `claude/d2-global-balance`; published basis: `9e41e23cc2b8732c1e12342265a0ed38d6248e9c`. Candidate owners: [cone decision](https://github.com/disruptionjoe/gu-formalization/blob/f598fe367638183bfd94856c086654d570b28c9b/explorations/conditional-build/d2-cone-decision-2026-12-15.md) and [spectral form](https://github.com/disruptionjoe/gu-formalization/blob/f598fe367638183bfd94856c086654d570b28c9b/explorations/conditional-build/d2-spectral-form-2026-12-15.md). These exact-revision links deliberately distinguish candidate evidence from main.

## Disposition and required corrections

1. **Cone measure claim.** The claim that no balanced positive measure can be supported in the positively co-diagonal class has the counterexample delta_eta: F(eta)=0. Correct replacement: *an integrable positive measure in that class can balance only if carried by the proportional-to-eta ray*. The exclusion for nonempty open regions with finite coefficient moment survives. This is a correction to the candidate, not a new physical no-go.
2. **Integrability.** Spectral Corollary G must assume F is integrable before asserting that its vector integral is an element of the coefficient space. For arbitrary positive Borel measures not carried by the zero family, the scalar integral of ell-star(F) is strictly positive in the extended sense, but the vector integral may not exist. Finite measures with compact support in N, or relatively compact regions with the native smooth density, suffice. Apply this qualification to headline consequences too.
3. **Covariance and the interpolation proof.** The seven coordinates are clock-dependent rotation invariants, not individually Lorentz invariant. Theorem C must use simultaneous Lorentz covariance of curvature and clock. Add the dual-tensor degree argument below before using rank-ten interpolation as a universal identity.
4. **Uniqueness scope.** Replace “exactly one sign obstruction” by “one ray of rotation-averaged invariant linear sign obstructions.” Averaging does not establish uniqueness of every unaveraged dual functional.
5. **Review and bookkeeping provenance.** The candidate cites this review file before it existed and claims matrix entries `d2_cone_decision_2026_12_15` and `d2_spectral_form_2026_12_15` that are absent at the reviewed revision. This review supplies actual review evidence only; those completion claims still need correction or genuine integration. Cone review's owner link needs `../../../explorations/`, not `../../explorations/`. Do not count this acceptance continuation as another scientific run or rescore either forecast. Keep the cone forecast explicitly post-scout and outside calibration evidence.

## Specialist 1: local positivity, including the null directions

The quartic decomposition, cone lemma and local positivity implication are sound conditional on Theorem C and exact replay. No null-direction exception was found.

For q2>0, equality in the displayed nonnegative decomposition forces

    T = diag(2t,-t,-t), v = (b,0,0), a = (3t^2+b^2)/(4t), t != 0.

These are precisely traceless projections of signed rank-one matrices: take spatial entry 3t, mixed entry b and temporal entry b^2/(3t). When q2=0, equality forces v=0 and leaves the temporal rank-one family. This includes null rank-one directions.

For Q(w)=ww^T-(tr_eta(ww^T)/4)eta, Q(w)=Q(v) implies ww^T-vv^T=lambda eta. Rank forces lambda=0 and v=+/-w. The analogous differential rank argument proves immersion away from zero; compactness of the normalized parameter sphere gives an embedded closed link. Thus the zero cone has two smooth four-dimensional sheets away from zero.

The uniform cone lemma follows from compactness of that link, positivity of the transverse Hessian and D^2(g-g4)=O(|x|^3). Taylor expansion from a nearest cone point bounds the remainder by O(|x|^3 distance(x,Z)^2), which the quartic lower bound absorbs. The probe's Hessian identity is symbolic in both c,s, including c^2=s^2, not a sample extrapolation.

For a clearer proof that dg vanishes on the whole zero family, clear the rational denominators, substitute y=a eta+c ww^T, and continue the polynomial identity from the open timelike parameter set. This reaches spacelike and null parameters directly.

## Specialist 2: commutator, spectral forms and the interpolation bridge

Independently checked algebraically:

- eta-antisymmetry gives A_P=R_P-S^-1 R_P S=S^-1[S,R_P].
- For null rank-one K=eta^-1 kk^T, K^2=0 and K R_P K=0. Expanding tr([K,R_P][K,R_Q]) therefore gives zero. This proves the full Kerr-Schild coefficient vanishes, not merely its invariant projection.
- The eigenframe coefficient has the stated factor 2 epsilon_ab epsilon_mn (lambda_a-lambda_b)^2/(lambda_a lambda_b lambda_m lambda_n).
- The regular semisimple real-type trichotomy is consistent with both metrics having signature (3,1). Negative real relative eigenvalues occur as one timelike and one spacelike eigenvalue; a complex pair consumes a neutral plane.
- Rational continuation from the open positive distinct-eigenvalue class is valid after clearing denominators; connectedness is unnecessary for this identity argument.

Required interpolation bridge: electric and double-dual electric curvature blocks are quadratic in the clock, as are magnetic blocks using the Hodge star. Their quadratic contractions have clock degree at most four. Spatial projectors add no degree because these blocks annihilate the clock. Under the nondegenerate Lorentz-invariant curvature pairing, the corresponding dual tensors are constant linear combinations of this family: their Gram matrix is clock-independent by covariance. Reflection symmetry makes the diagonal dual evaluations M_PQ even in each clock component. Homogenizing lower-degree terms with eta(u,u)=-1 places them in the ten-dimensional span of u_a^2 u_b^2. Only with this bound does the exact rank-ten, fourteen-frame check prove an identity rather than sample agreement.

## Hostile review

The global weak-separator argument and its transfer to smooth finite ball unions are sound under the stated finite-dimensional span, analyticity, connectedness and equivariance hypotheses. The inherited moment theorem supplies spanning support; the eight seed coefficient vectors themselves do not balance. Their rotation-orbit averages do.

The local quartic-to-analytic argument also survived challenge. The strongest rejected overclaims are the unrestricted measure statements and unsupported acceptance/bookkeeping claims, listed above. Lean certifies finite integer arithmetic only; the universal convex, analytic and spectral theorems remain reviewed prose plus exact computer algebra. Internal agent review is not external-expert review.

## Reproduction and integration boundary

- Cone probe: 162 exact assertion evaluations, deterministic certificate replay passed.
- Spectral probe: 92 exact assertion evaluations, deterministic certificate replay passed.
- Both core Lean files passed under the repository-pinned toolchain; no Mathlib or general-theorem formalization claimed.
- Replays include the probes' existing planted-error controls; reviewers performed separate analytic/code inspection, not another full probe replay.
- The published review undergoes the repository process, forecast, frontmatter, routing, link and hygiene gates.

The attempted merge into main stopped at conflicting additions in `lab/process/scientific-forecasts.json` and its generated view, following the repository's same-line-conflict rule. Main has the accepted LC view-jets entry; the candidate adds the spectral entry and updates the cone result. Neither side should be discarded. The recommended integration preserves all three IDs, preserves the LC entry verbatim, applies only the candidate's cone/spectral updates, and regenerates the readable view. No conflict resolution was performed by this review.

The candidate is preserved as `conflict/cone-acceptance`; the original author's branch remains untouched. This review is separable and published on main. The next step is to apply the bounded corrections, reconcile those forecast additions, complete the missing native routing/counter records once, and rerun the affected gates before publishing the scientific owners. No fresh radius calculation or physical interpretation is needed to close this acceptance boundary.
