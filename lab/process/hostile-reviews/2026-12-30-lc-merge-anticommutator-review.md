---
title: Independent T2 review of the merge-pair anticommutator verification
status: process
doc_type: review
created: '2026-12-30'
---

# Accepted after scoring, proof and wording corrections

One independent read-only specialist reviewed the [candidate](../../../explorations/conditional-build/lc-merge-anticommutator-2026-12-30.md), its exact probe, certificate and preregistration. It found **no blocking defect** and one major finding, about the written scoring argument and not the mathematics.

## Independent recomputation

The reviewer rebuilt N and C as 48×48 rational matrices with its own Clifford product (associativity checked on all triples), did not import the probe, and worked in 68-dimensional algebra coordinates, a different method from the probe's. Every recomputed item agreed:

- ranks of K, K², K³ (16, 8, 0); K commutes with N and not with C;
- dim A = 68; ideal(K) 60; J 64; ideal(K, C² − 1/8) 64; J + J₂ = A; commutator ideal 68;
- trace-form rank 44, kernel 24, an ideal inside ideal(K) with square zero; centers 2 and 3;
- the minimal polynomial of C;
- dim W = 24; the 16 + 8 split of V/W; the three 16-dimensional eigenspaces of C² and their positions;
- the invariant closure of the unobserved coordinates (32), its equality with ker Q and with the preimage of the second factor;
- the corrected statement of §5: O(ker Q) = O(W), and V₊ = (V₊ ∩ W) ⊕ (V₊ ∩ ker O), 8 + 8;
- kernels of L on both factors and the invisible subspace at λ = 0, ±2, 1, 3;
- the four sign-intertwiner spaces (dimension 32, invertible element).

Not independently recomputed: agreement with the owned block multiplication, the 36-dimensional image of A on W, the planted controls, the fixed-flow certificate comparison, and anything on 768 dimensions.

## Findings and disposition

| # | Severity | Finding | Disposition |
|---|---|---|---|
| 1 | Major | The note scored RULED OUT on one clause without arguing it on the criteria; it misquoted the criterion and did not mention that a literal reading makes the clause true | Fixed. §10 now states the vacuous literal reading, the natural reading and why it is a wrong equality; §5 states what survives (isomorphism as modules over C alone) |
| 2 | Minor | "Three-dimensional center, so three simple blocks" does not follow over the rationals | Fixed with the reviewer's argument via rad ⊆ J ∩ J₂ |
| 3 | Minor | Square zero only shows the trace-form kernel lies in the radical | Fixed; converse added |
| 4 | Minor | J ∩ J₂ ⊇ ideal(K) should be equality | Fixed; now a probe check |
| 5 | Minor | §6 assigned characteristic-polynomial factors to eigenspaces of C² that are not invariant | Fixed; replaced by the layer statement, which the reviewer confirmed exactly at λ = 1, 2 |
| 6 | Minor | "Every dimension scales by 16" is true only for subspaces and subquotients | Fixed; functor step stated |
| 7 | Minor | One probe check was literally `True`; one was tautological; three names claimed more than tested | Fixed; the vacuous check now carries the accumulated result, the tautology is replaced by J ∩ J₂ = ideal(K), names corrected |
| 8 | Minor | "Three planted-error controls" counted a fact as a control | Fixed: two |
| 9 | Minor | Title said the second factor "explains" the kernel | Fixed |
| 10 | Note | The 36-dimensional block can be shown to be the 6×6 rational matrices | Adopted as a probe check and a hand argument |
| 11 | Note | Maximality of the autonomous quotient also holds at each fixed amplitude | Adopted as a probe check |
| 12 | Note | Ordering of the filtration; rad·V = W; kernel of L on V at λ = ±2 has dimension 8 | Adopted |

## Scoring

The reviewer judged independently that RULED OUT is the right score under the registered criteria, as a judgment call it put at roughly 70/30 against scoring the clause as an ambiguity. Its reason: the only reading that makes the clause true is a tautology that would hold equally with W in place of the second factor, and the natural reading equates two different quotients.

## Limits

The lead generated and replayed the 43 exact controls after integration. The reviewer ran the probe's replay and its own scripts and made no edits. Internal T2 review is not external-expert or proof-assistant certification. Acceptance supports the frozen-coefficient statements only: no native, physical or bet conclusion.
