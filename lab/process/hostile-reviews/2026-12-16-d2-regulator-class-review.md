---
title: D2 regulator-class specialist review
status: process
operational_state: review-complete
doc_type: internal-review
created: '2026-12-16'
---

# Independent internal T2 review

Candidate: [regulator class](../../../explorations/conditional-build/d2-regulator-class-2026-12-16.md), preregistration `7cdb3387`, draft reviewed at `8ed4e977`.

One read-only specialist (Lie group actions, real algebraic inequalities), instructed to break the note: **ACCEPT WITH REQUIRED CHANGES.** No blocking defect; no mathematical error found in Theorems 1, 3, 4, Lemma 5 or Corollary 1; no counterexample to the registered question, which stays UNDETERMINED.

## Required changes, all applied

1. Theorem 2, last clause, was false as worded: a point mass at a double-eigenvalue metric charges open sets and has a one-dimensional kernel. Now stated for measures giving positive mass to the regular set.
2. The conditional sentence of section 6 was false for measures carried by the zero set (Kerr-Schild metrics and the zero family meet A). Now stated for open regions and for measures not carried by the zero set.
3. "Descent condition is exactly annihilation of the Euler form" was wrong: the kernel has three rotation-invariant quadratics and the Euler form is a multiple of one. Now restricted to the three parity-even Lorentz-invariant forms.
4. Section 4 counts: 4 of 12 fixed-connection controls and 2 of 24 eliminated cases are at the section and zero; informative cases have at most 6 nonzero entries; all are diagonal. Now stated.
5. Theorem 1 wording: title, "convergent" and "impossible" replaced by statements about absolute convergence.
6. Registered secondary items now have explicit dispositions (Lorentz saturation answered, nested-cone class not done, spectral density derived).
7. Closeout artifacts (this note and the matrix entry) created in the acceptance commit.

Minor items applied: proof order of Corollary 1 (at least 2 invariants by complete reducibility, at most 2 by the probe), action-side and Tonelli conventions in Theorem 1, six rather than seven essential variables, scope of the 210-pair agreement, attribution of the spin-(2,2) statement, nine rather than five days.

## What the reviewer ran or re-derived

- By hand: every step of Theorem 1; the sum-of-squares argument of Theorem 2; the two class vectors, the four dual pairings and mu = 40 aW - 24 aR component by component; item 5 and the signature (6, 3) of Theorem 3; the case split of Theorem 4; Lemma 5 and the equivalent description of A.
- Computer algebra: the closed form of Theorem 4 against the global formula of the predecessor's Theorem C on the aligned family.
- Fast replay of the probe passed. Counts in the note confirmed against the files.
- Search for a negative value of ell-star in A: about 22 million floating-point samples in several regimes with exact re-evaluation of flagged points, 120 exact-arithmetic local minimizations, 3,000 exact aligned metrics and 800,000 floating-point aligned samples. No exact negative value. Not every floating-point negative of the first pass was re-evaluated exactly; those re-evaluated were rounding.

## Not checked by the reviewer

The slow owner-code comparison (certificate entries were read), the Lean file contents, the section 5 tallies, the inherited spin-(2,2) attribution, the lead's uncertified scouting numbers, and F = 0 on Kerr-Schild metrics (taken from the predecessor). The lead ran the full probe with replay and the Lean kernel check.

## Reviewer's proof route, unverified

A is linear in the clock weights. On the real-spectrum part the claim would follow from copositivity of an explicit three-variable form; on the complex part numerics suggest N0 - 8 N2 >= 0. Recorded in the note as a next object, not as a result.

Acceptance is limited to the stated leading-coefficient structure. No Lean formalization of the theorems and no external-expert certification.
