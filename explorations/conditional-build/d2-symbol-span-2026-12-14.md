---
title: The simultaneous leading D2 symbol spans a 189-dimensional coefficient space
status: exploration
doc_type: structural-result
created: '2026-12-14'
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
expected_delta: Exact curvature factorization and independent all-clock native coefficient dimension.
actual_delta: ESTABLISHED universal and native symbol rank189, with21 universal principal-null curvature quadratics and189 independent prior test rows. Positive cancellation remains UNDETERMINED.
class_covered: Same D2 leading order-h metric fourth-order coefficient at eta, real Lorentz fibre, all clock covectors and symmetric amplitudes; no regulator selected.
premises:
- explorations/conditional-build/d2-all-clock-test-2026-12-14.md
- explorations/conditional-build/d2-fibre-moment-2026-12-13.md
- explorations/conditional-build/d2-moment-realization-2026-12-13.md
source_bridge:
  status: conditional
  reason: Repository D2 coefficient only; no SOURCE, class-C hosting or physical-state bridge.
kill_condition: Failure of curvature factorization would invalidate this reduction; no region or native realization excluded by rank alone.
missing_object: A global sign/separation theorem or positive balanced spanning certificate for the189-dimensional native coefficient image.
---

# From735 tests to189 independent coefficient conditions

**ESTABLISHED:** the simultaneous leading D2 metric symbol has real linear span dimension **189** as the Lorentz metric y varies. Its universal curvature-quadratic container has dimension210 and an exactly21-dimensional kernel at the principal symbol. The native family attains the full189-dimensional image. An explicitly listed189-row subset of the prior735 fixed-clock tests suffices for all-clock zero.

**UNDETERMINED:** whether a nonzero positive measure or nonempty smooth full-dimensional region cancels that vector at every clock. Spanning a vector space does not put zero in the interior of its positive cone. No weights, region, norm or physical state have been selected.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). Held K95 unchanged; no K77 computation, no SOURCE claim.

```gu-typed-objects
result: curvature factorization, universal principal kernel and exact native coefficient span
carrier: real symmetric metric amplitudes on Lorentz four-metric fibre, spinor-derived D2 coefficient LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: symmetric curvature and principal coefficient forms, not energy ON=metric-principal-amplitudes
real_structure: real metric and covector components; independent bars unchanged
grading: curvature degree two, derivative order four, leading h only
action_owner: repository-construction -- unchanged D2 primitive metric block
target: curvature-to-principal-coefficient factorization MAP-TYPE=intertwiner
```

## 1. Selection, criteria and reuse

program_target: LB-CLASS; tier: T2. expected_delta: exact independent coefficient space. actual_delta:189-dimensional native span and complete universal relations. Basis `4a9583e4cc74dabf9bc2d7275961d5cbbd0f29ad`; [preregistration](../../lab/process/d2-symbol-span-preregistration-2026-12-14.json) published at `d9d27a27c` before computation. E/R/U=.55/.05/.40 concerns exact certification, not GU odds.

Counter368 is ordinary B, with no unfinished T1 acceptance. The last [all-clock result](d2-all-clock-test-2026-12-14.md) names the independent span as owned-but-uncomputed. The LC field witness supplies no native bridge. Broad P-row hosting tasks still have the dispatch gaps recorded in [drift followup](../../lab/process/drift-followup-2026-12-11.md). This run closes a bounded LB-CLASS derivative-order prerequisite; it changes no scientific matrix cell, priority, cap or physical choice. It does not reopen D/E or the exterior.

The prior735-value criterion and failure of the old orbit balance are reused unchanged. The new calculation factors that criterion, rather than trying another balance. Tensor, symbol, exact-algebra, geometry and hostile planning lenses distinguished upper bounds from sampled lower bounds and linear span from a positive cone. The metric family was fixed before looking; there is no coefficient optimization or domain tuning.

## 2. The curvature factorization

