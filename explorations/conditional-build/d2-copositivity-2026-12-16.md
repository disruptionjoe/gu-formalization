---
title: D2 split-sign positivity reduces to a two-shift stationary-point implication
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: 3e14395c9e1e61824244bf9461fbc0385712db5b
program_target: LB-CLASS
tier: T2
expected_delta: Decide uniform copositivity of the owned split-sign matrix.
actual_delta: UNDETERMINED full sign; ESTABLISHED strict orthant coercivity of the shift quadratic and reduction to one two-shift face implication.
class_covered: Leading reconstructed D2 coefficient at eta on real symmetric metrics with y00<0 and positive spatial block; no regulator chosen.
premises:
- explorations/conditional-build/d2-split-sign-2026-12-16.md
- explorations/conditional-build/d2-regulator-class-2026-12-16.md
source_bridge:
  status: conditional
  reason: Same leading D2 coefficient only; not physical energy, coupled dynamics or SOURCE.
kill_condition: Exact negative value in this class, accepted at the required higher review tier; indefinite Hessian alone does not refute orthant positivity.
missing_object: Proof or counterexample to the explicit four-parameter implication D>0 and t1,t2>0 implies N>=0.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A smaller exact sign problem

**UNDETERMINED:** the leading D2 coefficient's sign on the full split-preserving class A. **ESTABLISHED:** the shift-quadratic part is strictly copositive and coercive on nonnegative squared shifts. Full-A nonnegativity is equivalent to one two-shift stationary-point implication given below. This reduces the preceding four-by-four copositivity obligation; it does not solve it.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 unused control. No SOURCE, grade, cell/intersection status, ledger verdict, cap, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: uniform sign; actual_delta: exact narrowing, primary UNDETERMINED. observer_readout_premise: not applicable to coefficient algebra. The inherited action, pairing, real structure and curvature carrier are unchanged; this calculation acts on the real coefficient polynomial, not a spinor state space.

## Selection and preregistration

At B397, LC is not due and no unfinished Tier1 item was identified. Packet and class-cell hosting prerequisites remain unchanged. The previous comparison selected the ready split-sign question over an untyped domain construction. What changed is an owned explicit K matrix; it makes an exact orthant test possible, so the incumbent LB-CLASS continuation still wins. This cannot change a matrix cell directly: it supplies a possible sign constraint on the common-domain/regulator obligation, not a hosting theorem.

[Preregistration](../../lab/process/d2-copositivity-preregistration-2026-12-16.json), published at `2fe92f6f7` before computation: E/R/U = 0.55/0.05/0.40. One symbolic decomposition wave, at most 15 principal-support reductions, no numerical survey. Criteria: exact all-A proof, exact accepted negative witness, or UNDETERMINED with partial certificate. Eleven size-at-least-two principal minors were examined; their mixed signs alone decide nothing. The first diagnostic hit a SymPy Boolean-summation error, corrected before any result was used. No sample was treated as a sign proof.

## 1. Inherited polynomial and the exact square certificate

The [previous owner](d2-split-sign-2026-12-16.md) proves, with a spatial rotation retaining all shifts,

    y = [[-a,v1,v2,v3],[v1,b,0,0],[v2,0,c,0],[v3,0,0,d]], a,b,c,d>0,
    s=(V,W,Z)=(v1²,v2²,v3²), Delta=abcd+cdV+bdW+bcZ>0,
    ell(y)=(2/5) P(s)/Delta²,
    P(s)=C+L^T s+s^T Q s, Q=K[1:4,1:4].

Order b<=c<=d by a joint permutation of eigenvalues and shifts; write c=b+u, d=b+u+v, u,v>=0. Exact expansion gives

    s^T Q s = 2b(a+b)(V+W+Z)² + 4(vV-uZ)² + R,

where R has 37 strictly positive monomial coefficients in a,b,u,v,V,W,Z. The complete integer list is in the [certificate](../../lab/process/d2-copositivity-certificates.json). Thus Q is strictly copositive, with the displayed quantitative lower bound. For each fixed positive parameter tuple, P tends to positive infinity as ||s|| tends to infinity within the orthant; a global orthant minimum is attained.

