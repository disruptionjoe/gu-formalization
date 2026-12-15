---
title: Seven rotational invariants reduce the D2 all-clock convex question
status: exploration
doc_type: exact-coefficient-probe
created: '2026-12-14'
basis_revision: 87f444b57a409d68ba755e6a097f9cf577b352c3
program_target: LB-CLASS
tier: T2
expected_delta: Exact spatial SO3 invariant quotient and scoped compact-average convex reduction.
actual_delta: ESTABLISHED seven invariant coordinates of the189-dimensional native span; zero convex-hull membership and global strict separation reduce to this invariant sector.
class_covered: Leading order-h D2 metric4 coefficient at eta on the full Lorentz fibre, spatial SO3 action; coefficient convexity only.
premises:
- explorations/conditional-build/d2-symbol-span-2026-12-14.md
- explorations/conditional-build/d2-rotation-separator-2026-12-14.md
source_bridge:
  status: conditional
  reason: Native leading coefficient geometry, not physical state or regulator selection.
kill_condition: Failed covariance or quotient invariance blocks the reduction; no native mechanism killed.
missing_object: Global sign analysis or positive balanced construction for the seven invariant coefficient functions.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Seven invariant coordinates, not189 unrelated inequalities

**ESTABLISHED:** the spatial SO(3)-fixed sector of the owned189-dimensional D2 leading coefficient space has dimension7. Seven exact invariant functionals are exported. For the full rotation-stable Lorentz fibre, existence of a nonzero finite nonnegative coefficient balance is equivalent to zero belonging to the convex hull of the corresponding seven-coordinate image. Likewise a global strictly positive separating functional exists if and only if an invariant one does.

**UNDETERMINED:** either feasibility answer. No positive balance, actual global separator, full-dimensional smooth region, finite-h cancellation or physical state has been constructed.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95. No SOURCE, grade, scientific matrix status, ledger verdict, cap, priority, state, norm, density, regulator or physical datum change.

program_target: LB-CLASS; tier: T2; expected_delta: exact invariant reduction; actual_delta: dimension7 and explicit quotient-compatible functionals with convex scope.

## 1. Selection, construction and criteria

Counter374 is ordinary B, LC375 is next. The [rotation counterexample](d2-rotation-separator-2026-12-14.md) prevents extending the sampled separator or its cube-group average. It does not test the continuous SO(3) invariant cone. This run follows that structural successor rather than expand a random bank. The same-action canonical/current adapter remains a separate global construction obligation; no capped exterior is reopened.

[Preregistration](../../lab/process/d2-invariant-cone-preregistration-2026-12-14.json) fixed the curvature20/quadratic210 quotient, three infinitesimal spatial rotations and three inherited seed evaluations. Forecast E/R/U=.75/0/.25 concerns exact reduction, not feasibility. No presumed invariant dimension was an acceptance criterion. Divergence compared representation theory, direct Lie-nullspace algebra, compact convexity and a new sample search; convergence selected the first three as mutually checking components. No optimizer, new metrics or action candidate.

```gu-typed-objects
result: exact invariant quotient and compact convex reduction
carrier: real189-dimensional D2 principal coefficient space LAYER=ambient CHIRALITY=N/A
pairing: invariant dual evaluations, not a physical inner product ON=coefficient-space
real_structure: rational curvature coordinates and real Lorentz fibre metrics
grading: order h, metric derivative degree4
action_owner: unchanged D2 primitive metric coefficient S_w plus S_F
target: all-clock coefficient convex feasibility MAP-TYPE=quotient
```

## 2. Representation and exact quotient

Reuse eta=diag(-1,1,1,1), the20 independent algebraic-curvature entries C,210 quadratic monomials m(C), and the735x210 map M=4T. Its kernel N has dimension21 and the selected189 rows give the owned coefficient coordinates. Write the native quadratic as h(y)^T m(C); its all-clock image is M h(y).

For spatial rotations, the six bivectors are two copies of the vector representation V1. In a time/spatial bivector block convention C consists of symmetric3x3 electric and spatial blocks and a mixed3x3 block. The Bianchi identity removes the mixed scalar. Thus curvature20 is

    2 V0 + V1 + 3 V2,

where Vj is real spin j, dimension2j+1. Symmetric quadratics and the wedge-identity kernel decompose as follows:

| Space | V0 | V1 | V2 | V3 | V4 | Dimension |
|---|---:|---:|---:|---:|---:|---:|
| Sym²(curvature20) |10|8|16|6|6|210|
| Owned wedge kernel |3|1|3|0|0|21|
| Native quotient |7|7|13|6|6|189|

The kernel identification is the previous owner's equivariant map from symmetric pairs of bivectors to the21 entries of C J_wedge C. The wedge pairing is invariant under the proper spatial group. Its exact injectivity and equality to ker M were already proved; this run checks quotient stability directly. The new character count uses weights of2V0+V1+3V2 and Sym²(2V1); it is not inferred merely from dimensions.

For each of three rotation generators, form dC=A^T C+C A, then dm=H m. Quadratic coefficients transform infinitesimally by H^T. Quotient stability is checked exactly by

    M H^T N = 0.

An invariant linear functional on h has a vector w satisfying H w=0. To descend to the all-clock quotient it must also satisfy N^T w=0. Exact rational elimination gives

    dim intersection ker H =10,
    dim(intersection ker H intersect ker N^T)=7.

