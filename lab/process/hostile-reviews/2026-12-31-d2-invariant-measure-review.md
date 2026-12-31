---
title: Independent T2 review of the invariant-measure theorem for the fibre of metrics
status: process
doc_type: review
created: '2026-12-31'
---

# Accepted after two required amendments and one correction of the reading

One independent read-only specialist reviewed the [candidate](../../../explorations/conditional-build/d2-invariant-measure-2026-12-31.md), its preregistration, probe and certificate, and the notes it extends. It was asked to try to break the theorem. It could not: **the theorem is true and the written proof is correct for a continuous representation.** It attached three major findings, none a mathematical error in the theorem.

## What the reviewer checked and found correct

- **Measure theory.** Only invariance of m and the change of variables for nonnegative Borel functions are used. Nothing needs σ-finiteness or regularity. All sets used are Borel.
- **Steps 1 to 3 and the assembly of null sets**, including the direction of the change of variables, finiteness of the constants, the bijection and disjointness in the annulus argument, and the case of a negative weight.
- **Corollaries 1 to 3**, and that Theorem 1 of the regulator-class note is recovered, including its displayed consequence for the invariant functional.
- **Sharpness examples.** The null-cone orbit is the quotient of the group by a unimodular subgroup and carries an infinite invariant measure.

## Independent recomputation (own exact script, probe not imported)

- The symmetric matrices killed by the three boost generators are exactly the multiples of η.
- Each boost generator on symmetric matrices is diagonalizable with weights −2 to 2.
- The sl(2, ℝ) brackets used for general representations.
- The owned form B_y, re-implemented from its defining formula, is equivariant for one metric and one boost on two curvature tensors, fails for a shear, and vanishes at η, 3η and a null rank-one perturbation. The re-implementation agrees with the owned one.

## Findings and disposition

| # | Severity | Finding | Disposition |
|---|---|---|---|
| 1 | Major | The draft added "continuous" to the registered hypotheses without saying so | Fixed: Lemma 0 shows continuity is automatic on the span of the image, by automatic continuity of Borel homomorphisms; the difference is disclosed |
| 2 | Major | The reading claimed a convergent nonzero value is itself frame-dependent. False: owned orbit averages give positive rotation-invariant measures with exactly Lorentz-invariant coefficient | Fixed. The counterexample is now a Proposition and a probe check; the headline, reading, front matter, plain-English paragraph and the earlier register capture are corrected |
| 3 | Major | The sl(2, ℝ) brackets, an ingredient of the general case, had no probe check | Fixed: added |
| 4 | Minor | The action is a right action; the convention remark was inaccurate | Fixed: conventions stated explicitly |
| 5 | Minor | Passing to the 189-dimensional quotient needs the quotient map to be equivariant, not only the conclusion to descend | Fixed |
| 6 | Minor | Equivariance and vanishing on the whole ray were only sampled | Fixed: hand arguments added |
| 7 | Minor | "Invariance alone" should say "with absolute integrability" | Fixed |
| 8 | Minor | Compact control was a finite group tested on half its elements | Fixed: all 24 tested; argument for any compact group added via the owned invariant functional |
| 9 | Minor | Signed-measure corollary: hypothesis and the case of two infinite parts | Fixed: restated for a pair of measures |
| 10 | Minor | Title and headline said "reads only the section" | Fixed: the conformal ray, under absolute integrability |
| 11 | Minor | A probe check name claimed more than it tested | Fixed: now tests the spectral formula for the finite boost |
| 12–15 | Note | One nappe of the cone; inherited diagonalizability; a reference; "exact" analogy softened | Adopted |

## Scoring

The reviewer judged independently: not RULED OUT, because there is no counterexample and continuity is not an extra hypothesis (it is the standard meaning of a representation of a Lie group and is in any case automatic by the lemma); not UNDETERMINED, because the one gap closes by a short standard argument it checked; **ESTABLISHED, conditional on findings 1 and 3**, both now done.

## Limits

The lead regenerated and replayed the 21 exact controls after integration. The reviewer ran the probe's replay and its own script and made no edits. The reviewer did not re-read the note after integration. Internal T2 review is not external-expert or proof-assistant certification. Acceptance supports a statement about measures on the fibre at a point; no regulator, state or physical conclusion.