Reuse the exact scalar coefficient B from the [fibre-moment owner](d2-fibre-moment-2026-12-13.md): q1=−39B/2, density rho=8|det y|^−2. For each fixed y, B is a symmetric quadratic form in the flat linearized curvature R. Its y-dependent contractions do not change the curvature's algebraic index symmetries.

Order the antisymmetric pairs as (01,02,03,12,13,23). Lower the first curvature index with eta. Write the resulting algebraic curvature tensor as a symmetric6×6 matrix C. The first Bianchi identity is

\[
 C_{0,5}-C_{1,4}+C_{2,3}=0.
\]

Use the20 upper-triangle coordinates except C23, replacing C23=C14−C05. This is the full real algebraic curvature space in dimension four. A general symmetric quadratic form on it has210 monomial coefficients h_ij, i<=j. Off-diagonal h_ij are twice the entries of its bilinear matrix; this convention is fixed in the probe.

At xi0=1 choose p0mu=0 using the prior curvature-symbol kernel identity. The six spatial amplitudes give21 quadratic amplitude monomials, each multiplying a polynomial of total degree<=4 in (xi1,xi2,xi3), hence735 possible coefficient slots. Let

\[
 T:\mathbb R^{210}\longrightarrow\mathbb R^{735}
\]

send a curvature quadratic form to that polynomial. The implementation stores M=4T, clearing the inherited curvature half factors. This global scale changes no kernel or rank. Its exact entries are generated from the same Levi-Civita formula, not fitted from observations.

## 3. Why21 combinations disappear at principal order

For a fixed lower-index pair ab, the linearized curvature two-form has the form

\[
 R_{ab}(\xi,p)=\xi\wedge v_{ab}(\xi,p).
\]

Thus R_ab wedge R_cd=0 for every pair of the six curvature two-forms: each wedge contains xi twice. In matrix notation these21 symmetric pairwise wedge expressions are the entries of CJC, with

\[
 J_{0,5}=J_{5,0}=1,\quad J_{1,4}=J_{4,1}=-1,\quad
 J_{2,3}=J_{3,2}=1,
\]

and other entries zero. The overall wedge normalization is immaterial. For example the first diagonal relation, divided by2, is

\[
 C_{0,0}C_{0,5}-C_{0,1}C_{0,4}+C_{0,2}C_{0,3}=0
\]

on principal curvatures. These are identities on the symbol image, **not identities for every algebraic curvature tensor**.

The exact coefficient matrix W of these21 quadratic forms has rank21, and MW=0. Rational row reduction gives rank(M)=189 and a21-dimensional nullspace; the displayed wedge forms span that whole nullspace. This supplies both a structural explanation and an exact completeness certificate. There are no further universal linear relations among curvature-quadratic principal symbols in this class.

These are **principal-null quadratic combinations**, not a classification of nonlinear actions modulo boundary terms. A principal-null combination need not have zero nonlinear variation, nor be topological, nor vanish away from this flat symbol. No such transfer is made.

## 4. The native metrics fill all189 dimensions

For arbitrary algebraic curvature, raise its first index with eta to obtain R_mu,nu. The same native rule forms Omega=R^T y+yR and contracts the symmetric coefficient B_y. Algebraic curvature makes tr R=0, hence tr(y^−1 Omega)=0. The remaining exact contractions define a210-vector h(y) with T h(y) equal to the original principal coefficient.

The fixed sample consists of the three inherited metrics followed by256 congruences

\[
 y_n=L_n^T\operatorname{diag}(-(1+n\bmod5),1+n\bmod7,1+n\bmod11,1+n\bmod13)L_n,
 \qquad 0\le n<256.
\]

The preregistration gives the complete deterministic12-shear recipe and seed20261214. Each elementary shear has determinant1, so every sample is a genuine nondegenerate Lorentz metric by congruence. No sample was replaced, weighted or selected as a physical geometry. The entire prescribed list is evaluated; pivot selection only extracts a rank witness from it.