The [certificate](../../lab/process/d2-invariant-cone-certificates.json) exports a rational210x7 matrix W whose independent columns satisfy these equations. Define f(y)=W^T h(y). W uses the inherited monomial ordering; no normalization is physically preferred. Its seven values are dual coordinates of the continuous-group averaged quotient, not seven new fields or constraints.

Connectedness of SO(3) makes annihilation by its Lie algebra equivalent to invariance under the whole group in this finite-dimensional representation. The probe independently checks a curvature-generator characteristic polynomial lambda^6(lambda²+1)^4(lambda²+4)^3, the character count above, and a proper rational3/5–4/5 rotation outside the cube group.

## 3. Exact native coordinates

Use the same seeds y0,y1,y2 from the [all-clock owner](d2-all-clock-test-2026-12-14.md). The exported W ordering gives:

| Seed | f1 | f2 | f3 | f4 | f5 | f6 | f7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| y0 |3|3/2|3/2|−3/4|−15/2|0|0|
| y1 |405/16|243/8|531/16|−531/32|−5031/16|45|36|
| y2 |−8|−8|−4|2|20|−8|0|

All seven values on each seed are unchanged by the non-cube rational rotation:21 exact native checks. Integer numerator evaluation is converted back using c²/d⁴ for y'=cy, d=det y', before applying W. The prior native factorization and normalization controls are reused. No positive combination is asserted from this table.

## 4. What compact averaging does prove

Let V be the189-dimensional real quotient and F(y) its coefficient vector. Spatial tensor covariance gives an action rho of K=SO(3) such that F(k.y)=rho(k)F(y), with the inverse convention absorbed consistently into rho. The full fibre Y is K-stable. Let P be normalized Haar averaging on V. Compactness gives a projection onto V^K. Invariant duals separate V^K: any functional can be averaged, so W provides all seven coordinates there.

### Zero-balance equivalence

    0 in conv F(Y)  iff  0 in conv P F(Y)
                      iff  0 in conv f(Y).

Forward: apply the linear P to a finite convex relation. Reverse: each orbit is compact, hence its average P F(y) lies in the ordinary convex hull of that orbit. In finite dimension this hull is compact: reduce every finite combination to at most dim V+1 terms by an affine-dependence elimination; the resulting parameter set is compact. Integrals are limits of convex sums and therefore remain in that same hull. Every term of a finite relation among averages can consequently be replaced by a finite convex sum of actual orbit points.

Thus this is exact finite convex-hull membership, not membership only in its closure. Nonzero nonnegative balances can be normalized to convex combinations and conversely. In seven dimensions a feasible averaged relation needs at most8 orbit representatives; the resulting finite relation in V can then be reduced to at most190 actual metrics. These are upper bounds, not minimal counts, full-span guarantees or adopted data costs.

### Global strict-separator equivalence

If ell(F(y))>0 for every y, set ell_bar(v)=integral_K ell(rho(k)v)dk. The orbitwise integrand is continuous and strictly positive on a compact set, hence ell_bar(F(y))>0 for every y. The averaged functional is invariant. The converse is immediate. Therefore searching for a **global strictly positive** functional can be restricted to seven invariant dual coordinates.

There is no uniform positive margin over the noncompact full fibre implied here. Nor is absence of such a strict separator automatically a finite positive balance: boundary/closure cases remain possible. The finite-bank ell from the preceding runs does not satisfy the starting global positivity hypothesis, so this theorem does not repair it or contradict its failed average.

## 5. What it does not prove

A finite balance does not give spanning support or the derivative-surjectivity needed by the smooth-region construction. An orbit-supported measure is not a full-dimensional domain. Even a smooth region cancelling the leading coefficient would not supply finite-h cancellation, a canonical phase space, conserved current or physical state. Density rho=8|det y|^-2 is positive and rotation-invariant, and q1 is one fixed negative scalar multiple of B; these do not change zero convex-balance existence, but measures and normalization must still be kept explicit in any realization.

The remaining object is the global sign/cone geometry of the seven explicit functions f(y), or a positive balanced construction with the additional span conditions supplied separately. This reduction now makes a bounded analytic attack on those functions better aimed than an arbitrary189-coordinate linear program. It changes the size and organization of the problem, not its scientific answer or priority.

## 6. Acceptance and closeout

[Probe](../../tests/program-focus/d2_invariant_cone_probe.py), [review](../../lab/process/hostile-reviews/2026-12-14-d2-invariant-cone-review.md). Exact generator assembly, quotient stability, two nullspace dimensions, full character count, native rational rotation checks, three corrupted-certificate rejection controls and a non-invariant-vector control; deterministic replay and process gates. One independent T2 specialist; no external or Lean certification claimed.

Forecast ESTABLISHED, Brier .125. B374→375/LB236→237; active bets unchanged. LC is due next under existing rules. No scientific matrix cell, ledger verdict, SOURCE, grade, cap, priority or physical choice changed.

**Plain English:** rotational symmetry reduces the existence-of-balance question from189 coefficients to seven invariant functions. It also says a truly global strict sign obstruction can be sought in those same seven coordinates. We have not solved that smaller cone problem, but it is now explicit and substantially more tractable. Full-span smooth realization and physical positivity still require their own checks.
