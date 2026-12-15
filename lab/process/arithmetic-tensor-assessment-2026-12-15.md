---
title: Arithmetic tensor geometry does not yet supply a native readout bridge
status: process
doc_type: comparator-assessment
created: '2026-12-15'
program_target: LB-CLASS
tier: T3
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
---

# Result: retain a comparator, keep the native priority

**ESTABLISHED documentary distinction:** rank retention and dynamical readout closure are different questions. **UNDETERMINED native application:** the missing object is a same-construction arithmetic tensor encoding of the admitted readout problem, including its allowed operations and error model. The inspected theorem does not by itself supply that encoding. This is not a claim that an encoding is impossible or that the external theorem is false.

**Disposition: adapt and park.** Keep one precise applicability record, linked from the construction atlas. Do not allocate a scientific slot to a numerical substitution that would only repackage an already exact rank. Revive when a concrete compression or distributed reconstruction question has the required model and its answer would change a native next action. Pending T1 acceptance, ordinary scientific selection and LC precedence remain unchanged.

Basis: GU `6092e22d2ea358cffd4c6ef3b18f9cd6740cd4a3`, freshly fetched main. All local owner pointers below were inspected at that revision. External source pin: `openai/math@d8a83e95f2784780115951f4e26343f0de305676`, fetched 2026-12-15. Assessment coverage is the stated rank theorem, the planar-cost framing, the December14 matrix introduction and the release's formalization scope; not the whole repository or all claimed proofs.

