---
title: Internal T1 review — D2 seven-invariant cone decision
status: process
doc_type: internal-review
created: '2026-12-15'
---

# Accepted after one blocking correction

Three independent read-only reviewers examined the frozen draft of [the owner](../../../explorations/conditional-build/d2-cone-decision-2026-12-15.md), its probe, certificate and Lean file: a convexity specialist, a Lorentz and Taylor specialist, and a hostile reviewer. This is internal T1 acceptance. It is not external review, and the Lean file certifies integer arithmetic only.

## What survived independent recomputation

- **Theorem 1 and the certificate.** The convexity specialist rebuilt the seven invariant coordinates from the definition with separately written code and reproduced the exact zero balance, the weights and rank 7. The averaging lemma, the convexity step and the transfer through the moment theorem were accepted.
- **Theorem 2 on its corrected class.** Two reviewers re-derived the diagonal closed form and the 36 entry constants, and confirmed strict positivity on positively co-diagonal metrics.
- **Theorem 3.** Two reviewers reproduced the second-order relation 16 a_S + 9 a_V + 6 a_T = 0, the line spanned by ell-star, and the Casimir spectrum of the seven invariants: eigenvalues 0, 8, 24 with multiplicities 2, 3, 2.
- **Lean and mutation tests.** The hostile reviewer replayed the Lean file and confirmed that corrupted weights and metrics are rejected.

## Blocking finding, fixed

The draft said that the invariant mu is positive on every co-diagonal metric and that cancelling regions must therefore contain metrics with complex eigenvalue pairs or Jordan structure. That is false. Two reviewers and the successor run's own probe found it independently:

- mu(F(diag(1,-1,3,5))) = -56/225 and mu(F(diag(1,-1,4,4))) = -25/16, both co-diagonal with real relative eigenvalues, two of them negative.
- The Lorentz specialist produced an exact positive balance of eight co-diagonal metrics with four distinct real relative eigenvalues, two negative. It is now stored as [data](../d2-cone-decision-codiagonal-balance.json) and verified by the probe.

The theorem, the consequence, the headline and the plain-English paragraph are now restricted to **positively co-diagonal** metrics, and the note says plainly that the two-negative real class carries a balance on its own.

## Other corrections made

| Finding | Disposition |
|---|---|
| "Eight metrics balance" overstated: the eight coefficient vectors are linearly independent in the 189-dimensional space; only their rotation-orbit averages balance | reworded everywhere |
| Post-scout disclosure too weak: metrics, weights, mu and ell-star were all fixed before registration | disclosure rewritten; Brier .0278 marked as not a calibration datum |
| "Removes the gap" and "its shape is forced" overclaimed | title changed; gap statement limited to the leading-order all-clock part and to linear separating identities |
| Lemma needed a nonempty set, connectedness of the fibre and a stated reason for Lorentz equivariance | added |
| Universal Taylor statements rested on sampled directions | invariance argument added for order 2; order 3 now follows from Theorem 3 and from the successor's closed form |
| Block-trace identification of mu and its descent condition are not in the probe | stated as reviewer-verified prose; mu noted as one choice in a 2-dimensional invariant space |
| Index convention in the diagonal form; "(2,2)" is a 2-dimensional sector and ell-star mixes its two copies; degree bound 3 | corrected |
| Sign-flip control did not test what it claimed; no signature control | probe now tests the positivity predicate and that -y has identical coordinates and is excluded only by signature |
| Assertion counts and "independent replay" wording | now "162 assertion evaluations under 59 names" and "deterministic replay of the same code" |
| F(y) = 0 does not imply y proportional to eta (Kerr-Schild metrics) | added to limits |
| No statement of which earlier open questions are resolved | supersession paragraph added |

## Strongest overclaim rejected

Reading the eight metrics, or the non-constructive balls, as a regulator or as evidence about a physical region. Neither is. The result is a statement about the leading order-h coefficient only; finite-h cancellation, the full order-4 operator, class-C membership and state positivity are untouched.

## Bookkeeping

Joe-directed LB-CLASS run on 2026-12-15. The preregistration is post-scout and is disclosed as such. Matrix entry `d2_cone_decision_2026_12_15`. No scientific matrix cell or intersection, ledger verdict, SOURCE, grade, bet, cap, priority or physical choice changed.