By contrast,

    det Q = -192(b-c)²(b-d)²(c-d)².

For distinct spatial eigenvalues Q is indefinite, not positive semidefinite. Strict copositivity and indefinite inertia are compatible: the negative direction is not a nonnegative squared-shift vector. Neither ordinary eigenvalue positivity nor coefficientwise positivity of the full P is the right criterion.

## 2. Why three simultaneous shifts cannot be the sole obstruction

For distinct b,c,d a negative global minimum cannot be interior in the three-dimensional orthant: its Hessian would be 2Q, which is not positive semidefinite. It therefore occurs on a face with at most two nonzero shifts.

For repeated spatial eigenvalues, rotate within a repeated eigenspace to align the corresponding shift projection. This retains the diagonal spatial block and leaves at most two shift components; with three equal eigenvalues only one remains. Alternatively the universal nonnegativity statement extends from distinct parameters by continuity. Therefore nonnegativity on all two-shift faces, for all positive parameters, is equivalent to full-A nonnegativity. Spatial permutation symmetry means just the representative face Z=0 needs a universal proof.

The [aligned-shift theorem](d2-regulator-class-2026-12-16.md), Theorem 4, already gives nonnegativity on the axes and at the origin. It is an explicit proof dependency, not re-derived here.

## 3. The remaining implication, with no shift variables

On Z=0 put

    H=Q[1:2,1:2], l=(L1,L2), C=K00,
    D=det H, t=-adj(H)l=(t1,t2),
    N=det [[C,l^T/2],[l/2,H]].

(Indices here label the first two shift coordinates; in the probe these are zero-based slices `Q[:2,:2]`.) Both diagonal entries are strictly positive:

    H11=(a+b)(c+d)+4(c-d)²,
    H22=(a+c)(b+d)+4(b-d)².

A strictly positive interior minimizer with nonsingular Hessian therefore requires D>0 and t1,t2>0. Its location is (V,W)=t/(2D), and its value is N/D. Consequently the exact remaining universal question is

    a,b,c,d>0, D>0, t1>0, t2>0  ==>  N>=0.

The implication quantifies over **all** positive a,b,c,d, without b<=c<=d. Ordering was used only for the square certificate; retaining it here would incorrectly omit permuted faces. All four polynomials are supplied exactly in the certificate. If D<0 no interior minimum is possible. If D=0 and H is positive semidefinite, an interior stationary minimum has a null direction: moving along it leaves the quadratic constant until a coordinate reaches zero. H's positive diagonal prevents a coordinate-axis null vector; an appropriate sign of this motion reaches the boundary. The already nonnegative boundary then excludes a negative minimum. This includes the singular case without dividing by zero. If one t component vanishes in the D>0 case the stationary point is already on that boundary.

A violation of the implication supplies a two-shift witness by the displayed rational formulas (for rational parameters), with real shifts obtained by square roots. No such violation is asserted. No sign proof for N on the constrained parameter region was obtained in this bounded wave.

## 4. Acceptance, consequence and continuation

[Probe](../../tests/program-focus/d2_copositivity_probe.py): 21 exact checks, including the 37-term positive remainder, determinant, six joint permutations, face stationary equations and minimum numerator, isotropic and rational controls, and two planted-error rejections. Run `python3 tests/program-focus/d2_copositivity_probe.py --verify` with SymPy installed. The inherited native-to-polynomial identification is pinned by a certificate hash; rational controls here authenticate polynomial identities, not a fresh native curvature derivation. [Specialist review](../../lab/process/hostile-reviews/2026-12-16-d2-copositivity-review.md) records the independent T2 assessment.

Primary outcome UNDETERMINED, Brier 0.665. B397->398; LB-CLASS253->254; bets unchanged. No matrix cell or intersection moves. No regulator, positive state, finite-coupling current or boundary law is supplied. The next informative exact test is the four-parameter implication above; a repeat numerical metric census would not settle it.

**Plain English.** Large shifts cannot hide a negative runaway of this leading coefficient. If its sign fails, a two-component shift already exposes the failure. The full sign remains open, but its remaining test is now explicit and smaller. This is coefficient algebra on the same D2 construction, not a physical stability result.
