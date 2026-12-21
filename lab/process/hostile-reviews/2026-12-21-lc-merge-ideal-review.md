---
title: All-degree ideal and positive subquotient T1 review
status: process
operational_state: reviewed
doc_type: independent-review
created: '2026-12-21'
---

# LC443: T1 acceptance with a corrected visibility scope

Candidate: [owner](../../../explorations/conditional-build/lc-merge-ideal-2026-12-21.md). Preregistration commits2c9394c64 and40179570d preceded all new products. Two specialists and one hostile review were read-only. Local checks serialized.

## Algebra specialist

Independent `--verify` passes29 controls and reproduces dimJ64, dimA68, quotient dimension4, exact separator and complete generator closure. Provenance reconstructs every inserted basis vector; closure establishes all words, not a cutoff. Quotient N²=I/2,C²=-I/8,NC+CN=0 and the positive2x2 model are correct.

## Representation specialist

The faithful module embedding A→V^dimV is A-linear and injective. Composition-series reasoning places the simple M2(C) module among V's composition factors. Its explicit positive form transports to an invariant S/R. Original-view descent and fixed costs do not follow.

## Hostile review and correction

All three reviewers identified the same scope issue: the previous visibility theorem excludes whole-state positive quotients retaining F, not every whole-state quotient. The candidate therefore cannot claim S must be proper. Corrected owner: R is nonzero by the restriction theorem; whether S can equal V remains undecided. No main algebraic conclusion changed.

The hostile review found no other defect in saturation, quotient positivity, or the faithful-module argument. It did not run a separate computational replay; the algebra specialist did.

## Limited Lean check

`Lean/GUFormalization/LCMergeIdeal.lean` verifies finite-word closure, the separator exclusion implication, scaled2x2 square/anticommutator/Gram identities, positive scalar weights and dimension arithmetic. It does not formalize native Clifford multiplication, the64-vector saturation, Jordan–Hölder theory, or original-view/native physical transfer. No proof placeholders or new axioms.

Accepted internally at T1: all-degree ideal proper, quotient M2(C), and an actual abstract positive invariant subquotient of the unchanged frozen module. Not established: explicit S,R, original views/fixed costs, native solution domain, physical state or original bet completion. No external-review resolution.
