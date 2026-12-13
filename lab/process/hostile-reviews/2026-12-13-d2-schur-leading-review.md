---
title: D2 formal Schur coefficient T2 review
status: process
created: '2026-12-13'
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
---

# T2 native coefficient review

Review scope: [result](../../../explorations/conditional-build/d2-schur-leading-2026-12-13.md), preregistration, native principal/primitive owners and the exact probe. The completed independent review below supersedes the provisional review state.

## Completed independent review

**Accepted T2**, in the formal local scope only. A read-only specialist independently rebuilt all nine10-by-10 matrices from the linearized ambient Ricci/Einstein symbol, without importing the producer's helper functions. All entries and ranks agree. Each inertia was checked using exact characteristic-polynomial factorization and Sturm root counts, independently of the producer's rational-congruence inertia algorithm.

The independent calculation uses G=diag(y,K_y), its inverse, the moving-metric variation D=q^T G+Gq and the base covector extended by ten zeros. The linearized principal Ricci tensor is

    deltaRic_IJ = [xi_I xi^K D_KJ + xi_J xi^K D_KI
                   - (xi^K xi_K)D_IJ - xi_I xi_J tr(G^-1 D)]/2.

Form deltaEinstein=deltaRic-G deltaR/2 at this highest derivative order. The independently computed weak matrix entry is -tr(G^-1 deltaEinstein[p] G^-1 deltaEinstein[r]). For inertia, remove the zero-root multiplicity from the exact characteristic polynomial, factor over the rationals, and count positive/negative real roots of each factor by exact Sturm counts, weighted by multiplicity. Checks ran inline; no independent script was saved. This formula records their reproduction method. Overall source sign is immaterial to this Gram, but the producer's Hodge orientation was also checked at the witness. At y=diag(-2,3,5,7), xi=e0 and p11, the coordinate mixed Ricci entries are deltaRic_1,5=deltaRic_5,1=1/24. The recovered adapted source is e1 gamma8/8-e8 gamma1/72; its mass contraction is -1/288, giving weak Schur +1/288 and opposite real-derivative Euler sign.

The reviewer checked formal degree counting: inverse connection block begins hW^-1, mixed blocks have degree3, and primitive metric block has degree at most4. No primitive term can cancel the local degree6 coefficient at order h. No fixes were required.

**ESTABLISHED:** formal local coefficient and frozen-control ranks/signatures. **UNDETERMINED:** regulated fibre integral, admissible connection inverse/domain, boundary acceleration term, finite-coupling behavior and physical mode count. The reviewer expressly accepted those boundaries; no class-C or SOURCE conclusion follows. This is internal independent review, not external endorsement or a Lean proof. Lead-agent exact replay and native gates complete acceptance.