All computations reduce modulo the fixed prime1000003, with rational denominators invertible there. The diagonal factors are at most13 and shear determinants are1, which ensures the sampled inverse-metric denominators are nonzero modulo the prime. Seed1's rational quarter also has an invertible denominator. Evaluation at189 fixed independent universal coefficient rows gives a native sample matrix with rank189. A recorded189×189 minor has determinant **818918 modulo1000003**; a separate dense elimination verifies it. It is therefore nonzero over the rationals. The independent sample indices, pivot columns, elimination pivots, metric-list digest and exact generation recipe are in the [certificate](../../lab/process/d2-symbol-span-certificates.json).

This is a certified **lower** bound189 for the native real span. The factorization above gives the matching **upper** bound189 for every y, not just the sample. Therefore the native span is exactly189. No inference from random numerical rank is used. The chosen deterministic metric sample has no probabilistic or physical interpretation.

Multiplication by nonzero q1 factor or positive native density at each metric leaves this linear span unchanged. Integration over a fixed compact region still lands in it. Nothing here says the positive integrals cover the whole span.

## 5. A smaller complete test and the remaining question

Evaluate the universal symbol at the prior35 timelike clocks (1,a/8,b/8,c/8), a,b,c>=0, a+b+c<=4, ordered by total degree and lexicographically. For each clock retain the21 spatial amplitude pairs in lexicographic order. Exact row reduction of this735×210 evaluation map selects189 independent rows, listed as `independent_prior_test_rows` in the certificate. The row decoder is `21*clock_index + amplitude_pair_index`. For off-diagonal pairs the polynomial coefficient is twice the bilinear entry, which does not change its zero test.

Every other evaluation row is in their exact rational span. Consequently, for any fixed compact fibre region with the native density, all-clock cancellation is equivalent to zero at these189 selected test values. The earlier all-clock theorem extends the conclusion from projective-clock spatial amplitudes to arbitrary covectors and symmetric amplitudes. We did not change the clock set, vary the region with the clock, or adopt a regulator.

The189 count describes independent linear symbol coordinates. It is **not** a minimum number of physical choices, parameters, bits, field degrees of freedom or independent scientific findings. Nor does dimension alone prove that a positive cancellation exists or fails.

The next exact question is whether the native189-dimensional coefficient map has a nonzero linear functional with a fixed sign over the entire Lorentz fibre, or instead satisfies the positive balanced-spanning condition of the [moment-realization theorem](d2-moment-realization-2026-12-13.md). This run supplies the correct space for that test; it does not perform the sign classification. A full-dimensional smooth regulator would additionally require that theorem's hypotheses, not just some signed linear relation. No coefficient-level cancellation would by itself supply finite-coupling control, a positive physical state or a common action/domain/boundary/evolution/readout tuple.

## 6. Verification and postflight

[Exact probe](../../tests/program-focus/d2_symbol_span_probe.py): rational universal row reduction and kernel replay; independent21-dimensional wedge-kernel construction; exact189-row reduction of the prior evaluation matrix; all259 fixed metric evaluations; nonzero modular minor with dense cross-check;126 scalar native contraction controls against the prior implementation, covering all six spatial basis amplitudes and their pair sums on three inherited seeds at two existing clocks. A wrong Bianchi sign is detected. Dependency and probe hashes are recorded. The rank certificate is exact computer algebra, not a Lean formalization or a publication-level independent implementation.

T2 specialist review and limitations are in the [review note](../../lab/process/hostile-reviews/2026-12-14-d2-symbol-span-review.md). Outcome ESTABLISHED; forecast Brier .365, one verification attempt. Counter368->369, LB231->232; bets unchanged. No scientific matrix-cell/intersection, ledger, SOURCE, grade, priority, cap or physical-choice movement.

### Plain-English closeout

The all-clock cancellation problem has exactly189 independent coefficient conditions. The reduction from735 uses the curvature factorization and21 universal wedge identities, and the native metric family fills everything left. That gives the missing-rule search a precise finite target. It does not tell us whether positive averaging can reach zero; the next useful test is the global sign or positive-balance question in this189-dimensional space.