> **GU-COMPARATOR-ROUTING.** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`. See [lab/methods/source-native-comparator-routing.md](../methods/source-native-comparator-routing.md). External mathematics is LITERATURE. No physical norm, state, lattice, action, domain or readout is adopted. Held K95; K77 remains an existing control. SOURCE, NGUYEN-FOREST, grades, ledger verdicts and budgets are unchanged.

## 1. The exact theorem selected

Primary source: [Arithmetic tensor geometry, theorem `thm:robust-cut-rank`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L424-L440). The directory names the December11 edition; the TeX title dates the manuscript December9.

For a product Y of shared-index tensors, let

    Y = Z + G + E,
    Z entrywise in 2^(-b) Z,   G entrywise in 2^q Z,
    ||E||_F <= epsilon ||Y||_F,
    b >= 0, q >= 1 integers, 0 <= epsilon < 1.

For a fixed cut, write r=rank(flatten(Y)), R=rank(flatten(Z)). The stated bound is

    R >= (1-epsilon^2) r
         [q-log2(1+epsilon/sqrt(1-epsilon^2))]/(q+b).

The planar theorem additionally concerns shared indices placed at Euclidean terminals, local maps and wire cost under tensor powers. These are specified representation resources, not physical spacetime, energy or operator eigenvalues. The rank theorem is the smaller first comparison; no planar embedding is needed for it.

This assessment uses the statement conditionally. It does not certify the manuscript proof. The [family385 Lean guide](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md) says its Beal proof differs from the manuscript and does not cover the other three main results, including simultaneous adelic comparison. No Lean build or axiom audit was performed here; formalization of one result is not verification of every result in the release.

## 2. Match against one actual owned readout

[Joint-view-cover](../../explorations/conditional-build/joint-view-cover-2026-11-29.md), sections3-4, gives O=(F,A,B): E1920 -> V384, an explicit right inverse, rank384 and kernel1536. The two views (F,A+B) and (F,A-B) each have rank256 and share a rank128 rowspace. These are coefficient maps, not independently supplied local tensor factors. The full normal-view family has rank1408 and kernel512; it reconstructs the hidden normal gamma kernel of dimension1152, not the entire carrier.

| Required identification | What is owned | Applicability decision |
|---|---|---|
| Target Y and its cut | Linear O and its right inverse; exact ranks and overlap. | O is not presented as a product of shared-index tensors. A matrix can be regarded as a two-factor tensor, but that alone does not identify it with this Y. |
| Arithmetic coordinates | Exact Clifford/readout formulas in a fixed computational convention. | A denominator convention for matrix entries does not establish the theorem's decomposition and congruence error. Any arithmetic lattice must be stated and justified for the intended question. |
| Z, G, E and their bounds | Existing certificates compute O exactly. | No approximation task of this type is declared in these owners. Do not invent error tolerances merely to apply the theorem. |
| Local operations and terminal geometry for the stronger result | Common F-output and linear compatibility are owned. | No native wire-cost/local-operation problem is specified. Arbitrary terminal placement would introduce a comparator model. |
| Useful conclusion | Information discarded by O is already counted exactly. | A lower rank bound would not establish preservation of ker O, a compatible star or a conserved current. |

```gu-typed-objects
result: documentary applicability assessment; no new native theorem
carrier: native E1920 and V384 coefficient spaces; external shared-index tensors separately
pairing: external Frobenius error norm is computational, not native physical pairing
real_structure: native independent-bar convention unchanged; external dyadic coordinates separate
action_owner: native readout owner and its declared frozen construction; no external action
operator_domain: not supplied by a rank theorem; coupled D2 realization remains separate
target: whether arithmetic approximation bounds resolve native readout/current closure
```

## 3. Why exact rank cannot close this gap

The existing [unitarity/readout assessment](unitarity-readout-assessment-2026-12-14.md), sections2-4, already supplies the decisive countercontrol. With O=[1,0], J=(1,0)^T and Q=I-JO, the two generators

    L0 = 0,       L1 = [[0,1],[-1,0]]

have the same readout rank, arithmetic coefficients and right inverse. Yet OL0Q=0 and OL1Q=[0,1]. Thus readout rank alone cannot decide autonomous evolution, even with a positive unitary full flow. This is an exact replay of an existing reference example, not a new native exclusion.

Similarly, writing OJ=I384 turns the retained coefficient reconstruction into an identity matrix, a possible shared-index reference target. Applying a rank lower bound to that identity says nothing about the discarded1536 dimensions or their later influence. The native view-jet owner already computes that influence through ON_j Q. A new rank certificate does not replace it.

The [native view-jet result](../../explorations/conditional-build/lc-view-jets-2026-12-14.md) has zero principal descent defects in directions1-5 and nonzero defects in6-13, with a rank128 hidden response. These facts remain scoped to that operator. Neither this assessment nor the external theorem transfers them to the full coupled D2 system.

## 4. Secondary arithmetic check: a lattice is part of the problem

The introduction of [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex) formulates a bound using the nonzero Smith factors of an integer matrix and its Frobenius norm. This supplies a precise arithmetic comparison, not an invariant of an unspecified rational presentation.

For example I2 and 2I2 have the same kernel and rank over Q, but their Smith factors are (1,1) and (2,2); their ranks modulo2 are2 and0. Multiplying readout coordinates by2 does not change the native kernel criterion. It changes this arithmetic data. This standard exact control shows why a chosen lattice/normalization must have a declared role before arithmetic size is treated as native information. It does not refute an arithmetic theorem formulated with that role fixed.

## 5. What would earn a follow-up

First name a native task where preserving shared readout data approximately has an explicit cost: target encoding, allowed factorwise operations, arithmetic coordinates, error tolerances and the native conclusion required. For the planar/asymptotic theorem also supply terminal geometry and the tensor-power family. Then check whether the new bound is stronger than existing exact rank and kernel certificates. This is a trigger, not a request to construct those objects now.

The existing [atlas](../../docs/construction-atlas.md) U01/U05 and [selection-rule ledger](selection-rule-ledger.json) retain the action-compatible evolution, admitted domain, physical algebra/star and current obligations. No edge is promoted or ruled absent. External “spectral” and “geometric” terminology supplies none of those identifications.

Postflight: theorem and hypotheses identified, native map matched, exact rank-versus-closure and lattice countercontrols replayed, disposition recorded. **ESTABLISHED** bounded typing assessment; **UNDETERMINED** native bridge. No new scientific forecast trial, counter increment, bet or priority. Keep the current native continuation; reconsider arithmetic tensor methods only at the stated trigger.
